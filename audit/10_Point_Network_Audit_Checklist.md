# The 10-Point Network Science Research Audit Checklist

Use this protocol before publishing, trusting, or interpreting any complex network study.

1. **Representation & System Boundary Audit**
   - Are nodes, interactions, edge directionality, weight semantics (strength vs. distance), sign, system boundary, and aggregation timescale explicitly justified?
2. **Connectivity & Operator Audit**
   - Do powers of $A^k$ correctly denote *walks* (not simple paths)? On disconnected graphs, is standard Closeness paired with or replaced by **Harmonic Centrality**, and are zero eigenvalues of $L = D - A$ checked?
3. **Sampling & Measurement Bias Audit**
   - Are node, edge, or snowball sampling biases and missing-link sensitivity tested via perturbation experiments?
4. **External Validation vs. Ground Truth Audit**
   - Are external annotations (e.g., Yeast GO terms/complexes) treated strictly as validation evidence rather than absolute ground truth?
5. **Null-Model Baseline Audit**
   - Is every reported metric ($Q$, clustering, motifs, path length) benchmarked against explicit null models (Erdős–Rényi, Configuration, Maslov–Sneppen rewiring, or spatial/temporal nulls)?
6. **Community Detection & Model Selection Audit**
   - Were Louvain/Leiden checked for seed degeneracy and the **Resolution Limit** (Fortunato & Barthélemy), and compared against **DC-SBM + Minimum Description Length (MDL)** to rule out spurious communities in random graphs?
7. **Mean-Field, Tree & Regime-Limit Audit**
   - Are locally tree-like, uncorrelated, infinite-$N$ assumptions stated when using Molloy–Reed ($\langle k^2 \rangle / \langle k \rangle > 2$), generating functions, or HMF? Are epidemic rate ratio $\lambda = \beta/\mu$ and transmissibility $T$ strictly separated, and is QMF checked for hub eigenvector localization against Monte Carlo?
8. **Competing Distributional & Generative Model Audit**
   - Were heavy-tailed degree claims tested with **CCDF + MLE ($\alpha, k_{\min}$) + KS bootstrap + Vuong likelihood-ratio test** against Log-Normal/Weibull instead of biased log-log OLS, without conflating degree shape with generative mechanism?
9. **Resilience, Geometry, Synchronization & Control Caveat Audit**
   - Is negative Ricci curvature cross-checked with betweenness/cut-edges/perturbations rather than conflated with automatic fragility? Are physical domain caveats respected (Power Grid topology $\neq$ power flow), coupling-order dependence ($q$) noted, MSF boundedness ($\lambda_N/\lambda_2$) respected, nodal self-dynamics (Cowan) checked, and Gramian control energy $W_c$ evaluated beyond Liu structural matching?
10. **Temporal, Higher-Order & Causal Restraint Audit**
    - Are time-respecting paths preserved against static aggregation artifacts? Are hypergraphs vs. simplicial complexes separated via **downward closure**? Are correlation networks audited via partial correlation / GGM (with Gaussianity & $n \gg p$ caveats) without confusing association with causation?
