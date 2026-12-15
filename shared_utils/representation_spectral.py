"""Module 1 utilities: representation, sparse spectral operators, centralities, and sampling."""
from __future__ import annotations

from typing import Literal

import networkx as nx
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh


def graph_to_sparse_matrices(
    g: nx.Graph,
    nodelist: list | None = None,
) -> tuple[sparse.csr_matrix, sparse.csr_matrix, list]:
    """Return sparse adjacency A and combinatorial Laplacian L = D - A."""
    if nodelist is None:
        nodelist = sorted(g.nodes())
    adj = nx.to_scipy_sparse_array(g, nodelist=nodelist, format="csr", dtype=float)
    deg = np.asarray(adj.sum(axis=1)).ravel()
    lap = sparse.diags(deg, format="csr") - adj
    return adj, lap, nodelist


def walk_count_matrix(adj: sparse.spmatrix, k: int) -> np.ndarray:
    """Compute A^k, whose (i, j) entry counts walks (not necessarily simple paths) of length k."""
    if k < 1:
        raise ValueError("Walk length k must be >= 1.")
    mat = adj.copy()
    for _ in range(k - 1):
        mat = mat @ adj
    return mat.toarray()


def laplacian_spectrum_and_fiedler(
    g: nx.Graph,
    k_eigs: int = 6,
) -> dict[str, np.ndarray | float | int]:
    """Compute smallest Laplacian eigenvalues, component count, algebraic connectivity, and Fiedler vector."""
    n = g.number_of_nodes()
    if n == 0:
        raise ValueError("Graph is empty.")
    _, lap, nodelist = graph_to_sparse_matrices(g)
    if n <= 200:
        vals, vecs = np.linalg.eigh(lap.toarray())
    else:
        k_req = min(max(k_eigs, 2), n - 1)
        vals, vecs = eigsh(lap, k=k_req, which="SM")
        order = np.argsort(vals)
        vals = vals[order]
        vecs = vecs[:, order]

    zero_count = int(np.sum(vals < 1e-8))
    lambda_2 = float(vals[1]) if len(vals) > 1 else 0.0
    fiedler = vecs[:, 1] if vecs.shape[1] > 1 else np.zeros(n)
    return {
        "eigenvalues": vals,
        "zero_eigenvalues": zero_count,
        "algebraic_connectivity": max(0.0, lambda_2),
        "fiedler_vector": fiedler,
        "nodelist": np.array(nodelist),
    }


def distance_centralities_comparison(g: nx.Graph) -> dict[str, dict]:
    """Compare standard Closeness (breaks on disconnected graphs) with Harmonic Centrality and Betweenness."""
    closeness = nx.closeness_centrality(g)
    harmonic = nx.harmonic_centrality(g)
    betweenness = nx.betweenness_centrality(g, normalized=True)
    return {
        "closeness": closeness,
        "harmonic": harmonic,
        "betweenness": betweenness,
    }


def spectral_centralities(g: nx.Graph, alpha: float = 0.85) -> dict[str, dict]:
    """Compute Eigenvector centrality (on LCC if disconnected) and PageRank."""
    if nx.is_connected(g):
        ev = nx.eigenvector_centrality_numpy(g)
    else:
        lcc = max(nx.connected_components(g), key=len)
        ev_lcc = nx.eigenvector_centrality_numpy(g.subgraph(lcc))
        ev = {n: ev_lcc.get(n, 0.0) for n in g.nodes()}
    pr = nx.pagerank(g, alpha=alpha)
    return {"eigenvector": ev, "pagerank": pr}


def structural_bridges_and_kcore(g: nx.Graph) -> dict[str, object]:
    """Identify articulation points, bridge edges, and k-core shell numbers."""
    return {
        "articulation_points": list(nx.articulation_points(g)),
        "bridges": list(nx.bridges(g)),
        "core_number": nx.core_number(g),
    }


def simulate_sampling_bias(
    g: nx.Graph,
    mode: Literal["node", "edge", "snowball"],
    fraction: float = 0.3,
    seed: int = 42,
) -> nx.Graph:
    """Simulate node, edge, or snowball/BFS sampling bias on an observed graph."""
    if not (0.0 < fraction <= 1.0):
        raise ValueError("fraction must be in (0, 1].")
    rng = np.random.default_rng(seed)
    nodes = list(g.nodes())
    target_n = max(2, int(round(fraction * len(nodes))))

    if mode == "node":
        chosen = rng.choice(nodes, size=target_n, replace=False)
        return g.subgraph(chosen).copy()

    if mode == "edge":
        edges = list(g.edges())
        target_e = max(1, int(round(fraction * len(edges))))
        idx = rng.choice(len(edges), size=target_e, replace=False)
        sub = nx.Graph()
        sub.add_edges_from([edges[int(i)] for i in idx])
        return sub

    if mode == "snowball":
        start = int(rng.choice(nodes))
        visited = [start]
        seen = {start}
        queue = [start]
        while queue and len(visited) < target_n:
            curr = queue.pop(0)
            nbrs = list(g.neighbors(curr))
            rng.shuffle(nbrs)
            for nb in nbrs:
                if nb not in seen:
                    seen.add(nb)
                    visited.append(nb)
                    queue.append(nb)
                    if len(visited) >= target_n:
                        break
        return g.subgraph(visited).copy()

    raise ValueError(f"Unknown sampling mode: {mode}")
