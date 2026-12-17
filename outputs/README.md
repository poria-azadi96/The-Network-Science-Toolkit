# Visual Study Gallery & Module Outputs (`outputs/`)

Browse all **40 high-resolution figures**, quantitative CSVs, and self-contained **`STUDY_GUIDE.md`** walkthroughs generated directly from the 8 research notebooks (`python run_all_notebooks.py`).

## Quick Index

| Module | Study Guide | Summary Report | Metrics CSV |
| :--- | :--- | :--- | :--- |
| **Module 01: From Reality to Graph — Representation, Spectrum & Centrality** | [`STUDY_GUIDE.md`](module_01/STUDY_GUIDE.md) | [`summary_report.md`](module_01/summary_report.md) | [`summary_metrics.csv`](module_01/summary_metrics.csv) |
| **Module 02: Null Models, Statistical Inference & The Community Detection Trap** | [`STUDY_GUIDE.md`](module_02/STUDY_GUIDE.md) | [`summary_report.md`](module_02/summary_report.md) | [`summary_metrics.csv`](module_02/summary_metrics.csv) |
| **Module 03: Atlas of Network Models & The Scale-Free Courtroom** | [`STUDY_GUIDE.md`](module_03/STUDY_GUIDE.md) | [`summary_report.md`](module_03/summary_report.md) | [`summary_metrics.csv`](module_03/summary_metrics.csv) |
| **Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature** | [`STUDY_GUIDE.md`](module_04/STUDY_GUIDE.md) | [`summary_report.md`](module_04/summary_report.md) | [`summary_metrics.csv`](module_04/summary_metrics.csv) |
| **Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades** | [`STUDY_GUIDE.md`](module_05/STUDY_GUIDE.md) | [`summary_report.md`](module_05/summary_report.md) | [`summary_metrics.csv`](module_05/summary_metrics.csv) |
| **Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion** | [`STUDY_GUIDE.md`](module_06/STUDY_GUIDE.md) | [`summary_report.md`](module_06/summary_report.md) | [`summary_metrics.csv`](module_06/summary_metrics.csv) |
| **Module 07: Collective Synchronization & The Control Paradox** | [`STUDY_GUIDE.md`](module_07/STUDY_GUIDE.md) | [`summary_report.md`](module_07/summary_report.md) | [`summary_metrics.csv`](module_07/summary_metrics.csv) |
| **Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit** | [`STUDY_GUIDE.md`](module_08/STUDY_GUIDE.md) | [`summary_report.md`](module_08/summary_report.md) | [`summary_metrics.csv`](module_08/summary_metrics.csv) |

---

## Module 01: From Reality to Graph — Representation, Spectrum & Centrality

- **Full Annotated Walkthrough:** [`module_01/STUDY_GUIDE.md`](module_01/STUDY_GUIDE.md)

# Module 1 Classroom Summary
- **Power Grid ($N=486, E=660$):** $\lambda_2 = 0.00085$, 64 articulation points.
- **Walks vs. Paths:** $(A^3)_{0,1} = 2$ on $P_4$ due to backtracking walks.
- **Bridge Paradox:** Node 16 ($k=2$) achieves Betweenness $= 0.5333$ vs. $K_8$ hub ($k=7$, BC $= 0.0000$).
- **Caveat:** Topological analysis of the power grid graph alone does NOT determine real AC/DC electrical power-flow stability or voltage collapse.

### Figure 1: `fig01_network_taxonomy_and_representations.png`

![Module 01: From Reality to Graph — Representation, Spectrum & Centrality - Figure 1](module_01/fig01_network_taxonomy_and_representations.png)

### Figure 2: `fig02_fiedler_spectral_partitioning.png`

![Module 01: From Reality to Graph — Representation, Spectrum & Centrality - Figure 2](module_01/fig02_fiedler_spectral_partitioning.png)

### Figure 3: `fig03_powergrid_centrality_and_kcore.png`

