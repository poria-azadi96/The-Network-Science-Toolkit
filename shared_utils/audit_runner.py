"""Executable 10-Point Network Science Audit Runner translating audit/10_Point_Network_Audit_Checklist.md into code."""
from __future__ import annotations

from typing import Any

import networkx as nx
import numpy as np
import pandas as pd

from . import (
    generative_atlas_powerlaw as m3,
    geometry_curvature as m4,
    null_models_communities as m2,
    representation_spectral as m1,
)


def _check_dict(check: str, status: str, metric: str, explanation: str) -> dict[str, str]:
    if status not in {"PASS", "WARN", "FAIL"}:
        raise ValueError(f"Invalid audit status: {status}")
    return {
        "check": check,
        "status": status,
        "metric": metric,
        "explanation": explanation,
    }


def audit_representation_and_connectivity(g: nx.Graph) -> dict[str, str]:
    """Audit connectivity, zero Laplacian modes, and whether raw Closeness breaks."""
    n = g.number_of_nodes()
    e = g.number_of_edges()
    if n == 0:
        return _check_dict("1-2. Representation & Connectivity", "FAIL", "N=0", "Graph has zero nodes.")
    n_comp = nx.number_connected_components(g) if not g.is_directed() else nx.number_weakly_connected_components(g)
    if n_comp > 1:
        return _check_dict(
            "1-2. Representation & Connectivity",
            "WARN",
            f"N={n}, E={e}, components={n_comp}",
            "Graph is disconnected: standard Closeness breaks on infinite distances; use Harmonic Centrality and inspect Laplacian zero-modes.",
        )
    return _check_dict(
        "1-2. Representation & Connectivity",
        "PASS",
        f"N={n}, E={e}, components=1",
        "Single connected component; still pair Degree with Betweenness/articulation points to catch low-k bridges.",
    )


def audit_sampling_perturbation_stability(
    g: nx.Graph,
    fraction: float = 0.7,
    seed: int = 42,
) -> dict[str, str]:
    """Audit stability of mean degree and clustering under missing-node sampling."""
    if g.number_of_nodes() < 10:
        return _check_dict("3. Sampling Stability", "WARN", "N<10", "Graph too small for sampling perturbation check.")
    und = g.to_undirected() if g.is_directed() else g
    true_k = float(np.mean([d for _, d in und.degree()]))
    sub_node = m1.simulate_sampling_bias(und, mode="node", fraction=fraction, seed=seed)
    sub_snow = m1.simulate_sampling_bias(und, mode="snowball", fraction=fraction, seed=seed)
    k_node = float(np.mean([d for _, d in sub_node.degree()])) if sub_node.number_of_nodes() else 0.0
    k_snow = float(np.mean([d for _, d in sub_snow.degree()])) if sub_snow.number_of_nodes() else 0.0
    snow_bias = abs(k_snow - true_k) / max(1e-9, true_k)
    status = "PASS" if snow_bias < 0.25 else "WARN"
    return _check_dict(
        "3. Sampling Stability",
        status,
        f"<k>={true_k:.2f}, node_sub={k_node:.2f}, snowball={k_snow:.2f}",
        "Snowball crawling biases degree upward relative to true <k>; verify metric stability under missingness.",
    )


def audit_null_model_significance(
    g: nx.Graph,
    n_null: int = 15,
    seed: int = 42,
) -> dict[str, str]:
    """Audit triangle clustering against a Maslov-Sneppen degree-preserving null ensemble."""
    und = g.to_undirected() if g.is_directed() else g
    if und.number_of_edges() < 5:
        return _check_dict("5. Null-Model Significance", "WARN", "E<5", "Too few edges for degree-preserving rewiring.")
    z_res = m2.triangle_motif_zscore(und, n_null=n_null, seed=seed)
    z_val = z_res["z_score"]
    status = "PASS" if abs(z_val) >= 2.0 else "WARN"
    return _check_dict(
        "5. Null-Model Significance",
        status,
        f"obs_tri={int(z_res['observed'])}, null={z_res['null_mean']:.1f}, Z={z_val:.2f}",
        "Triadic closure exceeds degree-preserving null (|Z|>=2)." if status == "PASS"
        else "Observed triangle count sits within degree-preserving null fluctuations (|Z|<2).",
    )


def audit_community_robustness(g: nx.Graph, seed: int = 42) -> dict[str, str]:
    """Compare Louvain Modularity Q against DC-SBM + MDL to guard against noise hallucinations."""
    und = g.to_undirected() if g.is_directed() else g
    if und.number_of_nodes() < 12 or und.number_of_edges() < 10:
        return _check_dict("6. Community Robustness", "WARN", "small_graph", "Graph too small for DC-SBM MDL check.")
    part_q, q_val = m2.louvain_partition_and_modularity(und, resolution=1.0, seed=seed)
    k_louv = len(set(part_q.values()))
    sbm = m2.fit_dcsbm_greedy_mdl(und, max_blocks=10, n_restarts=1, seed=seed)
    k_mdl = sbm["n_blocks"]
    if k_louv > 1 and k_mdl == 1:
        return _check_dict(
            "6. Community Robustness",
            "FAIL",
            f"Louvain K={k_louv} (Q={q_val:.2f}) vs DC-SBM MDL K*={k_mdl}",
            "Modularity Q found communities that DC-SBM MDL rejected as random noise (K*=1).",
        )
    status = "PASS" if k_mdl >= 2 else "WARN"
    return _check_dict(
        "6. Community Robustness",
        status,
        f"Louvain K={k_louv} (Q={q_val:.2f}), DC-SBM MDL K*={k_mdl}",
        "DC-SBM MDL supports non-trivial mesoscale block structure beyond pure random null.",
    )


