# Module 8 Summary Report & Audit Verdict

- **SocioPatterns Temporal Causality (Subsample 1638 events):** Burstiness $B = 0.231$; static aggregation invented **0** impossible non-causal paths!
- **arXiv Higher-Order Downward Closure:** 526 missing sub-faces $\implies$ dataset is a **Hypergraph**, NOT a Simplicial Complex.
- **Correlation Thresholding Trap:** On pure IID Gaussian noise, naive $\tau=0.09$ invents **13** fake edges ($C=0.00$), whereas `GraphicalLassoCV` (GGM) recovers **0** edges.
- **Link Prediction (Stratified Holdout):** Adamic–Adar AUROC $= 0.779$, AUPRC $= 0.753$.
- **Plain-English Verdict:** Preserve time-respecting causality, distinguish hypergraphs from simplicial complexes via downward closure, and never threshold raw Pearson correlations.

### Module 8 Full Executable Audit Card

| Check | Status | Metric | Interpretation |
| :--- | :---: | :--- | :--- |
| 1-2. Representation & Connectivity | **PASS** | `N=120, E=360, components=1` | Single connected component; still pair Degree with Betweenness/articulation points to catch low-k bridges. |
| 3. Sampling Stability | **PASS** | `<k>=6.00, node_sub=4.07, snowball=5.05` | Snowball crawling biases degree upward relative to true <k>; verify metric stability under missingness. |
| 5. Null-Model Significance | **PASS** | `obs_tri=217, null=24.5, Z=55.30` | Triadic closure exceeds degree-preserving null (|Z|>=2). |
| 6. Community Robustness | **PASS** | `Louvain K=9 (Q=0.64), DC-SBM MDL K*=3` | DC-SBM MDL supports non-trivial mesoscale block structure beyond pure random null. |
| 8. Heavy-Tail CSN + Vuong | **WARN** | `n=120` | Insufficient tail support for CSN/Vuong test. |
| 9. Bottleneck 4-Signal | **PASS** | `neg_OR=46/70, neg_Forman=55/70, graph_bridges=0` | Cross-checked negative curvature against graph cut-bridges; never equate Forman < 0 on hub leaves with structural collapse. |
