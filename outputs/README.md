# Visual Study Gallery & Module Outputs (`outputs/`)

Browse all **48 high-resolution figures** (`fig00` Toy Lab + `fig01`–`fig05` main figures per module), **Toy Lab & Sandbox numerical results (`toy_lab_results.md`)**, **executable audit CSVs (`audit_card.csv`)**, summary CSVs, and **`STUDY_GUIDE.md`** files generated directly from the 8 research notebooks (`python run_all_notebooks.py`).

## Quick Index

| Module | Study Guide | Toy Lab & Sandbox | Summary & Audit | Audit CSV | Metrics CSV |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Module 01: From Reality to Graph — Representation, Spectrum & Centrality** | [`STUDY_GUIDE.md`](module_01/STUDY_GUIDE.md) | [`toy_lab_results.md`](module_01/toy_lab_results.md) | [`summary_report.md`](module_01/summary_report.md) | [`audit_card.csv`](module_01/audit_card.csv) | [`summary_metrics.csv`](module_01/summary_metrics.csv) |
| **Module 02: Null Models, Statistical Inference & The Community Detection Trap** | [`STUDY_GUIDE.md`](module_02/STUDY_GUIDE.md) | [`toy_lab_results.md`](module_02/toy_lab_results.md) | [`summary_report.md`](module_02/summary_report.md) | [`audit_card.csv`](module_02/audit_card.csv) | [`summary_metrics.csv`](module_02/summary_metrics.csv) |
| **Module 03: Atlas of Network Models & The Scale-Free Courtroom** | [`STUDY_GUIDE.md`](module_03/STUDY_GUIDE.md) | [`toy_lab_results.md`](module_03/toy_lab_results.md) | [`summary_report.md`](module_03/summary_report.md) | [`audit_card.csv`](module_03/audit_card.csv) | [`summary_metrics.csv`](module_03/summary_metrics.csv) |
| **Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature** | [`STUDY_GUIDE.md`](module_04/STUDY_GUIDE.md) | [`toy_lab_results.md`](module_04/toy_lab_results.md) | [`summary_report.md`](module_04/summary_report.md) | [`audit_card.csv`](module_04/audit_card.csv) | [`summary_metrics.csv`](module_04/summary_metrics.csv) |
| **Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades** | [`STUDY_GUIDE.md`](module_05/STUDY_GUIDE.md) | [`toy_lab_results.md`](module_05/toy_lab_results.md) | [`summary_report.md`](module_05/summary_report.md) | [`audit_card.csv`](module_05/audit_card.csv) | [`summary_metrics.csv`](module_05/summary_metrics.csv) |
| **Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion** | [`STUDY_GUIDE.md`](module_06/STUDY_GUIDE.md) | [`toy_lab_results.md`](module_06/toy_lab_results.md) | [`summary_report.md`](module_06/summary_report.md) | [`audit_card.csv`](module_06/audit_card.csv) | [`summary_metrics.csv`](module_06/summary_metrics.csv) |
| **Module 07: Collective Synchronization & The Control Paradox** | [`STUDY_GUIDE.md`](module_07/STUDY_GUIDE.md) | [`toy_lab_results.md`](module_07/toy_lab_results.md) | [`summary_report.md`](module_07/summary_report.md) | [`audit_card.csv`](module_07/audit_card.csv) | [`summary_metrics.csv`](module_07/summary_metrics.csv) |
| **Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit** | [`STUDY_GUIDE.md`](module_08/STUDY_GUIDE.md) | [`toy_lab_results.md`](module_08/toy_lab_results.md) | [`summary_report.md`](module_08/summary_report.md) | [`audit_card.csv`](module_08/audit_card.csv) | [`summary_metrics.csv`](module_08/summary_metrics.csv) |

---

## Module 01: From Reality to Graph — Representation, Spectrum & Centrality

