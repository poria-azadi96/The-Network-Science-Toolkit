"""Module 6 utilities: random walks, SIS/SIR thresholds (HMF/QMF/NB), MC spreading, Centola & sensors."""
from __future__ import annotations

import networkx as nx
import numpy as np


def random_walk_spectral_mixing(g: nx.Graph) -> dict[str, object]:
    """Compute random walk stationary distribution pi_i = k_i/(2E) and spectral mixing gap."""
    n = g.number_of_nodes()
    nodelist = sorted(g.nodes())
    adj = nx.to_numpy_array(g, nodelist=nodelist, dtype=float)
    deg = adj.sum(axis=1)
    two_e = float(deg.sum())
    pi = deg / two_e if two_e > 0 else np.full(n, 1.0 / n)

    inv_d = np.where(deg > 0, 1.0 / deg, 0.0)
    p_mat = inv_d[:, None] * adj
    # Symmetrized operator D^{1/2} P D^{-1/2} has identical real eigenvalues
    d_sqrt = np.sqrt(deg)
    d_inv_sqrt = np.where(deg > 0, 1.0 / np.sqrt(deg), 0.0)
    sym_p = (d_inv_sqrt[:, None] * adj) * d_inv_sqrt[None, :]
    evals = np.sort(np.linalg.eigvalsh(sym_p))[::-1]
    lambda_2 = float(evals[1]) if len(evals) > 1 else 0.0
    gap = float(1.0 - abs(lambda_2))
    tau_mix = float(1.0 / gap) if gap > 1e-8 else np.inf
    return {
        "stationary_pi": pi,
        "transition_matrix": p_mat,
        "second_eigenvalue": lambda_2,
        "spectral_gap": gap,
        "mixing_time_scale": tau_mix,
    }


def epidemic_thresholds(g: nx.Graph) -> dict[str, float]:
    """Compute rigorously separated SIS vs SIR epidemic thresholds and QMF hub localization IPR.

    Never conflate rate ratio lambda = beta/mu with bond transmissibility T!
    """
    nodelist = sorted(g.nodes())
    degs = np.array([g.degree(u) for u in nodelist], dtype=float)
    k1 = float(np.mean(degs))
    k2 = float(np.mean(degs**2))

    # HMF thresholds
    lambda_c_hmf_sis = k1 / k2 if k2 > 0 else np.inf
    t_c_sir_perc = k1 / (k2 - k1) if k2 > k1 else 1.0
    lambda_c_hmf_sir = k1 / (k2 - 2.0 * k1) if k2 > 2.0 * k1 else np.inf

    # QMF SIS threshold 1 / Lambda_max(A) and eigenvector localization IPR
    adj = nx.to_numpy_array(g, nodelist=nodelist, dtype=float)
    evals, evecs = np.linalg.eigh(adj)
    lambda_max_a = float(evals[-1])
    v_max = evecs[:, -1]
    v_max = v_max / max(1e-12, float(np.linalg.norm(v_max)))
    ipr = float(np.sum(v_max**4))
    lambda_c_qmf_sis = 1.0 / lambda_max_a if lambda_max_a > 0 else np.inf

    # Non-Backtracking matrix B nonzero spectrum via 2N x 2N Ihara-Bass companion matrix
    # M = [[A, D - I], [-I, 0]]; max real eigenvalue matches Lambda_max(B)
    n = len(nodelist)
    d_minus_i = np.diag(degs - 1.0)
    eye_n = np.eye(n)
    ihara_mat = np.block([[adj, d_minus_i], [-eye_n, np.zeros((n, n))]])
    nb_eigs = np.linalg.eigvals(ihara_mat)
    lambda_max_nb = float(np.max(np.real(nb_eigs)))
    t_c_nb_sir = 1.0 / lambda_max_nb if lambda_max_nb > 0 else 1.0

    return {
        "lambda_c_hmf_sis": float(lambda_c_hmf_sis),
        "T_c_sir_percolation": float(t_c_sir_perc),
        "lambda_c_hmf_sir": float(lambda_c_hmf_sir),
        "lambda_c_qmf_sis": float(lambda_c_qmf_sis),
        "T_c_nb_sir": float(t_c_nb_sir),
        "qmf_eigenvector_ipr": ipr,
        "lambda_max_A": lambda_max_a,
        "lambda_max_B": lambda_max_nb,
    }