![Module 01: From Reality to Graph — Representation, Spectrum & Centrality - Figure 3](module_01/fig03_powergrid_centrality_and_kcore.png)

### Figure 4: `fig04_sampling_bias_and_missing_links.png`

![Module 01: From Reality to Graph — Representation, Spectrum & Centrality - Figure 4](module_01/fig04_sampling_bias_and_missing_links.png)

### Figure 5: `fig05_audit_walks_closeness_bridge_paradox.png`

![Module 01: From Reality to Graph — Representation, Spectrum & Centrality - Figure 5](module_01/fig05_audit_walks_closeness_bridge_paradox.png)


---

## Module 02: Null Models, Statistical Inference & The Community Detection Trap

- **Full Annotated Walkthrough:** [`module_02/STUDY_GUIDE.md`](module_02/STUDY_GUIDE.md)

# Module 2 Classroom Summary
- **Yeast PPI Triangles:** Observed $= 381$ vs. Null $= 154.0 \pm 10.5$ ($Z = 21.57$).
- **ER Noise Illusion:** Louvain finds $K=10$ ($Q=0.36$); DC-SBM MDL selects $K=1$.
- **Resolution Limit:** Ring of 32 $K_4$ cliques merges down to $K=14$ under standard $Q$.

### Figure 1: `fig01_null_models_visual_comparison.png`

![Module 02: Null Models, Statistical Inference & The Community Detection Trap - Figure 1](module_02/fig01_null_models_visual_comparison.png)

### Figure 2: `fig02_yeast_ppi_motif_zscore_and_partitions.png`

![Module 02: Null Models, Statistical Inference & The Community Detection Trap - Figure 2](module_02/fig02_yeast_ppi_motif_zscore_and_partitions.png)

### Figure 3: `fig03_resolution_and_degeneracy_landscape.png`

![Module 02: Null Models, Statistical Inference & The Community Detection Trap - Figure 3](module_02/fig03_resolution_and_degeneracy_landscape.png)

### Figure 4: `fig04_resolution_limit_ring_of_cliques.png`

![Module 02: Null Models, Statistical Inference & The Community Detection Trap - Figure 4](module_02/fig04_resolution_limit_ring_of_cliques.png)

### Figure 5: `fig05_nonassortative_blocks_and_mdl_audit.png`

![Module 02: Null Models, Statistical Inference & The Community Detection Trap - Figure 5](module_02/fig05_nonassortative_blocks_and_mdl_audit.png)


---

## Module 03: Atlas of Network Models & The Scale-Free Courtroom

- **Full Annotated Walkthrough:** [`module_03/STUDY_GUIDE.md`](module_03/STUDY_GUIDE.md)

# Module 3 Classroom Summary
- **CSN Power-Law (arXiv):** $\hat{\alpha}=1.851$, $k_{\min}=3$, $p_{\mathrm{KS}}=0.967$.
- **Vuong Test:** vs Log-Normal $R=28.54$ ($p=0.000$); vs Weibull $R=41.60$ ($p=0.000$).
- **OLS Bias:** Naive log-log OLS gives $\alpha_{\mathrm{OLS}}=1.40$.

### Figure 1: `fig01_equal_ne_visual_topologies.png`

![Module 03: Atlas of Network Models & The Scale-Free Courtroom - Figure 1](module_03/fig01_equal_ne_visual_topologies.png)

### Figure 2: `fig02_small_world_ws_phase_window.png`

![Module 03: Atlas of Network Models & The Scale-Free Courtroom - Figure 2](module_03/fig02_small_world_ws_phase_window.png)

### Figure 3: `fig03_arxiv_scale_free_courtroom.png`

![Module 03: Atlas of Network Models & The Scale-Free Courtroom - Figure 3](module_03/fig03_arxiv_scale_free_courtroom.png)

### Figure 4: `fig04_ols_disaster_vs_mle_accuracy.png`

![Module 03: Atlas of Network Models & The Scale-Free Courtroom - Figure 4](module_03/fig04_ols_disaster_vs_mle_accuracy.png)

