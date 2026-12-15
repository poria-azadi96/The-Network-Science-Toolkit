"""Module 2 utilities: null models, motif Z-scores, Modularity/Louvain, and DC-SBM + MDL."""
from __future__ import annotations

from typing import Any

import networkx as nx
import numpy as np
from scipy.special import gammaln


def maslov_sneppen_rewire(g: nx.Graph, n_swaps_factor: float = 5.0, seed: int = 42) -> nx.Graph:
    """Degree-preserving Maslov-Sneppen double-edge swap on a simple graph."""
    rewired = g.copy()
    m = rewired.number_of_edges()
    if m < 2:
        return rewired
    nswap = max(1, int(round(n_swaps_factor * m)))
    nx.double_edge_swap(rewired, nswap=nswap, max_tries=nswap * 20, seed=seed)
    return rewired


def triangle_motif_zscore(
    g: nx.Graph,
    n_null: int = 25,
    seed: int = 42,
) -> dict[str, float]:
    """Compute triangle count Z-score against a Maslov-Sneppen degree-preserving null ensemble."""
    obs = sum(nx.triangles(g).values()) / 3.0
    null_vals = []
    for i in range(n_null):
        g_null = maslov_sneppen_rewire(g, n_swaps_factor=4.0, seed=seed + i)
        null_vals.append(sum(nx.triangles(g_null).values()) / 3.0)
    mu = float(np.mean(null_vals))
    sigma = float(np.std(null_vals, ddof=1)) if len(null_vals) > 1 else 0.0
    z = (obs - mu) / sigma if sigma > 1e-12 else 0.0
    return {"observed": float(obs), "null_mean": mu, "null_std": sigma, "z_score": float(z)}


def louvain_partition_and_modularity(
    g: nx.Graph,
    resolution: float = 1.0,
    seed: int = 42,
) -> tuple[dict[Any, int], float]:
    """Run Louvain modularity optimization and return (node->community dict, Q)."""
    communities = nx.community.louvain_communities(g, resolution=resolution, seed=seed)
    q_val = float(nx.community.modularity(g, communities, resolution=resolution))
    part: dict[Any, int] = {}
    for cid, comm in enumerate(communities):
        for node in comm:
            part[node] = cid
    return part, q_val


def leiden_style_refinement(
    g: nx.Graph,
    resolution: float = 1.0,
    seed: int = 42,
) -> tuple[dict[Any, int], float]:
    """Louvain followed by connected-component refinement (guarantees connected communities)."""
    part, _ = louvain_partition_and_modularity(g, resolution=resolution, seed=seed)
    groups: dict[int, list] = {}
    for n, c in part.items():
        groups.setdefault(c, []).append(n)

    refined_comms: list[set] = []
    for nodes in groups.values():
        sub = g.subgraph(nodes)
        for comp in nx.connected_components(sub):
            refined_comms.append(set(comp))

    q_val = float(nx.community.modularity(g, refined_comms, resolution=resolution))
    refined_part: dict[Any, int] = {}
    for cid, comm in enumerate(refined_comms):
        for node in comm:
            refined_part[node] = cid
    return refined_part, q_val


def dcsbm_description_length(g: nx.Graph, partition: dict[Any, int]) -> float:
    """Compute microcanonical Degree-Corrected SBM Minimum Description Length (Peixoto, 2017 proxy).

    Lower MDL (in nats) indicates better compression without overfitting spurious blocks.
    """
    n = g.number_of_nodes()
    e_total = g.number_of_edges()
    if n == 0 or e_total == 0:
        return 0.0

    groups = sorted(set(partition.values()))
    b = len(groups)
    g_map = {grp: idx for idx, grp in enumerate(groups)}

    # Block sizes n_r and block edge matrix e_rs (counting undirected edges once on diagonal, twice symmetric)
    n_r = np.zeros(b, dtype=float)
    kappa_r = np.zeros(b, dtype=float)
    e_rs = np.zeros((b, b), dtype=float)

    for node in g.nodes():
        r = g_map[partition[node]]
        n_r[r] += 1.0
        kappa_r[r] += float(g.degree(node))

    for u, v in g.edges():
        ru = g_map[partition[u]]
        rv = g_map[partition[v]]
        if ru == rv:
            e_rs[ru, rv] += 2.0  # total half-edges inside block r
        else:
            e_rs[ru, rv] += 1.0
            e_rs[rv, ru] += 1.0

    # Microcanonical DC-SBM entropy term
    # -S_c approx -(1/2) sum_{r,s} e_rs ln(e_rs / (kappa_r kappa_s)) - sum_i ln(k_i!)
    entropy = 0.0
    for r in range(b):
        for s in range(r, b):
            ers = e_rs[r, s]
            if ers > 0:
                factor = 0.5 if r == s else 1.0
                denom = max(1e-12, kappa_r[r] * kappa_r[s])
                entropy -= factor * ers * np.log(ers / denom)
    # Degree entropy correction
    deg_term = sum(gammaln(g.degree(node) + 1.0) for node in g.nodes())
    # Model complexity penalty for partition and block matrix (Peixoto prior)
    b_pairs = b * (b + 1) / 2.0
    dl_matrix = gammaln(b_pairs + e_total) - gammaln(b_pairs) - gammaln(e_total + 1.0)
    dl_partition = n * np.log(max(1, b)) + b * np.log(max(1, n))
    return float(entropy - deg_term + dl_matrix + dl_partition)