def simulate_sis_mc(
    g: nx.Graph,
    beta: float,
    mu: float = 0.2,
    t_steps: int = 120,
    init_frac: float = 0.1,
    n_trials: int = 10,
    seed: int = 42,
) -> float:
    """Discrete-time synchronous Monte Carlo SIS simulation returning late-time endemic fraction."""
    rng = np.random.default_rng(seed)
    nodes = sorted(g.nodes())
    idx_map = {u: i for i, u in enumerate(nodes)}
    adj_list = [[idx_map[v] for v in g.neighbors(u)] for u in nodes]
    n = len(nodes)

    endemic_vals = []
    for _ in range(n_trials):
        infected = rng.random(n) < init_frac
        if not np.any(infected):
            infected[0] = True
        tail_rho = []
        for t in range(t_steps):
            new_inf = infected.copy()
            for i in range(n):
                if infected[i]:
                    if rng.random() < mu:
                        new_inf[i] = False
                else:
                    n_inf_nbrs = sum(1 for nb in adj_list[i] if infected[nb])
                    if n_inf_nbrs > 0:
                        p_inf = 1.0 - (1.0 - beta) ** n_inf_nbrs
                        if rng.random() < p_inf:
                            new_inf[i] = True
            infected = new_inf
            if t >= int(0.75 * t_steps):
                tail_rho.append(float(np.mean(infected)))
            if not np.any(infected):
                tail_rho.append(0.0)
                break
        endemic_vals.append(float(np.mean(tail_rho)))
    return float(np.mean(endemic_vals))


def simulate_sir_mc(
    g: nx.Graph,
    transmissibility: float,
    n_trials: int = 20,
    seed: int = 42,
) -> dict[str, float]:
    """Discrete-generation SIR simulation with bond transmissibility T in [0, 1]."""
    rng = np.random.default_rng(seed)
    nodes = sorted(g.nodes())
    idx_map = {u: i for i, u in enumerate(nodes)}
    adj_list = [[idx_map[v] for v in g.neighbors(u)] for u in nodes]
    n = len(nodes)

    final_sizes = []
    peak_times = []
    for _ in range(n_trials):
        state = np.zeros(n, dtype=int)  # 0=S, 1=I, 2=R
        seed_node = int(rng.integers(0, n))
        state[seed_node] = 1
        frontier = [seed_node]
        t_step = 0
        max_i = 1
        peak_t = 0
        while frontier:
            t_step += 1
            next_frontier = []
            for u in frontier:
                for v in adj_list[u]:
                    if state[v] == 0 and rng.random() < transmissibility:
                        state[v] = 1
                        next_frontier.append(v)
                state[u] = 2
            frontier = next_frontier
            if len(frontier) > max_i:
                max_i = len(frontier)
                peak_t = t_step
        final_sizes.append(float(np.mean(state == 2)))
        peak_times.append(float(peak_t))
    return {"mean_final_size": float(np.mean(final_sizes)), "mean_peak_time": float(np.mean(peak_times))}


