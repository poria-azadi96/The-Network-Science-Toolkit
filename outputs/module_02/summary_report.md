# Module 2 Summary Report & Audit Verdict

- **Dataset Mode:** Compact Classroom Subsample (`yeast_ppi`: $N=250, E=1128$).
- **Motif Null Benchmark:** Observed triangles $= 381$ vs. Maslov–Sneppen null $= 154.0 \pm 10.5$ ($Z = 21.57$).
- **ER Noise Illusion vs. MDL:** On pure Erdős–Rényi noise, Louvain invents $K=10$ clusters ($Q=0.36$), whereas DC-SBM MDL selects $K^*=1$.
- **Resolution Limit:** On a Ring of 32 $K_4$ cliques, Louvain ($\gamma=1$) merges neighboring cliques down to $K=14$.
- **Plain-English Verdict:** High $Q$ never proves communities exist. Benchmark motifs against degree-preserving nulls and prefer DC-SBM + MDL over raw Modularity maximization.

### Module 2 Executable Audit Card

| Check | Status | Metric | Interpretation |
| :--- | :---: | :--- | :--- |
| 5. Null-Model Significance | **PASS** | `obs_tri=381, null=154.3, Z=29.67` | Triadic closure exceeds degree-preserving null (|Z|>=2). |
| 6. Community Robustness | **PASS** | `Louvain K=6 (Q=0.59), DC-SBM MDL K*=6` | DC-SBM MDL supports non-trivial mesoscale block structure beyond pure random null. |
