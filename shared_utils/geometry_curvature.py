"""Module 4 utilities: Hyperbolic Poincare disk networks, greedy routing, Ollivier-Ricci & Forman-Ricci."""
from __future__ import annotations

import networkx as nx
import numpy as np
from scipy import optimize


def hyperbolic_distance(r1: float, theta1: float, r2: float, theta2: float, zeta: float = 1.0) -> float:
    """Compute hyperbolic distance in H^2 via the hyperbolic law of cosines."""
    d_theta = np.pi - abs(np.pi - abs(theta1 - theta2))
    if np.isclose(d_theta, 0.0) and np.isclose(r1, r2):
        return 0.0
    val = (
        np.cosh(zeta * r1) * np.cosh(zeta * r2)
        - np.sinh(zeta * r1) * np.sinh(zeta * r2) * np.cos(d_theta)
    )
    return float(np.arccosh(max(1.0, val)) / zeta)


def generate_hyperbolic_random_graph(
    n: int = 200,
    alpha_h: float = 0.75,
    r_max: float = 6.5,
    temperature: float = 0.25,
    seed: int = 42,
) -> tuple[nx.Graph, dict[int, tuple[float, float]]]:
    """Generate a Popularity-Similarity Random Hyperbolic Graph in the Poincare disk H^2."""
    rng = np.random.default_rng(seed)
    u = rng.uniform(0.0, 1.0, size=n)
    # Quasi-uniform hyperbolic radial density: p(r) ~ sinh(alpha_h r)
    radii = np.arccosh(1.0 + u * (np.cosh(alpha_h * r_max) - 1.0)) / alpha_h
    angles = rng.uniform(0.0, 2.0 * np.pi, size=n)
    coords = {i: (float(radii[i]), float(angles[i])) for i in range(n)}

    g = nx.Graph()
    g.add_nodes_from(range(n))
    for i in range(n):
        ri, ti = coords[i]
        for j in range(i + 1, n):
            rj, tj = coords[j]
            d_ij = hyperbolic_distance(ri, ti, rj, tj)
            if temperature <= 1e-6:
                connect = d_ij <= r_max
            else:
                prob = 1.0 / (1.0 + np.exp((d_ij - r_max) / (2.0 * temperature)))
                connect = rng.random() < prob
            if connect:
                g.add_edge(i, j)
    return g, coords


def evaluate_hyperbolic_greedy_routing(
    g: nx.Graph,
    coords: dict[int, tuple[float, float]],
    n_pairs: int = 300,
    seed: int = 42,
) -> dict[str, float]:
    """Evaluate greedy routing success rate and mean stretch on a hyperbolic network."""
    rng = np.random.default_rng(seed)
    lcc = sorted(max(nx.connected_components(g), key=len))
    if len(lcc) < 4:
        return {"success_rate": 0.0, "mean_stretch": np.nan}

    successes = 0
    stretches = []
    for _ in range(n_pairs):
        s, t = rng.choice(lcc, size=2, replace=False)
        s, t = int(s), int(t)
        rt, tt = coords[t]
        curr = s
        visited = {curr}
        steps = 0
        reached = False
        while steps < len(lcc):
            if curr == t:
                reached = True
                break
            nbrs = list(g.neighbors(curr))
            if not nbrs:
                break
            # Pick neighbor strictly closer to t in hyperbolic metric
            curr_d = hyperbolic_distance(*coords[curr], rt, tt)
            best_nb = min(nbrs, key=lambda nb: hyperbolic_distance(*coords[nb], rt, tt))
            best_d = hyperbolic_distance(*coords[best_nb], rt, tt)
            if best_d >= curr_d or best_nb in visited:
                break
            curr = best_nb
            visited.add(curr)
            steps += 1
        if reached:
            successes += 1
            sp = nx.shortest_path_length(g, s, t)
            if sp > 0:
                stretches.append(steps / float(sp))

    return {
        "success_rate": float(successes / n_pairs),
        "mean_stretch": float(np.mean(stretches)) if stretches else np.nan,
    }


def forman_ricci_curvature(g: nx.Graph, augmented: bool = True) -> dict[tuple[int, int], float]:
    """Compute combinatorial Forman-Ricci curvature (1-complex or triangle-augmented 2-complex)."""
    curv: dict[tuple[int, int], float] = {}
    for u, v in g.edges():
        ku = g.degree(u)
        kv = g.degree(v)
        f_val = 4.0 - float(ku) - float(kv)
        if augmented:
            # Count shared neighbors (triangles containing edge (u, v))
            n_tri = len(set(g.neighbors(u)).intersection(g.neighbors(v)))
            f_val += 3.0 * float(n_tri)
        curv[(u, v)] = float(f_val)
    return curv


def ollivier_ricci_curvature(
    g: nx.Graph,
    alpha_lazy: float = 0.0,
    edges: list[tuple[int, int]] | None = None,
) -> dict[tuple[int, int], float]:
    """Compute exact Ollivier-Ricci curvature via Wasserstein-1 optimal transport (LP)."""
    edge_list = list(g.edges()) if edges is None else edges
    curv: dict[tuple[int, int], float] = {}

    def _measure(node: int) -> tuple[list[int], np.ndarray]:
        nbrs = list(g.neighbors(node))
        if not nbrs:
            return [node], np.array([1.0])
        if alpha_lazy <= 0.0:
            return nbrs, np.full(len(nbrs), 1.0 / len(nbrs))
        supp = [node] + nbrs
        weights = np.array([alpha_lazy] + [(1.0 - alpha_lazy) / len(nbrs)] * len(nbrs))
        return supp, weights

    for u, v in edge_list:
        supp_u, mu_u = _measure(u)
        supp_v, mu_v = _measure(v)
        m_u, m_v = len(supp_u), len(supp_v)

        # Hop distance matrix between support sets (max distance on connected neighbors <= 3)
        cost = np.zeros((m_u, m_v), dtype=float)
        # BFS from each support node in supp_u up to depth 3
        for i, nu in enumerate(supp_u):
            lengths = nx.single_source_shortest_path_length(g, nu, cutoff=4)
            for j, nv in enumerate(supp_v):
                cost[i, j] = float(lengths.get(nv, 4))

        # Solve Wasserstein-1 exact LP: min c^T x s.t. row sums = mu_u, col sums = mu_v
        c_vec = cost.ravel()
        a_eq = np.zeros((m_u + m_v, m_u * m_v), dtype=float)
        for i in range(m_u):
            a_eq[i, i * m_v : (i + 1) * m_v] = 1.0
        for j in range(m_v):
            a_eq[m_u + j, j :: m_v] = 1.0
        b_eq = np.concatenate([mu_u, mu_v])

        res = optimize.linprog(c_vec, A_eq=a_eq, b_eq=b_eq, bounds=(0.0, None), method="highs")
        w1 = float(res.fun) if res.success else float(np.sum(cost) / (m_u * m_v))
        curv[(u, v)] = 1.0 - w1
    return curv
