"""Automated scientific & numerical test suite for The-Network-Science-Toolkit."""
from __future__ import annotations

import sys
from pathlib import Path

import networkx as nx
import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from datasets import (
    ensure_all_datasets,
    generate_core_periphery_sbm,
    generate_equal_ne_family,
    generate_planted_assortative_sbm,
)
from shared_utils import (
    generative_atlas_powerlaw as m3,
    geometry_curvature as m4,
    meanfield_spreading as m6,
    null_models_communities as m2,
    percolation_cascades as m5,
    representation_spectral as m1,
    sync_control as m7,
    temporal_higherorder_audit as m8,
)


def test_datasets_offline_load():
    summary = ensure_all_datasets(download=False)
    assert summary["power_grid"][0] > 400
    assert summary["yeast_ppi"][0] > 200
    assert summary["arxiv"][0] > 400
    assert summary["sociopatterns"][0] > 500


def test_module1_walks_laplacian_and_harmonic():
    # Verify A^k counts walks (including backtracking walks), not simple paths
    g = nx.path_graph(4)
    adj, _, _ = m1.graph_to_sparse_matrices(g)
    a2 = m1.walk_count_matrix(adj, 2)
    assert a2[0, 0] == 1  # walk 0 -> 1 -> 0

    # Verify zero eigenvalues of Laplacian == number of connected components
    disc = nx.disjoint_union(nx.cycle_graph(5), nx.cycle_graph(4))
    spec = m1.laplacian_spectrum_and_fiedler(disc)
    assert spec["zero_eigenvalues"] == 2
    assert spec["algebraic_connectivity"] == 0.0

    # Verify harmonic centrality remains nonzero and well-defined on disconnected graphs
    cents = m1.distance_centralities_comparison(disc)
    assert all(val > 0 for val in cents["harmonic"].values())


def test_module2_dcsbm_rejects_er_noise():
    er = nx.gnm_random_graph(120, 360, seed=7)
    _, q_er = m2.louvain_partition_and_modularity(er, seed=7)
    assert q_er > 0.15  # Louvain finds spurious positive modularity in random noise

    res_er = m2.fit_dcsbm_greedy_mdl(er, seed=7)
    assert res_er["n_blocks"] == 1  # MDL properly rejects spurious blocks on pure ER

    sbm, _ = generate_planted_assortative_sbm(sizes=[40, 40, 40], p_in=0.30, p_out=0.01, seed=7)
    res_sbm = m2.fit_dcsbm_greedy_mdl(sbm, seed=7)
    assert res_sbm["n_blocks"] >= 2


def test_module3_csn_powerlaw_and_vuong():
    rng = np.random.default_rng(123)
    # Synthetic pure Pareto tail (alpha=2.5, xmin=5)
    u = rng.uniform(0.0, 1.0, size=600)
    samples = np.floor(5.0 * (1.0 - u) ** (-1.0 / 1.5))
    fit = m3.fit_powerlaw_csn(samples, discrete=True, n_boot=30, seed=123)
    assert 2.0 < fit["alpha"] < 3.1
    vuong = m3.vuong_test_powerlaw_vs_alternatives(samples, fit["alpha"], fit["xmin"])
    assert "vs_lognormal" in vuong and "vs_weibull" in vuong


def test_module4_ricci_and_hyperbolic():
    k5 = nx.complete_graph(5)
    or_k5 = m4.ollivier_ricci_curvature(k5)
    f_k5 = m4.forman_ricci_curvature(k5, augmented=True)
    assert all(val > 0 for val in or_k5.values())
    assert all(val > 0 for val in f_k5.values())

    # Barbell bridge must have negative Ollivier-Ricci curvature
    barbell = nx.barbell_graph(5, 1)
    or_bb = m4.ollivier_ricci_curvature(barbell)
    assert min(or_bb.values()) < 0

    hg, coords = m4.generate_hyperbolic_random_graph(n=80, r_max=5.5, temperature=0.1, seed=42)
    route = m4.evaluate_hyperbolic_greedy_routing(hg, coords, n_pairs=60, seed=42)
    assert route["success_rate"] > 0.5


def test_module5_percolation_and_coupling_order():
    ba = nx.barabasi_albert_graph(200, 3, seed=42)
    mr = m5.molloy_reed_ratio(ba)
    assert mr["molloy_reed_ratio"] > 2.0
    p_vals = np.array([0.2, 0.5, 0.8])
    s_gf = m5.generating_function_giant_component(
        np.array([d for _, d in ba.degree()]), p_vals, mode="bond"
    )
    assert s_gf[-1] > s_gf[0]

    g_a = nx.erdos_renyi_graph(80, 0.08, seed=1)
    g_b = nx.erdos_renyi_graph(80, 0.08, seed=2)
    s_high_q = m5.interdependent_cascade_simulation(g_a, g_b, np.array([0.55]), coupling_q=1.0, n_trials=2)
    s_low_q = m5.interdependent_cascade_simulation(g_a, g_b, np.array([0.55]), coupling_q=0.1, n_trials=2)
    assert s_low_q[0] >= s_high_q[0]


