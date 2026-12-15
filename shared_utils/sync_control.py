"""Module 7 utilities: Kuramoto RK4 sync, MSF eigenratio, Liu structural control, Cowan self-loops & Gramian Wc."""
from __future__ import annotations

import networkx as nx
import numpy as np
from scipy.linalg import expm


def kuramoto_rk4(
    g: nx.Graph,
    coupling_k: float,
    omega: np.ndarray,
    t_max: float = 20.0,
    dt: float = 0.05,
    theta0: np.ndarray | None = None,
    seed: int = 42,
) -> dict[str, object]:
    """Integrate Kuramoto coupled oscillators via 4th-order Runge-Kutta (RK4)."""
    rng = np.random.default_rng(seed)
    nodelist = sorted(g.nodes())
    adj = nx.to_numpy_array(g, nodelist=nodelist, dtype=float)
    n = len(nodelist)
    theta = rng.uniform(0.0, 2.0 * np.pi, size=n) if theta0 is None else theta0.astype(float).copy()
    n_steps = int(round(t_max / dt))

    def rhs(th: np.ndarray) -> np.ndarray:
        # dtheta_i/dt = omega_i + K * sum_j A_ij sin(theta_j - theta_i)
        diff = th[None, :] - th[:, None]
        return omega + coupling_k * np.sum(adj * np.sin(diff), axis=1)

    r_traj = np.zeros(n_steps, dtype=float)
    vel_final = np.zeros(n, dtype=float)
    for step in range(n_steps):
        k1 = rhs(theta)
        k2 = rhs(theta + 0.5 * dt * k1)
        k3 = rhs(theta + 0.5 * dt * k2)
        k4 = rhs(theta + dt * k3)
        theta = theta + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        r_traj[step] = float(np.abs(np.mean(np.exp(1j * theta))))
        if step == n_steps - 1:
            vel_final = rhs(theta)

    tail_r = float(np.mean(r_traj[int(0.75 * n_steps) :]))
    freq_spread = float(np.std(vel_final))
    return {
        "order_param_final": tail_r,
        "order_param_traj": r_traj,
        "theta_final": theta,
        "freq_spread": freq_spread,
    }


def msf_eigenratio(g: nx.Graph) -> dict[str, float]:
    """Compute Laplacian eigenratio lambda_N / lambda_2 (valid only for bounded Type-II MSF regimes)."""
    if not nx.is_connected(g):
        lcc = max(nx.connected_components(g), key=len)
        g = g.subgraph(lcc)
    lap = nx.laplacian_matrix(g).toarray().astype(float)
    evals = np.sort(np.linalg.eigvalsh(lap))
    lambda_2 = float(evals[1])
    lambda_n = float(evals[-1])
    ratio = lambda_n / lambda_2 if lambda_2 > 1e-10 else np.inf
    return {"lambda_2": lambda_2, "lambda_N": lambda_n, "eigenratio": float(ratio)}


def liu_structural_controllability(di_g: nx.DiGraph) -> dict[str, object]:
    """Layer 1 (Liu, Slotine & Barabasi 2011): minimum driver nodes via directed maximum matching.

    Assumes no nodal self-dynamics (diagonal A_ii = 0).
    """
    nodes = list(di_g.nodes())
    bipartite = nx.Graph()
    left = [("L", u) for u in nodes]
    right = [("R", u) for u in nodes]
    bipartite.add_nodes_from(left, bipartite=0)
    bipartite.add_nodes_from(right, bipartite=1)
    for u, v in di_g.edges():
        bipartite.add_edge(("L", u), ("R", v))

    matching = nx.bipartite.maximum_matching(bipartite, top_nodes=left)
    matched_right = {v for k, v in matching.items() if k[0] == "L"}
    unmatched = [u for u in nodes if ("R", u) not in matched_right]
    if not unmatched and nodes:
        unmatched = [nodes[0]]
    return {
        "n_drivers": len(unmatched),
        "driver_fraction": len(unmatched) / float(max(1, len(nodes))),
        "driver_nodes": unmatched,
    }


def cowan_self_dynamics_drivers(di_g: nx.DiGraph) -> dict[str, object]:
    """Layer 2 (Cowan et al., 2012): with nodal self-dynamics (A_ii != 0), every node is self-matched;

    structural control reduces to one driver per sink strongly connected component (condensation DAG sinks).
    """
    cond = nx.condensation(di_g)
    sink_sccs = [c for c in cond.nodes() if cond.out_degree(c) == 0]
    drivers = [next(iter(cond.nodes[c]["members"])) for c in sink_sccs]
    return {
        "n_drivers_with_self_dynamics": len(drivers),
        "sink_scc_count": len(sink_sccs),
        "driver_nodes": drivers,
    }


def controllability_gramian_energy(
    a_mat: np.ndarray,
    b_mat: np.ndarray,
    time_horizon: float = 2.0,
    x_target: np.ndarray | None = None,
) -> dict[str, float]:
    """Layer 3: Exact finite-horizon Controllability Gramian W_c(T) via Van Loan block exponential.

    Computes W_c(T) = int_0^T e^{A t} B B^T e^{A^T t} dt and minimum control energy E_min.
    """
    n = a_mat.shape[0]
    bbt = b_mat @ b_mat.T
    # Van Loan (1978) block matrix: [[-A, B B^T], [0, A^T]] * T
    block = np.block([[-a_mat, bbt], [np.zeros((n, n)), a_mat.T]]) * float(time_horizon)
    exp_block = expm(block)
    f2 = exp_block[:n, n:]
    f3 = exp_block[n:, n:]
    wc = f3.T @ f2
    wc = 0.5 * (wc + wc.T)

    evals = np.linalg.eigvalsh(wc)
    lam_min = float(np.min(evals))
    lam_max = float(np.max(evals))
    cond = float(lam_max / max(1e-30, lam_min)) if lam_min > 0 else np.inf

    if x_target is None:
        x_target = np.ones(n, dtype=float) / np.sqrt(n)
    # Regularized solve if near-singular to report astronomical practical energy safely
    try:
        sol = np.linalg.solve(wc + 1e-18 * np.eye(n), x_target)
        e_min = float(x_target.T @ sol)
    except np.linalg.LinAlgError:
        e_min = np.inf

    return {
        "lambda_min_Wc": lam_min,
        "lambda_max_Wc": lam_max,
        "condition_number": cond,
        "e_min": max(0.0, e_min),
    }