- **Full Student Guide:** [`module_01/STUDY_GUIDE.md`](module_01/STUDY_GUIDE.md)
- **Toy Lab & Sandbox Results:** [`module_01/toy_lab_results.md`](module_01/toy_lab_results.md)
- **Summary & Executable Audit Card:** [`module_01/summary_report.md`](module_01/summary_report.md) ([`audit_card.csv`](module_01/audit_card.csv))

- **Dataset Mode:** Compact Classroom Subsample (`power_grid`: $N=486, E=660$; full Watts–Strogatz benchmark is $N=4,941, E=6,594$).
- **Spectral Connectivity:** Algebraic connectivity $\lambda_2 = 0.00085$ (very small, reflecting sparse regional coupling across 64 articulation substations).
- **Walks vs. Paths Proof:** On $P_4$, $(A^3)_{0,1} = 2$ (backtracking walks $0\to1\to0\to1$ + $0\to1\to2\to1$ are counted).
- **Bridge Paradox:** Degree-2 bridge node 16 reaches Betweenness $= 0.5333$, outranking degree-7 clique hubs (BC $= 0.0000$).
- **Plain-English Verdict:** Raw degree counts and naive Closeness miss structural bottlenecks; pair Harmonic Centrality, Betweenness, and Laplacian $\lambda_2$—and never infer electrical AC/DC grid stability from topology alone.

### Toy Lab Walkthrough (`fig00`)

![Module 01 fig00_toy_lab_walkthrough.png](module_01/fig00_toy_lab_walkthrough.png)

### `fig01_network_taxonomy_and_representations.png`

![Module 01 fig01_network_taxonomy_and_representations.png](module_01/fig01_network_taxonomy_and_representations.png)

### `fig02_fiedler_spectral_partitioning.png`

![Module 01 fig02_fiedler_spectral_partitioning.png](module_01/fig02_fiedler_spectral_partitioning.png)

### `fig03_powergrid_centrality_and_kcore.png`

![Module 01 fig03_powergrid_centrality_and_kcore.png](module_01/fig03_powergrid_centrality_and_kcore.png)

### `fig04_sampling_bias_and_missing_links.png`

![Module 01 fig04_sampling_bias_and_missing_links.png](module_01/fig04_sampling_bias_and_missing_links.png)

### `fig05_audit_walks_closeness_bridge_paradox.png`

![Module 01 fig05_audit_walks_closeness_bridge_paradox.png](module_01/fig05_audit_walks_closeness_bridge_paradox.png)


---

## Module 02: Null Models, Statistical Inference & The Community Detection Trap

- **Full Student Guide:** [`module_02/STUDY_GUIDE.md`](module_02/STUDY_GUIDE.md)
- **Toy Lab & Sandbox Results:** [`module_02/toy_lab_results.md`](module_02/toy_lab_results.md)
- **Summary & Executable Audit Card:** [`module_02/summary_report.md`](module_02/summary_report.md) ([`audit_card.csv`](module_02/audit_card.csv))

- **Dataset Mode:** Compact Classroom Subsample (`yeast_ppi`: $N=250, E=1128$).
- **Motif Null Benchmark:** Observed triangles $= 381$ vs. Maslov–Sneppen null $= 154.0 \pm 10.5$ ($Z = 21.57$).
- **ER Noise Illusion vs. MDL:** On pure Erdős–Rényi noise, Louvain invents $K=10$ clusters ($Q=0.36$), whereas DC-SBM MDL selects $K^*=1$.
- **Resolution Limit:** On a Ring of 32 $K_4$ cliques, Louvain ($\gamma=1$) merges neighboring cliques down to $K=14$.
- **Plain-English Verdict:** High $Q$ never proves communities exist. Benchmark motifs against degree-preserving nulls and prefer DC-SBM + MDL over raw Modularity maximization.

### Toy Lab Walkthrough (`fig00`)

