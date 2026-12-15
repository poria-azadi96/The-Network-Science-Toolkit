"""Module 5 utilities: percolation, Molloy-Reed, generating functions, attacks, and interdependent cascades."""
from __future__ import annotations

from typing import Literal

import networkx as nx
import numpy as np

from .geometry_curvature import forman_ricci_curvature, ollivier_ricci_curvature


def molloy_reed_ratio(g: nx.Graph) -> dict[str, float]:
    """Compute moments <k>, <k^2>, and Molloy-Reed ratio <k^2>/<k>.

    Valid in the uncorrelated, locally tree-like configuration model limit (N -> inf).
    """
    degs = np.array([d for _, d in g.degree()], dtype=float)
    k1 = float(np.mean(degs))
    k2 = float(np.mean(degs**2))
    ratio = k2 / k1 if k1 > 0 else 0.0
    p_c = 1.0 / (ratio - 1.0) if ratio > 2.0 else 1.0
    return {"mean_k": k1, "mean_k2": k2, "molloy_reed_ratio": ratio, "p_c_tree": float(p_c)}


def generating_function_giant_component(
    degrees: np.ndarray,
    p_values: np.ndarray,
    mode: Literal["site", "bond"] = "bond",
) -> np.ndarray:
    """Solve generating-function fixed point u = 1 - p + p*G1(u) for giant component S(p)."""
    degs = np.asarray(degrees, dtype=int)
    max_k = int(np.max(degs)) if len(degs) else 0
    counts = np.bincount(degs, minlength=max_k + 1)
    p_k = counts / float(len(degs))
    k_vals = np.arange(max_k + 1, dtype=float)
    mean_k = float(np.sum(k_vals * p_k))
    if mean_k <= 0:
        return np.zeros_like(p_values, dtype=float)

    def g0(x: float) -> float:
        return float(np.sum(p_k * (x**k_vals)))

    def g1(x: float) -> float:
        # G1(x) = sum_{k>=1} (k * P(k) / <k>) * x^{k-1}
        return float(np.sum(k_vals[1:] * p_k[1:] * (x ** (k_vals[1:] - 1.0))) / mean_k)

    s_out = np.zeros(len(p_values), dtype=float)
    for idx, p in enumerate(p_values):
        u = 0.5
        for _ in range(200):
            u_next = 1.0 - float(p) + float(p) * g1(u)
            if abs(u_next - u) < 1e-8:
                u = u_next
                break
            u = u_next
        s_val = (float(p) * (1.0 - g0(u))) if mode == "site" else (1.0 - g0(u))
        s_out[idx] = max(0.0, s_val)
    return s_out


def site_bond_percolation(
    g: nx.Graph,
    p_values: np.ndarray,
    mode: Literal["site", "bond"] = "bond",
    n_trials: int = 10,
    seed: int = 42,
) -> np.ndarray:
    """Monte Carlo simulation of giant component fraction S(p) under site or bond percolation."""
    rng = np.random.default_rng(seed)
    n = g.number_of_nodes()
    nodes = list(g.nodes())
    edges = list(g.edges())
    s_mean = np.zeros(len(p_values), dtype=float)

    for idx, p in enumerate(p_values):
        vals = []
        for _ in range(n_trials):
            if mode == "site":
                keep = [u for u in nodes if rng.random() < p]
                if not keep:
                    vals.append(0.0)
                    continue
                sub = g.subgraph(keep)
            else:
                keep_e = [e for e in edges if rng.random() < p]
                sub = nx.Graph()
                sub.add_nodes_from(nodes)
                sub.add_edges_from(keep_e)
            if sub.number_of_nodes() == 0:
                vals.append(0.0)
            else:
                lcc = len(max(nx.connected_components(sub), key=len))
                vals.append(lcc / float(n))
        s_mean[idx] = float(np.mean(vals))
    return s_mean