### Figure 5: `fig05_mechanism_nonidentifiability_and_ggm_vs_gnm.png`

![Module 03: Atlas of Network Models & The Scale-Free Courtroom - Figure 5](module_03/fig05_mechanism_nonidentifiability_and_ggm_vs_gnm.png)


---

## Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature

- **Full Annotated Walkthrough:** [`module_04/STUDY_GUIDE.md`](module_04/STUDY_GUIDE.md)

# Module 4 Classroom Summary
- **Poincare Disk ($N=140, T=0.2$):** Clustering $= 0.686$, Greedy Routing Success $= 100.0%$ (Stretch $= 1.02$).
- **Ollivier vs Forman (Yeast PPI):** $r = 0.39$; 6 edges disconnect subgraph upon removal.

### Figure 1: `fig01_poincare_disk_and_geodesic_routing.png`

![Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature - Figure 1](module_04/fig01_poincare_disk_and_geodesic_routing.png)

### Figure 2: `fig02_euclidean_vs_hyperbolic_dual_puzzle.png`

![Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature - Figure 2](module_04/fig02_euclidean_vs_hyperbolic_dual_puzzle.png)

### Figure 3: `fig03_curvature_motif_gallery.png`

![Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature - Figure 3](module_04/fig03_curvature_motif_gallery.png)

### Figure 4: `fig04_ollivier_vs_forman_disagreement.png`

![Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature - Figure 4](module_04/fig04_ollivier_vs_forman_disagreement.png)

### Figure 5: `fig05_bottleneck_cross_validation_audit.png`

![Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature - Figure 5](module_04/fig05_bottleneck_cross_validation_audit.png)


---

## Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades

- **Full Annotated Walkthrough:** [`module_05/STUDY_GUIDE.md`](module_05/STUDY_GUIDE.md)

# Module 5 Classroom Summary
- **BA vs ER Molloy-Reed:** BA $\langle k^2\rangle/\langle k\rangle = 12.45$ ($p_c\approx0.09$) vs. ER $6.90$.
- **Power Grid 15% Removal:** Betweenness drops $S$ to $0.169$ vs Random $0.516$.
- **Caveat:** Topological analysis of the power grid graph alone does NOT determine real AC/DC electrical power-flow stability or voltage collapse.

### Figure 1: `fig01_percolation_visual_snapshots.png`

![Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades - Figure 1](module_05/fig01_percolation_visual_snapshots.png)

### Figure 2: `fig02_generating_functions_and_molloy_reed.png`

![Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades - Figure 2](module_05/fig02_generating_functions_and_molloy_reed.png)

### Figure 3: `fig03_robust_yet_fragile_ba_vs_er.png`

![Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades - Figure 3](module_05/fig03_robust_yet_fragile_ba_vs_er.png)

### Figure 4: `fig04_interdependent_cascade_coupling_q.png`

![Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades - Figure 4](module_05/fig04_interdependent_cascade_coupling_q.png)

### Figure 5: `fig05_powergrid_attacks_and_load_cascade.png`

![Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades - Figure 5](module_05/fig05_powergrid_attacks_and_load_cascade.png)


---

## Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion

- **Full Annotated Walkthrough:** [`module_06/STUDY_GUIDE.md`](module_06/STUDY_GUIDE.md)

# Module 6 Classroom Summary
- **Thresholds (BA, N=160):** $\lambda_c^{\mathrm{HMF-SIS}}=0.085$, $\lambda_c^{\mathrm{QMF}}=0.094$, $T_c^{\mathrm{SIR}}=0.093$, $T_c^{\mathrm{NB}}=0.116$.
- **Hub Localization:** Star+Ring IPR $= 0.197$ vs Regular $0.016$.
- **SocioPatterns Sensor:** Friend degree $20.4$ vs Random $20.1$ (lead $= -0.03$ steps).

### Figure 1: `fig01_random_walk_mixing_and_stationary.png`

![Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion - Figure 1](module_06/fig01_random_walk_mixing_and_stationary.png)

### Figure 2: `fig02_epidemic_thresholds_sis_vs_sir.png`

![Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion - Figure 2](module_06/fig02_epidemic_thresholds_sis_vs_sir.png)

### Figure 3: `fig03_centola_simple_vs_complex_contagion.png`

![Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion - Figure 3](module_06/fig03_centola_simple_vs_complex_contagion.png)

### Figure 4: `fig04_opinion_dynamics_bounded_confidence.png`

![Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion - Figure 4](module_06/fig04_opinion_dynamics_bounded_confidence.png)

### Figure 5: `fig05_hub_localization_and_friendship_sensor.png`

![Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion - Figure 5](module_06/fig05_hub_localization_and_friendship_sensor.png)


---

## Module 07: Collective Synchronization & The Control Paradox

- **Full Annotated Walkthrough:** [`module_07/STUDY_GUIDE.md`](module_07/STUDY_GUIDE.md)

# Module 7 Classroom Summary
- **Power Grid Subnetwork MSF Eigenratio:** $\lambda_N/\lambda_2 = 170.10$.
- **Layers 1 vs 2:** Liu $N_D=29$ (driver mean deg $1.5$ vs net $2.8$) vs Cowan $N_D=7$.
- **Layer 3 Energy ($M=1$ vs $M=25$):** $E_{\min}=1.99e+18$ drops to $1.49e+00$.

### Figure 1: `fig01_kuramoto_phasor_circle_and_dynamics.png`

![Module 07: Collective Synchronization & The Control Paradox - Figure 1](module_07/fig01_kuramoto_phasor_circle_and_dynamics.png)

### Figure 2: `fig02_standard_vs_explosive_synchronization.png`

![Module 07: Collective Synchronization & The Control Paradox - Figure 2](module_07/fig02_standard_vs_explosive_synchronization.png)

### Figure 3: `fig03_layer1_vs_layer2_matching_and_selfloops.png`

![Module 07: Collective Synchronization & The Control Paradox - Figure 3](module_07/fig03_layer1_vs_layer2_matching_and_selfloops.png)

### Figure 4: `fig04_layer3_gramian_energy_and_horizon.png`

![Module 07: Collective Synchronization & The Control Paradox - Figure 4](module_07/fig04_layer3_gramian_energy_and_horizon.png)

### Figure 5: `fig05_sync_vs_control_synthesis_dashboard.png`

![Module 07: Collective Synchronization & The Control Paradox - Figure 5](module_07/fig05_sync_vs_control_synthesis_dashboard.png)


---

## Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit

- **Full Annotated Walkthrough:** [`module_08/STUDY_GUIDE.md`](module_08/STUDY_GUIDE.md)

# Module 8 Classroom Summary
- **Temporal Causality:** Static aggregation invented 0 impossible paths ($B=0.23$).
- **Correlation Trap:** At $\tau=0.12$, IID noise yielded 1 fake edges vs 0 in GraphicalLassoCV.
- **Higher-Order Audit:** 526 missing sub-faces $\implies$ model as Hypergraph.

### Figure 1: `fig01_temporal_causality_and_burstiness.png`

![Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit - Figure 1](module_08/fig01_temporal_causality_and_burstiness.png)

### Figure 2: `fig02_multilayer_supra_adjacency_and_higherorder.png`

![Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit - Figure 2](module_08/fig02_multilayer_supra_adjacency_and_higherorder.png)

### Figure 3: `fig03_correlation_thresholding_trap_visual.png`

![Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit - Figure 3](module_08/fig03_correlation_thresholding_trap_visual.png)

### Figure 4: `fig04_correlation_sweep_and_link_prediction.png`

![Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit - Figure 4](module_08/fig04_correlation_sweep_and_link_prediction.png)

### Figure 5: `fig05_workshop_10_point_audit_scorecard.png`

![Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit - Figure 5](module_08/fig05_workshop_10_point_audit_scorecard.png)
