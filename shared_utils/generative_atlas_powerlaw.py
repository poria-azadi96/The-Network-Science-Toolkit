"""Module 3 utilities: generative model atlas, Clauset-Shalizi-Newman MLE, KS & Vuong tests."""
from __future__ import annotations

import networkx as nx
import numpy as np
from scipy import optimize, special, stats


def generate_fitness_network(n: int = 300, m: int = 3, seed: int = 42) -> nx.Graph:
    """Bianconi-Barabasi fitness model (attachment probability proportional to fitness * degree)."""
    rng = np.random.default_rng(seed)
    g = nx.complete_graph(m + 1)
    fitness = rng.uniform(0.2, 1.0, size=n)
    deg = np.zeros(n, dtype=float)
    for i in range(m + 1):
        deg[i] = float(g.degree(i))
    for new_u in range(m + 1, n):
        g.add_node(new_u)
        weights = fitness[:new_u] * deg[:new_u]
        probs = weights / weights.sum()
        targets = rng.choice(new_u, size=m, replace=False, p=probs)
        for t in targets:
            g.add_edge(new_u, int(t))
            deg[new_u] += 1.0
            deg[int(t)] += 1.0
    return g


def generate_duplication_divergence(n: int = 300, p_retain: float = 0.55, seed: int = 42) -> nx.Graph:
    """Biologically motivated duplication-divergence network model."""
    rng = np.random.default_rng(seed)
    g = nx.complete_graph(4)
    for new_u in range(4, n):
        parent = int(rng.integers(0, new_u))
        nbrs = list(g.neighbors(parent))
        g.add_node(new_u)
        retained = 0
        for nb in nbrs:
            if rng.random() < p_retain:
                g.add_edge(new_u, nb)
                retained += 1
        if retained == 0 and nbrs:
            g.add_edge(new_u, int(rng.choice(nbrs)))
    return g


def generate_waxman_spatial(n: int = 300, alpha: float = 0.25, beta: float = 0.25, seed: int = 42) -> nx.Graph:
    """Generate a Waxman spatial distance-decay network in [0, 1]^2."""
    return nx.waxman_graph(n, beta=beta, alpha=alpha, seed=seed)