![Module 02 fig00_toy_lab_walkthrough.png](module_02/fig00_toy_lab_walkthrough.png)

### `fig01_null_models_visual_comparison.png`

![Module 02 fig01_null_models_visual_comparison.png](module_02/fig01_null_models_visual_comparison.png)

### `fig02_yeast_ppi_motif_zscore_and_partitions.png`

![Module 02 fig02_yeast_ppi_motif_zscore_and_partitions.png](module_02/fig02_yeast_ppi_motif_zscore_and_partitions.png)

### `fig03_resolution_and_degeneracy_landscape.png`

![Module 02 fig03_resolution_and_degeneracy_landscape.png](module_02/fig03_resolution_and_degeneracy_landscape.png)

### `fig04_resolution_limit_ring_of_cliques.png`

![Module 02 fig04_resolution_limit_ring_of_cliques.png](module_02/fig04_resolution_limit_ring_of_cliques.png)

### `fig05_nonassortative_blocks_and_mdl_audit.png`

![Module 02 fig05_nonassortative_blocks_and_mdl_audit.png](module_02/fig05_nonassortative_blocks_and_mdl_audit.png)


---

## Module 03: Atlas of Network Models & The Scale-Free Courtroom

- **Full Student Guide:** [`module_03/STUDY_GUIDE.md`](module_03/STUDY_GUIDE.md)
- **Toy Lab & Sandbox Results:** [`module_03/toy_lab_results.md`](module_03/toy_lab_results.md)
- **Summary & Executable Audit Card:** [`module_03/summary_report.md`](module_03/summary_report.md) ([`audit_card.csv`](module_03/audit_card.csv))

- **Dataset Mode:** Compact Classroom Subsample (`arxiv`: $N=600, E=2090$; full arXiv Hep-Th benchmarks span $N\sim 27,000+$ for higher Vuong power).
- **CSN Power-Law Fit:** $\hat{\alpha} = 1.851$, $k_{\min} = 3$, $p_{\mathrm{KS}} = 0.967$.
- **Vuong Model Comparison:** vs. Log-Normal $R=28.54$ ($p=0.000$); vs. Weibull $R=41.60$ ($p=0.000$).
- **OLS Failure:** Linearly binned log-log OLS returns bin-sensitive $\alpha_{\mathrm{OLS}} = 1.40$.
- **Plain-English Verdict:** Never eyeball a log-log plot or run OLS on histogram bins; always pair CCDF + CSN MLE + KS bootstrap + Vuong test, and never claim BA mechanism from degree shape alone.

### Toy Lab Walkthrough (`fig00`)

![Module 03 fig00_toy_lab_walkthrough.png](module_03/fig00_toy_lab_walkthrough.png)

### `fig01_equal_ne_visual_topologies.png`

![Module 03 fig01_equal_ne_visual_topologies.png](module_03/fig01_equal_ne_visual_topologies.png)

### `fig02_small_world_ws_phase_window.png`

![Module 03 fig02_small_world_ws_phase_window.png](module_03/fig02_small_world_ws_phase_window.png)

### `fig03_arxiv_scale_free_courtroom.png`

![Module 03 fig03_arxiv_scale_free_courtroom.png](module_03/fig03_arxiv_scale_free_courtroom.png)

### `fig04_ols_disaster_vs_mle_accuracy.png`

![Module 03 fig04_ols_disaster_vs_mle_accuracy.png](module_03/fig04_ols_disaster_vs_mle_accuracy.png)

### `fig05_mechanism_nonidentifiability_and_ggm_vs_gnm.png`

![Module 03 fig05_mechanism_nonidentifiability_and_ggm_vs_gnm.png](module_03/fig05_mechanism_nonidentifiability_and_ggm_vs_gnm.png)


---

## Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature

- **Full Student Guide:** [`module_04/STUDY_GUIDE.md`](module_04/STUDY_GUIDE.md)
- **Toy Lab & Sandbox Results:** [`module_04/toy_lab_results.md`](module_04/toy_lab_results.md)
- **Summary & Executable Audit Card:** [`module_04/summary_report.md`](module_04/summary_report.md) ([`audit_card.csv`](module_04/audit_card.csv))

- **Hyperbolic $\mathbb{H}^2$ Baseline ($N=140, T=0.2$):** Clustering $C = 0.686$, Greedy Routing Success $= 100.0%$ (mean stretch $= 1.02$).
- **Ollivier vs. Forman Disagreement (Yeast PPI 90-node subgraph):** Correlation $r = 0.39$; 6 edges disconnect the subgraph upon single-edge removal.
- **Plain-English Verdict:** Hyperbolic geometry resolves the clustering + heavy-tail puzzle, while negative Ricci curvature highlights candidate bottlenecks that **must** be cross-checked against Betweenness and perturbation $\Delta S$.

### Toy Lab Walkthrough (`fig00`)

![Module 04 fig00_toy_lab_walkthrough.png](module_04/fig00_toy_lab_walkthrough.png)

### `fig01_poincare_disk_and_geodesic_routing.png`

![Module 04 fig01_poincare_disk_and_geodesic_routing.png](module_04/fig01_poincare_disk_and_geodesic_routing.png)

### `fig02_euclidean_vs_hyperbolic_dual_puzzle.png`

![Module 04 fig02_euclidean_vs_hyperbolic_dual_puzzle.png](module_04/fig02_euclidean_vs_hyperbolic_dual_puzzle.png)

### `fig03_curvature_motif_gallery.png`

![Module 04 fig03_curvature_motif_gallery.png](module_04/fig03_curvature_motif_gallery.png)

### `fig04_ollivier_vs_forman_disagreement.png`

![Module 04 fig04_ollivier_vs_forman_disagreement.png](module_04/fig04_ollivier_vs_forman_disagreement.png)

### `fig05_bottleneck_cross_validation_audit.png`

![Module 04 fig05_bottleneck_cross_validation_audit.png](module_04/fig05_bottleneck_cross_validation_audit.png)


---

## Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades

- **Full Student Guide:** [`module_05/STUDY_GUIDE.md`](module_05/STUDY_GUIDE.md)
- **Toy Lab & Sandbox Results:** [`module_05/toy_lab_results.md`](module_05/toy_lab_results.md)
- **Summary & Executable Audit Card:** [`module_05/summary_report.md`](module_05/summary_report.md) ([`audit_card.csv`](module_05/audit_card.csv))

- **Dataset Mode:** Compact Classroom Subsample (`power_grid`: $N=486, E=660$; full Watts–Strogatz grid is $N=4,941, E=6,594$).
- **Molloy–Reed Tree Limit:** BA $\langle k^2 \rangle / \langle k \rangle = 12.45$ ($p_c \approx 0.09$) vs. ER $6.90$ ($p_c \approx 0.17$).
- **Power Grid Attack Gap (15% Removed):** Betweenness attack drops $S$ to $0.169$ vs. Random failure $0.516$.
- **Plain-English Verdict:** Heavy tails resist random failure yet shatter under hub attacks; interdependent cascades shift from 1st-order collapse back to continuous 2nd-order when coupling $q$ is lowered; topology alone never predicts electrical blackouts.

### Toy Lab Walkthrough (`fig00`)

![Module 05 fig00_toy_lab_walkthrough.png](module_05/fig00_toy_lab_walkthrough.png)

### `fig01_percolation_visual_snapshots.png`

![Module 05 fig01_percolation_visual_snapshots.png](module_05/fig01_percolation_visual_snapshots.png)

### `fig02_generating_functions_and_molloy_reed.png`

![Module 05 fig02_generating_functions_and_molloy_reed.png](module_05/fig02_generating_functions_and_molloy_reed.png)

### `fig03_robust_yet_fragile_ba_vs_er.png`