def attack_simulation(
    g: nx.Graph,
    strategy: Literal["random", "degree", "betweenness", "negative_ollivier", "negative_forman"],
    frac_removed: np.ndarray,
    seed: int = 42,
) -> np.ndarray:
    """Simulate node or edge-endpoint attacks across removal fractions and return LCC fraction S(f)."""
    rng = np.random.default_rng(seed)
    n = g.number_of_nodes()
    nodes = list(g.nodes())

    if strategy == "random":
        order = list(nodes)
        rng.shuffle(order)
    elif strategy == "degree":
        order = [u for u, _ in sorted(g.degree(), key=lambda x: x[1], reverse=True)]
    elif strategy == "betweenness":
        bc = nx.betweenness_centrality(g, k=min(80, n), seed=seed)
        order = [u for u, _ in sorted(bc.items(), key=lambda x: x[1], reverse=True)]
    elif strategy in {"negative_ollivier", "negative_forman"}:
        if strategy == "negative_forman":
            curv = forman_ricci_curvature(g, augmented=True)
        else:
            # Sample or compute Ollivier-Ricci on edges
            curv = ollivier_ricci_curvature(g)
        # Rank nodes by most negative incident edge curvature
        node_score = {u: 0.0 for u in nodes}
        for (u, v), k_val in curv.items():
            node_score[u] = min(node_score[u], k_val)
            node_score[v] = min(node_score[v], k_val)
        order = [u for u, _ in sorted(node_score.items(), key=lambda x: x[1])]
    else:
        raise ValueError(f"Unknown strategy: {strategy}")

    s_vals = []
    for f in frac_removed:
        k_rm = int(round(float(f) * n))
        keep = set(order[k_rm:])
        if not keep:
            s_vals.append(0.0)
            continue
        sub = g.subgraph(keep)
        lcc = len(max(nx.connected_components(sub), key=len))
        s_vals.append(lcc / float(n))
    return np.array(s_vals, dtype=float)


def interdependent_cascade_simulation(
    g_a: nx.Graph,
    g_b: nx.Graph,
    p_values: np.ndarray,
    coupling_q: float = 1.0,
    n_trials: int = 5,
    seed: int = 42,
) -> np.ndarray:
    """Simulate Buldyrev-style two-layer interdependent cascade with tunable coupling strength q in [0, 1].

    High q produces abrupt 1st-order collapse; reducing q shifts transition back to continuous 2nd-order
    (Parshani, Buldyrev & Havlin, 2010).
    """
    rng = np.random.default_rng(seed)
    nodes_a = sorted(g_a.nodes())
    nodes_b = sorted(g_b.nodes())
    n = min(len(nodes_a), len(nodes_b))
    nodes_a = nodes_a[:n]
    nodes_b = nodes_b[:n]

    s_final = np.zeros(len(p_values), dtype=float)
    for idx, p in enumerate(p_values):
        trial_lcc = []
        for _ in range(n_trials):
            # One-to-one dependency links active with probability q
            dep_active = rng.random(n) < coupling_q
            alive_a = rng.random(n) < p
            alive_b = np.ones(n, dtype=bool)
            # Initial dependency failure from A -> B
            alive_b[dep_active & (~alive_a)] = False

            for _step in range(50):
                prev_a = alive_a.copy()
                prev_b = alive_b.copy()

                # Layer A: keep only nodes in largest connected component
                idx_a = [nodes_a[i] for i in range(n) if alive_a[i]]
                if idx_a:
                    sub_a = g_a.subgraph(idx_a)
                    lcc_a = max(nx.connected_components(sub_a), key=len)
                    alive_a = np.array([nodes_a[i] in lcc_a for i in range(n)], dtype=bool)
                else:
                    alive_a[:] = False

                # Propagate A -> B on coupled nodes
                alive_b[dep_active & (~alive_a)] = False

                # Layer B: keep only nodes in largest connected component
                idx_b = [nodes_b[i] for i in range(n) if alive_b[i]]
                if idx_b:
                    sub_b = g_b.subgraph(idx_b)
                    lcc_b = max(nx.connected_components(sub_b), key=len)
                    alive_b = np.array([nodes_b[i] in lcc_b for i in range(n)], dtype=bool)
                else:
                    alive_b[:] = False

                # Propagate B -> A on coupled nodes
                alive_a[dep_active & (~alive_b)] = False

                if np.array_equal(prev_a, alive_a) and np.array_equal(prev_b, alive_b):
                    break
            trial_lcc.append(float(np.mean(alive_a)))
        s_final[idx] = float(np.mean(trial_lcc))
    return s_final