def empirical_ccdf(values: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Compute empirical Complementary CDF P(X >= x) for sorted unique support."""
    arr = np.sort(np.asarray(values, dtype=float))
    arr = arr[arr > 0]
    uniq, counts = np.unique(arr, return_counts=True)
    cum_tail = np.cumsum(counts[::-1])[::-1]
    ccdf = cum_tail / float(len(arr))
    return uniq, ccdf


def ols_loglog_histogram_bias(values: np.ndarray, n_bins: int = 15) -> dict[str, float]:
    """Demonstrate biased OLS slope on linearly binned log-log degree histogram."""
    arr = np.asarray(values, dtype=float)
    arr = arr[arr > 0]
    counts, edges = np.histogram(arr, bins=n_bins, density=True)
    centers = 0.5 * (edges[:-1] + edges[1:])
    mask = counts > 0
    if np.sum(mask) < 2:
        return {"alpha_ols": np.nan, "r2": np.nan}
    log_x = np.log10(centers[mask])
    log_y = np.log10(counts[mask])
    slope, intercept, r_val, _, _ = stats.linregress(log_x, log_y)
    return {"alpha_ols": float(-slope), "r2": float(r_val**2), "intercept": float(intercept)}


def _discrete_powerlaw_loglik(tail: np.ndarray, alpha: float, xmin: float) -> float:
    z = float(special.zeta(alpha, xmin))
    return float(-len(tail) * np.log(z) - alpha * np.sum(np.log(tail)))


def fit_powerlaw_csn(
    values: np.ndarray,
    discrete: bool = True,
    n_boot: int = 80,
    seed: int = 42,
) -> dict[str, float]:
    """Fit power law via Clauset-Shalizi-Newman (2009) MLE + KS minimization + bootstrap GOF."""
    arr = np.sort(np.asarray(values, dtype=float))
    arr = arr[arr >= 1]
    unique_x = np.unique(arr)
    if len(unique_x) < 5:
        raise ValueError("Not enough unique values for tail fitting.")

    best_ks = np.inf
    best_xmin = float(unique_x[0])
    best_alpha = 2.0

    # Candidate xmin values leaving at least 20 tail points (or half array if small)
    min_tail = min(20, max(5, len(arr) // 3))
    candidates = [x for x in unique_x if np.sum(arr >= x) >= min_tail]
    if not candidates:
        candidates = [float(unique_x[0])]

    for xmin in candidates:
        tail = arr[arr >= xmin]
        n_tail = len(tail)
        if discrete:
            # Continuous approximation initial guess -> exact Hurwitz zeta MLE
            alpha_init = 1.0 + n_tail / max(1e-9, float(np.sum(np.log(tail / (xmin - 0.5)))))
            res = optimize.minimize_scalar(
                lambda a: -_discrete_powerlaw_loglik(tail, a, xmin),
                bounds=(1.05, 8.0),
                method="bounded",
            )
            alpha = float(res.x) if res.success else float(alpha_init)
            # Theoretical CCDF at tail points
            uniq_t = np.unique(tail)
            z_norm = float(special.zeta(alpha, xmin))
            cdf_fit = np.array([1.0 - float(special.zeta(alpha, x)) / z_norm for x in uniq_t])
            cdf_emp = np.array([np.mean(tail < x) for x in uniq_t])
            ks_dist = float(np.max(np.abs(cdf_emp - cdf_fit)))
        else:
            alpha = float(1.0 + n_tail / max(1e-9, float(np.sum(np.log(tail / xmin)))))
            cdf_emp = np.arange(n_tail) / float(n_tail)
            cdf_fit = 1.0 - (tail / xmin) ** (1.0 - alpha)
            ks_dist = float(np.max(np.abs(cdf_emp - cdf_fit)))

        if ks_dist < best_ks:
            best_ks = ks_dist
            best_xmin = float(xmin)
            best_alpha = float(alpha)

    # Parametric bootstrap goodness-of-fit p-value on tail
    rng = np.random.default_rng(seed)
    tail_obs = arr[arr >= best_xmin]
    n_tail = len(tail_obs)
    ge_count = 0
    for _ in range(n_boot):
        u = rng.uniform(0.0, 1.0, size=n_tail)
        if discrete:
            syn = np.floor((best_xmin - 0.5) * (1.0 - u) ** (-1.0 / (best_alpha - 1.0)) + 0.5)
            syn = np.maximum(syn, best_xmin)
            uniq_s = np.unique(syn)
            alpha_s = float(1.0 + n_tail / max(1e-9, float(np.sum(np.log(syn / (best_xmin - 0.5))))))
            alpha_s = float(np.clip(alpha_s, 1.05, 8.0))
            z_s = float(special.zeta(alpha_s, best_xmin))
            cdf_s_fit = np.array([1.0 - float(special.zeta(alpha_s, x)) / z_s for x in uniq_s])
            cdf_s_emp = np.array([np.mean(syn < x) for x in uniq_s])
            ks_s = float(np.max(np.abs(cdf_s_emp - cdf_s_fit)))
        else:
            syn = best_xmin * (1.0 - u) ** (-1.0 / (best_alpha - 1.0))
            syn = np.sort(syn)
            alpha_s = float(1.0 + n_tail / max(1e-9, float(np.sum(np.log(syn / best_xmin)))))
            ks_s = float(np.max(np.abs(np.arange(n_tail) / n_tail - (1.0 - (syn / best_xmin) ** (1.0 - alpha_s)))))
        if ks_s >= best_ks:
            ge_count += 1

    p_ks = float(ge_count / max(1, n_boot))
    return {
        "alpha": best_alpha,
        "xmin": best_xmin,
        "n_tail": int(n_tail),
        "ks_distance": float(best_ks),
        "p_value_ks": p_ks,
    }


def vuong_test_powerlaw_vs_alternatives(
    values: np.ndarray,
    alpha: float,
    xmin: float,
) -> dict[str, dict[str, float]]:
    """Vuong likelihood-ratio test comparing discrete/continuous power-law tail vs Log-Normal and Weibull."""
    tail = np.asarray(values, dtype=float)
    tail = tail[tail >= xmin]
    n = len(tail)
    if n < 5:
        raise ValueError("Tail too short for Vuong test.")

    # Pointwise log-likelihoods for Power-Law (continuous truncated density for clean comparison across models)
    ll_pl = np.log((alpha - 1.0) / xmin) - alpha * np.log(tail / xmin)

    # Truncated Log-Normal MLE on tail
    log_t = np.log(tail)
    mu_ln = float(np.mean(log_t))
    sig_ln = max(1e-4, float(np.std(log_t, ddof=0)))
    norm_const_ln = max(1e-12, float(1.0 - stats.norm.cdf((np.log(xmin) - mu_ln) / sig_ln)))
    ll_ln = stats.lognorm.logpdf(tail, s=sig_ln, scale=np.exp(mu_ln)) - np.log(norm_const_ln)

    # Truncated Weibull (stretched exponential) fit on tail
    shifted = tail / xmin
    # MLE via scipy weibull_min with fixed loc=0 on tail, normalized by survival at xmin
    try:
        c_wb, _, scale_wb = stats.weibull_min.fit(tail, floc=0)
        surv_wb = max(1e-12, float(stats.weibull_min.sf(xmin, c=c_wb, scale=scale_wb)))
        ll_wb = stats.weibull_min.logpdf(tail, c=c_wb, scale=scale_wb) - np.log(surv_wb)
    except Exception:
        ll_wb = ll_ln.copy()

    def _vuong(ll1: np.ndarray, ll2: np.ndarray) -> dict[str, float]:
        diff = ll1 - ll2
        r_stat = float(np.sum(diff))
        std_d = float(np.std(diff, ddof=1))
        if std_d < 1e-12:
            return {"R": r_stat, "z": 0.0, "p_value": 1.0}
        z = float(r_stat / (np.sqrt(n) * std_d))
        p_val = float(2.0 * (1.0 - stats.norm.cdf(abs(z))))
        return {"R": r_stat, "z": z, "p_value": p_val}

    return {
        "vs_lognormal": _vuong(ll_pl, ll_ln),
        "vs_weibull": _vuong(ll_pl, ll_wb),
    }
