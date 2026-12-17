# Module 8 Study Guide: Temporal, Higher-Order & Forensic Audit

### 1. Temporal Causality & The Static Aggregation Illusion
![Temporal Causality](fig01_temporal_causality_and_burstiness.png)
- **Key Visual Insight:** Trace the 3-node timeline: `(B, C)` at $t=1$ followed by `(A, B)` at $t=4$ makes $A \to C$ impossible, yet static aggregation invents 0 false reachable nodes on SocioPatterns!

### 2. Multilayer Supra-Adjacency & Hypergraph Downward Closure
![Supra-Adjacency & Higher Order](fig02_multilayer_supra_adjacency_and_higherorder.png)
- **Self-Check Question:** *"If three authors publish one 3-author paper without publishing all three 2-author pairs, is that dataset a simplicial complex or a hypergraph?"* (Hypergraph—526 missing sub-faces!)

### 3. Visual Exposé: Pure-Noise Correlation Thresholding Trap
![Correlation Trap](fig03_correlation_thresholding_trap_visual.png)
- **Key Visual Insight:** 240 samples of pure independent Gaussian noise produce 13 fake edges and fake triangles ($C=0.00$) under $\tau=0.14$, while GraphicalLassoCV recovers 0 edges.

### 4. Threshold Sweep & Imbalance-Aware Link Prediction
![Sweep & Link Prediction](fig04_correlation_sweep_and_link_prediction.png)
- **Key Visual Insight:** Always report both AUROC and AUPRC on sparse networks.

### 5. Live 10-Point Forensic Audit Scorecard
![Audit Scorecard](fig05_workshop_10_point_audit_scorecard.png)
- **Key Visual Insight:** Close the 12-hour workshop by connecting all 3 live forensic fixes back to `audit/10_Point_Network_Audit_Checklist.md`.