![Module 05 fig03_robust_yet_fragile_ba_vs_er.png](module_05/fig03_robust_yet_fragile_ba_vs_er.png)

### `fig04_interdependent_cascade_coupling_q.png`

![Module 05 fig04_interdependent_cascade_coupling_q.png](module_05/fig04_interdependent_cascade_coupling_q.png)

### `fig05_powergrid_attacks_and_load_cascade.png`

![Module 05 fig05_powergrid_attacks_and_load_cascade.png](module_05/fig05_powergrid_attacks_and_load_cascade.png)


---

## Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion

- **Full Student Guide:** [`module_06/STUDY_GUIDE.md`](module_06/STUDY_GUIDE.md)
- **Toy Lab & Sandbox Results:** [`module_06/toy_lab_results.md`](module_06/toy_lab_results.md)
- **Summary & Executable Audit Card:** [`module_06/summary_report.md`](module_06/summary_report.md) ([`audit_card.csv`](module_06/audit_card.csv))

- **Epidemic Thresholds (BA, N=160):** HMF SIS $\lambda_c^{\mathrm{SIS}}=0.085$, QMF SIS $\lambda_c^{\mathrm{QMF}}=0.094$, Percolation SIR $T_c^{\mathrm{SIR}}=0.093$, Non-Backtracking SIR $T_c^{\mathrm{NB}}=0.116$.
- **Hub Localization Breakdown:** Star+Ring IPR $= 0.197$ vs. 4-Regular IPR $= 0.016$.
- **SocioPatterns Sensor (Subsample 1638 events):** Friend-nominated cohort mean degree $= 20.4$ vs. random $= 20.1$ (early-warning lead $= -0.03$ steps).
- **Plain-English Verdict:** Never mix rate ratio $\lambda=\beta/\mu$ with transmissibility $T$; always check QMF for hub localization (IPR) and benchmark analytical thresholds against Monte Carlo.

### Toy Lab Walkthrough (`fig00`)

![Module 06 fig00_toy_lab_walkthrough.png](module_06/fig00_toy_lab_walkthrough.png)

### `fig01_random_walk_mixing_and_stationary.png`

![Module 06 fig01_random_walk_mixing_and_stationary.png](module_06/fig01_random_walk_mixing_and_stationary.png)

### `fig02_epidemic_thresholds_sis_vs_sir.png`

![Module 06 fig02_epidemic_thresholds_sis_vs_sir.png](module_06/fig02_epidemic_thresholds_sis_vs_sir.png)

### `fig03_centola_simple_vs_complex_contagion.png`

![Module 06 fig03_centola_simple_vs_complex_contagion.png](module_06/fig03_centola_simple_vs_complex_contagion.png)

### `fig04_opinion_dynamics_bounded_confidence.png`

![Module 06 fig04_opinion_dynamics_bounded_confidence.png](module_06/fig04_opinion_dynamics_bounded_confidence.png)

### `fig05_hub_localization_and_friendship_sensor.png`

![Module 06 fig05_hub_localization_and_friendship_sensor.png](module_06/fig05_hub_localization_and_friendship_sensor.png)


---

## Module 07: Collective Synchronization & The Control Paradox

- **Full Student Guide:** [`module_07/STUDY_GUIDE.md`](module_07/STUDY_GUIDE.md)
- **Toy Lab & Sandbox Results:** [`module_07/toy_lab_results.md`](module_07/toy_lab_results.md)
- **Summary & Executable Audit Card:** [`module_07/summary_report.md`](module_07/summary_report.md) ([`audit_card.csv`](module_07/audit_card.csv))

- **Power Grid Subnetwork MSF Eigenratio:** $\lambda_N / \lambda_2 = 170.10$ (applicable strictly to bounded Type-II MSF regimes).
- **3-Layer Control Paradox (Directed SF, N=40):**
- **Plain-English Verdict:** Structural controllability via Maximum Matching is NOT practical controllability; always inspect nodal self-dynamics and Gramian energy $E_{\min}$.