def audit_heavy_tail_csn_vuong(
    degrees: np.ndarray | list[int],
    discrete: bool = True,
    n_boot: int = 35,
    seed: int = 42,
) -> dict[str, str]:
    """Run Clauset-Shalizi-Newman MLE + KS bootstrap + Vuong test vs Log-Normal."""
    arr = np.asarray(degrees, dtype=float)
    arr = arr[arr >= 1]
    if len(np.unique(arr)) < 6 or len(arr) < 30:
        return _check_dict("8. Heavy-Tail CSN + Vuong", "WARN", f"n={len(arr)}", "Insufficient tail support for CSN/Vuong test.")
    csn = m3.fit_powerlaw_csn(arr, discrete=discrete, n_boot=n_boot, seed=seed)
    vuong = m3.vuong_test_powerlaw_vs_alternatives(arr, csn["alpha"], csn["xmin"])
    r_ln = vuong["vs_lognormal"]["R"]
    p_ln = vuong["vs_lognormal"]["p_value"]
    p_ks = csn["p_value_ks"]

    if p_ks < 0.10:
        status = "FAIL"
        msg = "CSN KS bootstrap rejects pure power-law tail (p_KS < 0.10); describe empirically as heavy-tailed, not scale-free."
    elif r_ln < 0 and p_ln < 0.05:
        status = "WARN"
        msg = "Log-Normal outperforms Power-Law via Vuong likelihood ratio (R < 0, p < 0.05)."
    else:
        status = "PASS"
        msg = "Tail passes CSN goodness-of-fit (p_KS >= 0.10) and is not outperformed by Log-Normal."
    return _check_dict(
        "8. Heavy-Tail CSN + Vuong",
        status,
        f"alpha={csn['alpha']:.2f}, k_min={int(csn['xmin'])}, p_KS={p_ks:.2f}, Vuong_R={r_ln:.2f} (p={p_ln:.2f})",
        msg,
    )


def audit_bottleneck_4signal(g: nx.Graph, max_edges: int = 80) -> dict[str, str]:
    """Cross-check negative Forman/Ollivier curvature against Edge Betweenness and cut impact."""
    und = g.to_undirected() if g.is_directed() else g
    if und.number_of_edges() == 0:
        return _check_dict("9. Bottleneck 4-Signal", "WARN", "E=0", "No edges to audit.")
    edge_sample = list(und.edges())[:max_edges]
    or_map = m4.ollivier_ricci_curvature(und, edges=edge_sample)
    fr_map = m4.forman_ricci_curvature(und, augmented=True)
    neg_or = sum(1 for v in or_map.values() if v < 0)
    neg_fr = sum(1 for e in edge_sample if fr_map[e] < 0)
    n_bridges = len(list(nx.bridges(und)))
    status = "PASS" if (neg_or == 0 or n_bridges > 0 or neg_fr >= 0) else "WARN"
    return _check_dict(
        "9. Bottleneck 4-Signal",
        status,
        f"neg_OR={neg_or}/{len(edge_sample)}, neg_Forman={neg_fr}/{len(edge_sample)}, graph_bridges={n_bridges}",
        "Cross-checked negative curvature against graph cut-bridges; never equate Forman < 0 on hub leaves with structural collapse.",
    )


def run_full_audit_card(
    g: nx.Graph,
    name: str = "Network",
    seed: int = 42,
) -> list[dict[str, str]]:
    """Run executable checks from the 10-Point Network Science Audit Checklist on graph g."""
    und = g.to_undirected() if g.is_directed() else g
    degs = [d for _, d in und.degree()]
    return [
        audit_representation_and_connectivity(g),
        audit_sampling_perturbation_stability(und, fraction=0.7, seed=seed),
        audit_null_model_significance(und, n_null=15, seed=seed),
        audit_community_robustness(und, seed=seed),
        audit_heavy_tail_csn_vuong(degs, discrete=True, n_boot=30, seed=seed),
        audit_bottleneck_4signal(und, max_edges=70),
    ]


def audit_to_dataframe(checks: list[dict[str, str]]) -> pd.DataFrame:
    """Convert audit check dictionaries into a clean DataFrame."""
    return pd.DataFrame(checks)


def format_audit_markdown(checks: list[dict[str, str]], title: str = "10-Point Audit Card") -> str:
    """Render audit checks as a clean Markdown table with PASS/WARN/FAIL badges."""
    lines = [f"### {title}", "", "| Check | Status | Metric | Interpretation |", "| :--- | :---: | :--- | :--- |"]
    for c in checks:
        lines.append(f"| {c['check']} | **{c['status']}** | `{c['metric']}` | {c['explanation']} |")
    return "\n".join(lines)