def test_module6_epidemic_thresholds_and_sensor():
    ba = nx.barabasi_albert_graph(120, 3, seed=42)
    th = m6.epidemic_thresholds(ba)
    assert th["lambda_c_hmf_sis"] < th["T_c_sir_percolation"] < th["lambda_c_hmf_sir"]
    assert th["qmf_eigenvector_ipr"] > 0.0

    sensor = m6.friendship_paradox_sensor(ba, transmissibility=0.4, n_trials=5, seed=42)
    assert sensor["friend_mean_degree"] >= sensor["random_mean_degree"]


def test_module7_kuramoto_and_3layer_control():
    ws = nx.watts_strogatz_graph(30, 4, 0.2, seed=42)
    msf = m7.msf_eigenratio(ws)
    assert msf["eigenratio"] >= 1.0

    omega = np.linspace(-0.5, 0.5, 30)
    res_low = m7.kuramoto_rk4(ws, coupling_k=0.05, omega=omega, t_max=10.0, dt=0.05, seed=42)
    res_high = m7.kuramoto_rk4(ws, coupling_k=2.0, omega=omega, t_max=15.0, dt=0.05, seed=42)
    assert res_high["order_param_final"] > res_low["order_param_final"]

    # 3-layer control check on directed path of 6 nodes
    di_path = nx.path_graph(6, create_using=nx.DiGraph)
    liu = m7.liu_structural_controllability(di_path)
    cowan = m7.cowan_self_dynamics_drivers(di_path)
    assert liu["n_drivers"] == 1
    assert cowan["n_drivers_with_self_dynamics"] == 1

    # Practical Gramian energy increases drastically when distance from actuator is large
    a_mat = nx.to_numpy_array(di_path, dtype=float).T - 0.5 * np.eye(6)
    b1 = np.zeros((6, 1))
    b1[0, 0] = 1.0
    b6 = np.eye(6)
    e1 = m7.controllability_gramian_energy(a_mat, b1, time_horizon=2.0)
    e6 = m7.controllability_gramian_energy(a_mat, b6, time_horizon=2.0)
    assert e1["e_min"] > e6["e_min"]


def test_module8_temporal_higherorder_and_ggm():
    import pandas as pd

    # Time-respecting path check: (1,2) at t=1, (0,1) at t=5 => 0 cannot reach 2 temporally
    df = pd.DataFrame({"u": [1, 0], "v": [2, 1], "t": [1, 5]})
    reach = m8.temporal_reachability_vs_static(df, source=0, t_start=0)
    assert reach["static_reachable"] == 3
    assert reach["temporal_reachable"] == 2
    assert reach["false_static_paths"] == 1

    # Hypergraph vs Simplicial downward closure check
    chk = m8.hypergraph_vs_simplicial_check([(0, 1, 2)])
    assert chk["satisfies_downward_closure"] is False
    chk_sc = m8.hypergraph_vs_simplicial_check([(0, 1, 2), (0, 1), (0, 2), (1, 2)])
    assert chk_sc["satisfies_downward_closure"] is True

    # Pure IID Gaussian noise correlation trap vs GGM
    rng = np.random.default_rng(42)
    noise = rng.normal(size=(250, 15))
    res_corr = m8.correlation_thresholding_vs_ggm(noise, corr_threshold=0.12)
    assert res_corr["corr_edges"] >= res_corr["ggm_edges"]


def test_plotting_style_and_palette(tmp_path):
    import pandas as pd
    from shared_utils import plotting_style as ps

    ps.apply_workshop_style()
    for key in ("bg", "charcoal", "cobalt", "teal", "amber", "emerald", "crimson", "lightgray"):
        assert key in ps.PALETTE
    assert ps.PALETTE["bg"] == "#FFFFFF"

    df = pd.DataFrame([{"metric": "x", "value": 1.0}])
    ps.save_study_guide(tmp_path, df, "# Summary", "# Study Guide")
    assert (tmp_path / "summary_metrics.csv").exists()
    assert (tmp_path / "summary_report.md").exists()
    assert (tmp_path / "STUDY_GUIDE.md").exists()


def test_executable_audit_runner():
    from shared_utils import audit_runner as ar

    er = nx.gnm_random_graph(80, 240, seed=42)
    checks = ar.run_full_audit_card(er, name="ER-Test", seed=42)
    assert len(checks) == 6
    comm_check = [c for c in checks if "Community" in c["check"]][0]
    assert comm_check["status"] == "FAIL"  # Louvain finds clusters in ER while DC-SBM MDL selects K=1
    md = ar.format_audit_markdown(checks)
    assert "| Check | Status |" in md
