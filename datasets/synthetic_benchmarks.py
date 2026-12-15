"""Synthetic network benchmarks with controlled equal-(N, E) comparisons and ground truth."""
from __future__ import annotations

import networkx as nx
import numpy as np


def generate_equal_ne_family(
    n: int = 300,
    m_target: int = 900,
    seed: int = 42,
) -> dict[str, nx.Graph]:
    """Generate equal-(N, E) (approximate for spatial/WS) canonical model family.

    Includes Regular Lattice, Erdos-Renyi, Watts-Strogatz, Barabasi-Albert,
    Configuration Model (matching BA degree sequence), and Random Geometric Graph.
    """
    k_even = max(2, int(round(2 * m_target / n / 2) * 2))
    m_ba = max(1, int(round(m_target / n)))

    lattice = nx.watts_strogatz_graph(n, k_even, 0.0, seed=seed)
    ws = nx.watts_strogatz_graph(n, k_even, 0.05, seed=seed)
    er = nx.gnm_random_graph(n, lattice.number_of_edges(), seed=seed)
    ba = nx.barabasi_albert_graph(n, m_ba, seed=seed)

    # Simple configuration model matching BA degree sequence
    deg_seq = [d for _, d in ba.degree()]
    cm_multi = nx.configuration_model(deg_seq, seed=seed)
    cm = nx.Graph(cm_multi)
    cm.remove_edges_from(nx.selfloop_edges(cm))

    # Random Geometric Graph tuned to approximate target edge count
    radius = float(np.sqrt((2.0 * m_target) / (np.pi * n * (n - 1)))) * 1.05
    rgg = nx.random_geometric_graph(n, radius=radius, seed=seed)

    return {
        "Lattice": lattice,
        "Erdos-Renyi": er,
        "Watts-Strogatz": ws,
        "Barabasi-Albert": ba,
        "Configuration (BA deg)": cm,
        "Random Geometric": rgg,
    }


def generate_planted_assortative_sbm(
    sizes: list[int] | None = None,
    p_in: float = 0.25,
    p_out: float = 0.015,
    seed: int = 42,
) -> tuple[nx.Graph, dict[int, int]]:
    """Generate a planted assortative Stochastic Block Model with ground-truth labels."""
    if sizes is None:
        sizes = [50, 50, 50, 50]
    k = len(sizes)
    probs = [[p_in if i == j else p_out for j in range(k)] for i in range(k)]
    g = nx.stochastic_block_model(sizes, probs, seed=seed)
    labels: dict[int, int] = {}
    for node, data in g.nodes(data=True):
        labels[int(node)] = int(data["block"])
    return g, labels


def generate_core_periphery_sbm(
    n_core: int = 40,
    n_periphery: int = 120,
    p_cc: float = 0.45,
    p_cp: float = 0.12,
    p_pp: float = 0.01,
    seed: int = 42,
) -> tuple[nx.Graph, dict[int, int]]:
    """Generate a core-periphery SBM (block 0 = core, block 1 = periphery)."""
    probs = [[p_cc, p_cp], [p_cp, p_pp]]
    g = nx.stochastic_block_model([n_core, n_periphery], probs, seed=seed)
    labels = {int(node): int(data["block"]) for node, data in g.nodes(data=True)}
    return g, labels


def generate_bipartite_benchmark(
    n_top: int = 60,
    n_bottom: int = 90,
    p_edge: float = 0.08,
    seed: int = 42,
) -> tuple[nx.Graph, set[int], set[int]]:
    """Generate a bipartite benchmark graph with explicit top and bottom node sets."""
    g = nx.bipartite.random_graph(n_top, n_bottom, p_edge, seed=seed)
    top_nodes = {n for n, d in g.nodes(data=True) if d["bipartite"] == 0}
    bottom_nodes = set(g.nodes()) - top_nodes
    return g, top_nodes, bottom_nodes