def simulate_complex_contagion(
    g: nx.Graph,
    threshold_theta: int = 2,
    seed_cluster_size: int = 3,
    max_steps: int = 40,
    seed: int = 42,
) -> list[float]:
    """Centola-style complex threshold contagion (requires >= theta active neighbors)."""
    rng = np.random.default_rng(seed)
    nodes = sorted(g.nodes())
    start = int(rng.choice(nodes))
    nbrs = list(g.neighbors(start))
    adopted = {start} | set(nbrs[: max(0, seed_cluster_size - 1)])

    history = [len(adopted) / float(len(nodes))]
    for _ in range(max_steps):
        new_adopters = set()
        for u in nodes:
            if u not in adopted:
                active_nbrs = sum(1 for v in g.neighbors(u) if v in adopted)
                if active_nbrs >= threshold_theta:
                    new_adopters.add(u)
        if not new_adopters:
            break
        adopted |= new_adopters
        history.append(len(adopted) / float(len(nodes)))
    return history


def simulate_bounded_confidence_opinion(
    g: nx.Graph,
    epsilon: float = 0.25,
    mu: float = 0.3,
    steps: int = 400,
    seed: int = 42,
) -> np.ndarray:
    """Deffuant-Weisbuch bounded confidence opinion dynamics on a network."""
    rng = np.random.default_rng(seed)
    nodes = sorted(g.nodes())
    idx_map = {u: i for i, u in enumerate(nodes)}
    edges = [(idx_map[u], idx_map[v]) for u, v in g.edges()]
    opinions = rng.uniform(0.0, 1.0, size=len(nodes))
    if not edges:
        return opinions
    for _ in range(steps):
        u, v = edges[int(rng.integers(0, len(edges)))]
        diff = opinions[v] - opinions[u]
        if abs(diff) <= epsilon:
            opinions[u] += mu * diff
            opinions[v] -= mu * diff
    return opinions


def friendship_paradox_sensor(
    g: nx.Graph,
    transmissibility: float = 0.35,
    sample_frac: float = 0.15,
    n_trials: int = 20,
    seed: int = 42,
) -> dict[str, float]:
    """Compare mean degree and SIR infection arrival time of random vs friend-nominated sensor cohorts."""
    rng = np.random.default_rng(seed)
    nodes = sorted(g.nodes())
    idx_map = {u: i for i, u in enumerate(nodes)}
    adj_list = [[idx_map[v] for v in g.neighbors(u)] for u in nodes]
    n = len(nodes)
    k_sample = max(5, int(round(sample_frac * n)))

    rand_degs = []
    friend_degs = []
    lead_times = []

    for _ in range(n_trials):
        rand_cohort = rng.choice(n, size=k_sample, replace=False)
        friend_cohort = []
        for u in rand_cohort:
            nbrs = adj_list[int(u)]
            friend_cohort.append(int(rng.choice(nbrs)) if nbrs else int(u))
        friend_cohort = np.array(friend_cohort, dtype=int)

        rand_degs.append(float(np.mean([len(adj_list[i]) for i in rand_cohort])))
        friend_degs.append(float(np.mean([len(adj_list[i]) for i in friend_cohort])))

        # Simulate SIR wave and record first infection step in each cohort
        inf_time = np.full(n, np.inf)
        s0 = int(rng.integers(0, n))
        inf_time[s0] = 0.0
        frontier = [s0]
        t_step = 0
        while frontier:
            t_step += 1
            nxt = []
            for u in frontier:
                for v in adj_list[u]:
                    if np.isinf(inf_time[v]) and rng.random() < transmissibility:
                        inf_time[v] = float(t_step)
                        nxt.append(v)
            frontier = nxt

        r_times = inf_time[rand_cohort]
        f_times = inf_time[friend_cohort]
        valid_r = r_times[np.isfinite(r_times)]
        valid_f = f_times[np.isfinite(f_times)]
        if len(valid_r) > 0 and len(valid_f) > 0:
            lead_times.append(float(np.mean(valid_r) - np.mean(valid_f)))

    return {
        "random_mean_degree": float(np.mean(rand_degs)),
        "friend_mean_degree": float(np.mean(friend_degs)),
        "mean_sensor_lead_time": float(np.mean(lead_times)) if lead_times else 0.0,
    }