def fit_dcsbm_greedy_mdl(
    g: nx.Graph,
    max_blocks: int = 12,
    n_restarts: int = 3,
    seed: int = 42,
) -> dict[str, Any]:
    """Fit a Degree-Corrected SBM via MDL-guided agglomerative/local greedy search.

    Automatically compares candidate block counts including K=1 (pure random graph null),
    rejecting spurious communities on random graphs when K=1 achieves lowest MDL.
    """
    rng = np.random.default_rng(seed)
    nodes = list(g.nodes())

    # Candidate 1: K=1 null (single block)
    best_part = {n: 0 for n in nodes}
    best_mdl = dcsbm_description_length(g, best_part)

    # Candidate 2: Initialize from multiple resolutions of Louvain + greedy block merges
    resolutions = np.linspace(0.4, 2.0, 5)
    for r_idx, res in enumerate(resolutions):
        for restart in range(n_restarts):
            part, _ = louvain_partition_and_modularity(g, resolution=float(res), seed=seed + r_idx * 10 + restart)
            # Local single-node greedy MDL refinement
            cur_part = dict(part)
            cur_mdl = dcsbm_description_length(g, cur_part)
            improved = True
            steps = 0
            while improved and steps < 3:
                improved = False
                steps += 1
                unique_blocks = list(set(cur_part.values()))
                if len(unique_blocks) > max_blocks:
                    continue
                order = list(nodes)
                rng.shuffle(order)
                for u in order:
                    old_b = cur_part[u]
                    nbr_blocks = {cur_part[v] for v in g.neighbors(u)} | {old_b}
                    best_local_b = old_b
                    best_local_mdl = cur_mdl
                    for cand_b in nbr_blocks:
                        if cand_b == old_b:
                            continue
                        cur_part[u] = cand_b
                        cand_mdl = dcsbm_description_length(g, cur_part)
                        if cand_mdl < best_local_mdl - 1e-6:
                            best_local_mdl = cand_mdl
                            best_local_b = cand_b
                            improved = True
                    cur_part[u] = best_local_b
                    cur_mdl = best_local_mdl

            # Relabel contiguous and check
            unique_b = sorted(set(cur_part.values()))
            remap = {old: i for i, old in enumerate(unique_b)}
            cur_part = {k: remap[v] for k, v in cur_part.items()}
            cur_mdl = dcsbm_description_length(g, cur_part)
            if cur_mdl < best_mdl:
                best_mdl = cur_mdl
                best_part = cur_part

    # Also test greedy merging down to K=1
    test_part = dict(best_part)
    while len(set(test_part.values())) > 1:
        blocks = sorted(set(test_part.values()))
        # Merge two smallest blocks to inspect coarser K
        counts = {b: sum(1 for v in test_part.values() if v == b) for b in blocks}
        b1, b2 = sorted(blocks, key=lambda x: counts[x])[:2]
        test_part = {k: (b1 if v == b2 else v) for k, v in test_part.items()}
        mdl_val = dcsbm_description_length(g, test_part)
        if mdl_val < best_mdl:
            best_mdl = mdl_val
            unique_b = sorted(set(test_part.values()))
            remap = {old: i for i, old in enumerate(unique_b)}
            best_part = {k: remap[v] for k, v in test_part.items()}

    return {
        "partition": best_part,
        "n_blocks": len(set(best_part.values())),
        "mdl": float(best_mdl),
    }
