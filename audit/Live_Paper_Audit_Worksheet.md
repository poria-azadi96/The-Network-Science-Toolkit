# Live Paper Audit Worksheet (Module 8 Lab)

**Paper Title / DOI:** `____________________________________________________`  
**Reviewer / Team:** `____________________` | **Date:** `____________________`

---

## Section A: Data & Representation Forensic Check
- **Claimed Network Type:** Directed / Undirected / Weighted / Signed / Temporal / Higher-Order
- **Aggregation Window:** Static / Sliding / Event-Stream — *Risk of impossible time-violating paths?* `[ ] Yes  [ ] No`
- **Bipartite / Group Projection Used?** `[ ] Yes  [ ] No` — *If Yes, were clique-inflation artifacts controlled?*

## Section B: Statistical & Inference Check
- **Null Model Applied?** `[ ] None (RED FLAG)  [ ] ER  [ ] Configuration  [ ] Maslov-Sneppen  [ ] Temporal`
- **Community Detection Method:** `[ ] Modularity Q (Louvain/Leiden)  [ ] DC-SBM + MDL  [ ] Other`
  - *Did authors test on randomized null graphs or check resolution limit?* `[ ] Yes  [ ] No`
- **Degree Tail / Scale-Free Claim:** `[ ] Log-log OLS (RED FLAG)  [ ] CCDF + MLE + KS + Vuong`
  - *Alternative models tested (Log-normal / Weibull)?* `[ ] Yes  [ ] No`

## Section C: Dynamics, Geometry & Reconstruction Check
- **Epidemic / Spreading Claim:**
  - *Separated $\lambda = \beta/\mu$ vs. $T$?* `[ ] Yes  [ ] No` | *Benchmarked against Monte Carlo?* `[ ] Yes  [ ] No`
- **Resilience / Curvature / Control Claim:**
  - *Cross-checked negative Ricci curvature vs. perturbation?* `[ ] Yes  [ ] No`
  - *Applied physical domain caveat (e.g., topology $\neq$ AC power flow)?* `[ ] Yes  [ ] No`
  - *Evaluated Gramian control energy $W_c$ & self-dynamics beyond maximum matching?* `[ ] Yes  [ ] No`
- **Correlation / Reconstruction Claim:**
  - *Used naive Pearson thresholding (RED FLAG) or Partial Correlation / GGM?* `____________________`

## Section D: Verdict & Reproducibility Score (0–10)
- **Fatal Methodological Flaws Identified:**
  1. `_________________________________________________________________`
  2. `_________________________________________________________________`
- **Minimal Re-Analysis Required to Validate Claims:**
  1. `_________________________________________________________________`
  2. `_________________________________________________________________`