### Toy Lab Walkthrough (`fig00`)

![Module 07 fig00_toy_lab_walkthrough.png](module_07/fig00_toy_lab_walkthrough.png)

### `fig01_kuramoto_phasor_circle_and_dynamics.png`

![Module 07 fig01_kuramoto_phasor_circle_and_dynamics.png](module_07/fig01_kuramoto_phasor_circle_and_dynamics.png)

### `fig02_standard_vs_explosive_synchronization.png`

![Module 07 fig02_standard_vs_explosive_synchronization.png](module_07/fig02_standard_vs_explosive_synchronization.png)

### `fig03_layer1_vs_layer2_matching_and_selfloops.png`

![Module 07 fig03_layer1_vs_layer2_matching_and_selfloops.png](module_07/fig03_layer1_vs_layer2_matching_and_selfloops.png)

### `fig04_layer3_gramian_energy_and_horizon.png`

![Module 07 fig04_layer3_gramian_energy_and_horizon.png](module_07/fig04_layer3_gramian_energy_and_horizon.png)

### `fig05_sync_vs_control_synthesis_dashboard.png`

![Module 07 fig05_sync_vs_control_synthesis_dashboard.png](module_07/fig05_sync_vs_control_synthesis_dashboard.png)


---

## Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit

- **Full Student Guide:** [`module_08/STUDY_GUIDE.md`](module_08/STUDY_GUIDE.md)
- **Toy Lab & Sandbox Results:** [`module_08/toy_lab_results.md`](module_08/toy_lab_results.md)
- **Summary & Executable Audit Card:** [`module_08/summary_report.md`](module_08/summary_report.md) ([`audit_card.csv`](module_08/audit_card.csv))

- **SocioPatterns Temporal Causality (Subsample 1638 events):** Burstiness $B = 0.231$; static aggregation invented **0** impossible non-causal paths!
- **arXiv Higher-Order Downward Closure:** 526 missing sub-faces $\implies$ dataset is a **Hypergraph**, NOT a Simplicial Complex.
- **Correlation Thresholding Trap:** On pure IID Gaussian noise, naive $\tau=0.09$ invents **13** fake edges ($C=0.00$), whereas `GraphicalLassoCV` (GGM) recovers **0** edges.
- **Link Prediction (Stratified Holdout):** Adamic–Adar AUROC $= 0.779$, AUPRC $= 0.753$.
- **Plain-English Verdict:** Preserve time-respecting causality, distinguish hypergraphs from simplicial complexes via downward closure, and never threshold raw Pearson correlations.

### Toy Lab Walkthrough (`fig00`)

![Module 08 fig00_toy_lab_walkthrough.png](module_08/fig00_toy_lab_walkthrough.png)

### `fig01_temporal_causality_and_burstiness.png`

![Module 08 fig01_temporal_causality_and_burstiness.png](module_08/fig01_temporal_causality_and_burstiness.png)

### `fig02_multilayer_supra_adjacency_and_higherorder.png`

![Module 08 fig02_multilayer_supra_adjacency_and_higherorder.png](module_08/fig02_multilayer_supra_adjacency_and_higherorder.png)

### `fig03_correlation_thresholding_trap_visual.png`

![Module 08 fig03_correlation_thresholding_trap_visual.png](module_08/fig03_correlation_thresholding_trap_visual.png)

### `fig04_correlation_sweep_and_link_prediction.png`

![Module 08 fig04_correlation_sweep_and_link_prediction.png](module_08/fig04_correlation_sweep_and_link_prediction.png)

### `fig05_workshop_10_point_audit_scorecard.png`

![Module 08 fig05_workshop_10_point_audit_scorecard.png](module_08/fig05_workshop_10_point_audit_scorecard.png)
