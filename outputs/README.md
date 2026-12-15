# Classroom Visual Gallery & Lecture Walkthrough (`outputs/`)

All **24 publication-grade 300-DPI figures**, `summary_metrics.csv`, and `summary_report.md` files below are generated directly by executing the 8 research notebooks (`python run_all_notebooks.py`).

Each module follows the workshop three-part pedagogy: **Part I (Baseline)**, **Part II (Sensitivity / Hypothesis Sweep)**, and **Part III (Failure Mode Audit)**.

---

## Module 01: From Reality to Graph — Representation, Spectrum & Centrality

- **Artifacts:** [`module_01/summary_metrics.csv`](module_01/summary_metrics.csv) | [`module_01/summary_report.md`](module_01/summary_report.md)

# Module 1 Classroom Summary
- **Power Grid ($N=486, E=660$):** $\lambda_2 = 0.00085$, 64 articulation points.
- **Walks vs. Paths:** $(A^3)_{0,1} = 2$ on $P_4$ due to backtracking walks $0\to1\to0\to1$.
- **Bridge Paradox:** Node 16 ($k=2$) achieves Betweenness $= 0.5333$ vs. local $K_8$ hub ($k=7$).
- **Caveat:** Topological analysis of the power grid graph alone does NOT determine real AC/DC electrical power-flow stability or voltage collapse.

### Part 1: `fig01_powergrid_centrality_spectrum.png`

![Module 01: From Reality to Graph — Representation, Spectrum & Centrality - Part 1](module_01/fig01_powergrid_centrality_spectrum.png)

### Part 2: `fig02_sampling_bias_sweep.png`

![Module 01: From Reality to Graph — Representation, Spectrum & Centrality - Part 2](module_01/fig02_sampling_bias_sweep.png)

### Part 3: `fig03_failure_modes_walks_closeness_bridge.png`

![Module 01: From Reality to Graph — Representation, Spectrum & Centrality - Part 3](module_01/fig03_failure_modes_walks_closeness_bridge.png)

---

## Module 02: Null Models, Statistical Inference & The Community Detection Trap

- **Artifacts:** [`module_02/summary_metrics.csv`](module_02/summary_metrics.csv) | [`module_02/summary_report.md`](module_02/summary_report.md)

# Module 2 Classroom Summary
- **Yeast PPI Triangles:** Observed $= 381$ vs. Maslov-Sneppen null $= 154.0 \pm 10.5$ ($Z = 21.57$).
- **Pure ER Noise Trap:** Louvain invents $K=10$ communities ($Q=0.36$), whereas DC-SBM MDL correctly selects $K=1$.
- **Resolution Limit:** On 24 cliques of size 5, Louvain merges cliques down to $K=14$.

### Part 1: `fig01_yeast_ppi_null_and_communities.png`

![Module 02: Null Models, Statistical Inference & The Community Detection Trap - Part 1](module_02/fig01_yeast_ppi_null_and_communities.png)

### Part 2: `fig02_resolution_and_degeneracy_sweep.png`

![Module 02: Null Models, Statistical Inference & The Community Detection Trap - Part 2](module_02/fig02_resolution_and_degeneracy_sweep.png)

### Part 3: `fig03_modularity_traps_vs_dcsbm.png`

![Module 02: Null Models, Statistical Inference & The Community Detection Trap - Part 3](module_02/fig03_modularity_traps_vs_dcsbm.png)

---

## Module 03: Atlas of Network Models & The Scale-Free Courtroom

- **Artifacts:** [`module_03/summary_metrics.csv`](module_03/summary_metrics.csv) | [`module_03/summary_report.md`](module_03/summary_report.md)

# Module 3 Classroom Summary
- **CSN Power-Law Fit (arXiv):** $\hat{\alpha}=1.851$, $k_{\min}=3$, $p_{\mathrm{KS}}=0.967$.
- **Vuong vs. Log-Normal:** $R=28.54$ ($p=0.000$) | **vs. Weibull:** $R=41.60$ ($p=0.000$).
- **OLS Bias:** Naive log-log histogram OLS yields $\alpha_{\mathrm{OLS}}=1.40$ (bin-dependent).

### Part 1: `fig01_equal_ne_model_atlas.png`

![Module 03: Atlas of Network Models & The Scale-Free Courtroom - Part 1](module_03/fig01_equal_ne_model_atlas.png)

### Part 2: `fig02_arxiv_csn_courtroom_ccdf.png`

![Module 03: Atlas of Network Models & The Scale-Free Courtroom - Part 2](module_03/fig02_arxiv_csn_courtroom_ccdf.png)

### Part 3: `fig03_ols_bias_and_nonidentifiability.png`

![Module 03: Atlas of Network Models & The Scale-Free Courtroom - Part 3](module_03/fig03_ols_bias_and_nonidentifiability.png)

---

## Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature

- **Artifacts:** [`module_04/summary_metrics.csv`](module_04/summary_metrics.csv) | [`module_04/summary_report.md`](module_04/summary_report.md)

# Module 4 Classroom Summary
- **Poincare Disk ($N=140, T=0.2$):** Clustering $= 0.686$, Greedy Routing Success $= 100.0%$ (Mean Stretch $= 1.02$).
- **Curvature Audit (Yeast PPI 90-node subgraph):** $\mathrm{corr}(\kappa_{\mathrm{OR}}, F_{\mathrm{aug}}) = 0.39$; 6 edges disconnect the subgraph upon single-edge removal.

### Part 1: `fig01_poincare_disk_embedding.png`

![Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature - Part 1](module_04/fig01_poincare_disk_embedding.png)

### Part 2: `fig02_temperature_clustering_routing.png`

![Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature - Part 2](module_04/fig02_temperature_clustering_routing.png)

### Part 3: `fig03_ollivier_vs_forman_bottleneck_audit.png`

![Module 04: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature - Part 3](module_04/fig03_ollivier_vs_forman_bottleneck_audit.png)

---

## Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades

- **Artifacts:** [`module_05/summary_metrics.csv`](module_05/summary_metrics.csv) | [`module_05/summary_report.md`](module_05/summary_report.md)

# Module 5 Classroom Summary
- **BA vs. ER Tree Limit:** BA $\langle k^2\rangle/\langle k\rangle = 12.45$ ($p_c\approx0.09$) vs. ER $6.90$ ($p_c\approx0.17$).
- **Power Grid at 15% Removal:** Betweenness attack drops $S$ to $0.169$ vs. Random $0.516$.
- **Caveat:** Topological analysis of the power grid graph alone does NOT determine real AC/DC electrical power-flow stability or voltage collapse.

### Part 1: `fig01_percolation_mc_vs_generating_fn.png`

![Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades - Part 1](module_05/fig01_percolation_mc_vs_generating_fn.png)

### Part 2: `fig02_interdependent_coupling_order.png`

![Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades - Part 2](module_05/fig02_interdependent_coupling_order.png)

### Part 3: `fig03_powergrid_attack_heuristics.png`

![Module 05: Statistical Physics of Networks — Percolation & Interdependent Cascades - Part 3](module_05/fig03_powergrid_attack_heuristics.png)

---

## Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion

- **Artifacts:** [`module_06/summary_metrics.csv`](module_06/summary_metrics.csv) | [`module_06/summary_report.md`](module_06/summary_report.md)

# Module 6 Classroom Summary
- **Thresholds (BA, N=160):** $\lambda_c^{\mathrm{HMF-SIS}}=0.085$, $\lambda_c^{\mathrm{QMF}}=0.094$, $T_c^{\mathrm{SIR}}=0.093$, $T_c^{\mathrm{NB}}=0.116$.
- **Hub Localization:** Star+Ring IPR $= 0.197$ vs. Regular IPR $= 0.016$.
- **SocioPatterns Sensor:** Friend degree $20.4$ vs. Random $20.1$ (lead time $= -0.03$ steps).

### Part 1: `fig01_epidemic_thresholds_sis_sir.png`

![Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion - Part 1](module_06/fig01_epidemic_thresholds_sis_sir.png)

### Part 2: `fig02_centola_complex_vs_simple_contagion.png`

![Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion - Part 2](module_06/fig02_centola_complex_vs_simple_contagion.png)

### Part 3: `fig03_hub_localization_and_friendship_sensor.png`

![Module 06: Mean-Field Theory, Spreading Dynamics & Complex Contagion - Part 3](module_06/fig03_hub_localization_and_friendship_sensor.png)

---

## Module 07: Collective Synchronization & The Control Paradox

- **Artifacts:** [`module_07/summary_metrics.csv`](module_07/summary_metrics.csv) | [`module_07/summary_report.md`](module_07/summary_report.md)

# Module 7 Classroom Summary
- **Power Grid Subnetwork MSF Eigenratio:** $\lambda_N/\lambda_2 = 170.10$ ($\lambda_2=0.042$).
- **3-Layer Control Paradox (Directed SF, N=40):** Liu $N_D = 29$ (mean driver degree $= 1.48$ vs. network $2.75$) vs. Cowan $N_D = 7$.
- **Gramian Energy ($M=1$ vs $M=25$):** $E_{\min} = 1.99e+18$ drops to $1.49e+00$.

### Part 1: `fig01_kuramoto_standard_vs_explosive.png`

![Module 07: Collective Synchronization & The Control Paradox - Part 1](module_07/fig01_kuramoto_standard_vs_explosive.png)

### Part 2: `fig02_gramian_control_energy_scaling.png`

![Module 07: Collective Synchronization & The Control Paradox - Part 2](module_07/fig02_gramian_control_energy_scaling.png)

### Part 3: `fig03_three_layer_control_paradox.png`

![Module 07: Collective Synchronization & The Control Paradox - Part 3](module_07/fig03_three_layer_control_paradox.png)

---

## Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit

- **Artifacts:** [`module_08/summary_metrics.csv`](module_08/summary_metrics.csv) | [`module_08/summary_report.md`](module_08/summary_report.md)

# Module 8 Classroom Summary
- **Temporal Causality:** Static aggregation invented 0 impossible paths ($B=0.23$).
- **Correlation Trap:** At $\tau=0.12$, IID noise yielded 20 fake edges ($C=0.10$) vs. 5 edges in GraphicalLassoCV.
- **Higher-Order Audit:** 526 missing sub-faces $\implies$ model as Hypergraph, not Simplicial Complex.

### Part 1: `fig01_temporal_causality_and_burstiness.png`

![Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit - Part 1](module_08/fig01_temporal_causality_and_burstiness.png)

### Part 2: `fig02_correlation_trap_vs_ggm.png`

![Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit - Part 2](module_08/fig02_correlation_trap_vs_ggm.png)

### Part 3: `fig03_higherorder_and_link_prediction_audit.png`

![Module 08: Beyond Static Graphs, Network Reconstruction & Scientific Audit - Part 3](module_08/fig03_higherorder_and_link_prediction_audit.png)
