"""Module 8 utilities: temporal paths, burstiness, multilayer supra-adjacency, hypergraphs vs simplicial, GGM."""
from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd
from sklearn.covariance import GraphicalLassoCV


def temporal_reachability_vs_static(
    events_df: pd.DataFrame,
    source: int,
    t_start: int = 0,
) -> dict[str, object]:
    """Compare true time-respecting reachability against static aggregated graph reachability."""
    df = events_df.sort_values("t")
    static_g = nx.Graph()
    static_g.add_edges_from(zip(df["u"], df["v"]))

    if source not in static_g:
        return {"temporal_reachable": 0, "static_reachable": 0, "false_static_paths": 0}

    static_reach = set(nx.node_connected_component(static_g, source))

    # Earliest arrival time algorithm on chronological event stream
    earliest: dict[int, float] = {source: float(t_start)}
    for row in df.itertuples(index=False):
        u, v, t = int(row.u), int(row.v), float(row.t)
        tu = earliest.get(u, np.inf)
        tv = earliest.get(v, np.inf)
        if tu <= t and t < tv:
            earliest[v] = t
        if tv <= t and t < tu:
            earliest[u] = t

    temp_reach = set(earliest.keys())
    false_reach = static_reach - temp_reach
    return {
        "temporal_reachable": len(temp_reach),
        "static_reachable": len(static_reach),
        "false_static_paths": len(false_reach),
        "earliest_arrivals": earliest,
    }


def burstiness_index(timestamps: np.ndarray) -> float:
    """Compute Goh-Barabasi burstiness index B = (sigma_tau - mu_tau) / (sigma_tau + mu_tau)."""
    ts = np.sort(np.asarray(timestamps, dtype=float))
    if len(ts) < 3:
        return 0.0
    iet = np.diff(ts)
    mu = float(np.mean(iet))
    sig = float(np.std(iet, ddof=1))
    return float((sig - mu) / (sig + mu)) if (sig + mu) > 1e-12 else 0.0


def build_supra_adjacency(
    layers: list[nx.Graph],
    inter_coupling: float = 1.0,
) -> np.ndarray:
    """Construct block supra-adjacency matrix for a multiplex network with L layers."""
    l_count = len(layers)
    nodes = sorted(set().union(*(g.nodes() for g in layers)))
    n = len(nodes)
    supra = np.zeros((l_count * n, l_count * n), dtype=float)
    for alpha, g in enumerate(layers):
        adj = nx.to_numpy_array(g, nodelist=nodes, dtype=float)
        supra[alpha * n : (alpha + 1) * n, alpha * n : (alpha + 1) * n] = adj
    for a in range(l_count):
        for b in range(a + 1, l_count):
            block = inter_coupling * np.eye(n)
            supra[a * n : (a + 1) * n, b * n : (b + 1) * n] = block
            supra[b * n : (b + 1) * n, a * n : (a + 1) * n] = block
    return supra


def hypergraph_vs_simplicial_check(hyperedges: list[tuple[int, ...]]) -> dict[str, object]:
    """Audit downward closure condition distinguishing simplicial complexes from general hypergraphs."""
    edge_set = {tuple(sorted(e)) for e in hyperedges}
    higher = [e for e in edge_set if len(e) >= 3]
    missing_subfaces = 0
    for e in higher:
        for i in range(len(e)):
            sub = e[:i] + e[i + 1 :]
            if sub not in edge_set:
                missing_subfaces += 1

    # Compare clique projection vs original hyperedge count
    proj_g = nx.Graph()
    for e in edge_set:
        for i in range(len(e)):
            for j in range(i + 1, len(e)):
                proj_g.add_edge(e[i], e[j])

    return {
        "n_hyperedges": len(edge_set),
        "n_higher_order": len(higher),
        "satisfies_downward_closure": missing_subfaces == 0,
        "missing_subfaces_count": missing_subfaces,
        "projected_pairwise_edges": proj_g.number_of_edges(),
        "projected_triangles": int(sum(nx.triangles(proj_g).values()) // 3),
    }


def correlation_thresholding_vs_ggm(
    data_matrix: np.ndarray,
    corr_threshold: float = 0.25,
) -> dict[str, object]:
    """Expose naive Pearson correlation thresholding trap vs Partial Correlation & GraphicalLassoCV (GGM).

    GGM assumes multivariate Gaussianity, sparsity, and sufficient sample size (n >> p).
    """
    corr = np.corrcoef(data_matrix, rowvar=False)
    p = corr.shape[0]
    np.fill_diagonal(corr, 0.0)
    g_corr = nx.from_numpy_array((np.abs(corr) >= corr_threshold).astype(float))

    # GraphicalLassoCV sparse precision matrix (GGM)
    standardized = (data_matrix - data_matrix.mean(axis=0)) / np.maximum(1e-8, data_matrix.std(axis=0))
    model = GraphicalLassoCV(cv=3, max_iter=200).fit(standardized)
    prec = model.precision_.copy()
    np.fill_diagonal(prec, 0.0)
    g_ggm = nx.from_numpy_array((np.abs(prec) > 1e-4).astype(float))

    return {
        "corr_edges": g_corr.number_of_edges(),
        "corr_clustering": float(nx.average_clustering(g_corr)),
        "ggm_edges": g_ggm.number_of_edges(),
        "ggm_clustering": float(nx.average_clustering(g_ggm)),
        "corr_graph": g_corr,
        "ggm_graph": g_ggm,
        "p_variables": p,
    }


def evaluate_link_prediction(
    g: nx.Graph,
    test_frac: float = 0.2,
    seed: int = 42,
) -> dict[str, float]:
    """Stratified edge holdout link prediction evaluation using Common Neighbors & Adamic-Adar."""
    from sklearn.metrics import average_precision_score, roc_auc_score

    rng = np.random.default_rng(seed)
    edges = list(g.edges())
    rng.shuffle(edges)
    n_test = max(1, int(round(test_frac * len(edges))))
    test_pos = edges[:n_test]
    train_g = g.copy()
    train_g.remove_edges_from(test_pos)

    # Sample equal number of negative non-edges not in g
    nodes = list(g.nodes())
    neg_pairs = []
    seen = set(tuple(sorted(e)) for e in g.edges())
    while len(neg_pairs) < n_test:
        u, v = rng.choice(nodes, size=2, replace=False)
        pair = (min(int(u), int(v)), max(int(u), int(v)))
        if pair not in seen:
            seen.add(pair)
            neg_pairs.append(pair)

    eval_pairs = test_pos + neg_pairs
    y_true = np.array([1] * len(test_pos) + [0] * len(neg_pairs))

    cn_scores = [len(list(nx.common_neighbors(train_g, u, v))) for u, v in eval_pairs]
    aa_scores = [val for _, _, val in nx.adamic_adar_index(train_g, eval_pairs)]

    return {
        "cn_auroc": float(roc_auc_score(y_true, cn_scores)),
        "cn_auprc": float(average_precision_score(y_true, cn_scores)),
        "aa_auroc": float(roc_auc_score(y_true, aa_scores)),
        "aa_auprc": float(average_precision_score(y_true, aa_scores)),
    }
