# Module 8 Study Guide: Beyond Static Graphs, Network Reconstruction & Scientific Audit

## 1. The Core Problem in Plain English
Real systems unfold in time, involve simultaneous group interactions (3+ nodes at once), and often must be *reconstructed* from noisy time series rather than directly observed. Flattening time, squeezing groups into pairs, or thresholding Pearson correlations creates dramatic artifacts that look like real discoveries.
- **Input:** Event stream $(u, v, t)$, group hyperedges, multilayer snapshots, or continuous observations $X \in \mathbb{R}^{n\times p}$.
- **Hidden Unknown:** Causal time-respecting reachability, true group vs. pairwise structure, and direct conditional dependencies $\Theta = \Sigma^{-1}$.
- **Output:** Temporal reachability, burstiness $B$, downward-closure verdict, GGM graph, and stratified AUROC/AUPRC.
- **Method Roles:** `Time-Respecting Paths / Burstiness` `[Local Diagnostic]`, `Supra-Adjacency / Hypergraph Checker` `[Local Diagnostic]`, `GraphicalLassoCV (GGM)` `[Statistical Inference]`, `Pearson Thresholding` `[Heuristic Score]` *(trap!)*.

---

## 2. Formula Decoder (Term-by-Term + Tiny Numeric Example)

1. **Why Static Aggregation Invents Impossible Causality:**
   If `(B, C)` happens at $t=1$ and `(A, B)` happens at $t=4$, $A$ **cannot** reach $C$ forward in time—yet static aggregation draws $A-B-C$ and assumes $A \to C$ exists!
2. **Burstiness Index ($B \in [-1, 1]$):**
   $$B = \frac{\sigma_\tau - \mu_\tau}{\sigma_\tau + \mu_\tau}$$
   $B > 0$ = bursty clusters separated by long silences (like human messaging); $B = 0$ = Poisson; $B = -1$ = periodic clockwork.
3. **Hypergraph vs. Simplicial Complex (Downward Closure):**
   - **Hypergraph:** Edge $\{A, B, C\}$ can exist *without* $\{A, B\}, \{B, C\}, \{A, C\}$.
   - **Simplicial Complex:** Strictly requires **Downward Closure** (every sub-face must exist!).
4. **Why Pearson Correlation Is NOT Transitive vs. GGM Precision Matrix:**
   In chain $X \to Y \to Z$, $\mathrm{Corr}(X, Z) > 0$ indirectly, so naive thresholding draws a fake $(X, Z)$ triangle! In a **GGM**, partial correlation $\rho_{ij|\text{rest}} = -\Theta_{ij}/\sqrt{\Theta_{ii}\Theta_{jj}}$ zeroes out $\Theta_{XZ} = 0$ (assuming multivariate Gaussianity, sparsity, and $n \gg p$).

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_temporal_causality_and_burstiness.png`
![Temporal Causality](fig01_temporal_causality_and_burstiness.png)
- **What to Look For:** Panel 1 diagrams the exact impossible path ($t=1$ then $t=4$); Panel 2 shows heavy-tailed inter-event silences ($B=0.23$); Panel 3 counts 0 false static paths on SocioPatterns.

### Figure 2: `fig02_multilayer_supra_adjacency_and_higherorder.png`
![Supra-Adjacency & Higher Order](fig02_multilayer_supra_adjacency_and_higherorder.png)
- **What to Look For:** Left panel displays the block Supra-Adjacency $\mathcal{A}$ (intra-layer diagonals $A^{[\alpha]}$, inter-layer couplings $\omega I$); right panel shows 526 missing sub-faces in arXiv co-authorship (must use a Hypergraph!).

### Figure 3: `fig03_correlation_thresholding_trap_visual.png`
![Correlation Trap](fig03_correlation_thresholding_trap_visual.png)
- **What to Look For:** Pure IID Gaussian noise (true edges = **0**) spawns 13 fake crimson edges at $\tau=0.09$, while `GraphicalLassoCV` cleanly recovers 0 edges!
- **Misconception Destroyed:** *"Thresholding a correlation matrix at $|r| > \tau$ reveals physical network connections."*

### Figure 4: `fig04_correlation_sweep_and_link_prediction.png`
![Sweep & Link Prediction](fig04_correlation_sweep_and_link_prediction.png)
- **What to Look For:** Left panel shows fake edges exploding as $\tau$ drops; right panel evaluates link prediction with both AUROC and class-imbalance-aware AUPRC on a strict edge holdout.

### Figure 5: `fig05_workshop_10_point_audit_scorecard.png`
![Audit Scorecard](fig05_workshop_10_point_audit_scorecard.png)
- **What to Look For:** Live summary across all three forensic case studies linking directly to `audit/10_Point_Network_Audit_Checklist.md`.

---

## 4. Common Pitfalls & Scientific Guardrails
- Never confuse statistical association (even GGM partial correlation) with causal intervention ($do$-calculus or perturbation).
- Never leak held-out test edges into degree/embedding features when computing link prediction AUROC/AUPRC.

---

## 5. Self-Check Quiz
1. **Suppose contact `(u, v)` occurs at $t=2$ and `(v, w)` at $t=1$. Can information flow from `u` to `w`?**
   <details><summary>Reveal answer</summary>No! Time-respecting paths must be non-decreasing in timestamp ($t_1 \le t_2$), though a static projection falsely connects $u-v-w$.</details>
2. **When should you model group data as a Hypergraph instead of a Simplicial Complex?**
   <details><summary>Reveal answer</summary>Whenever a higher-order group interaction does NOT imply all subset interactions also occurred separately (i.e. downward closure fails).</details>
3. **Name two strict assumptions required by Gaussian Graphical Models (Graphical Lasso).**
   <details><summary>Reveal answer</summary>Multivariate Gaussianity (or monotone copula transform), true underlying precision sparsity, and sufficient sample size ($n \gg p$ or strong $\ell_1$ tuning).</details>
4. **Why is AUPRC critical alongside AUROC for sparse network link prediction?**
   <details><summary>Reveal answer</summary>In sparse networks, true non-edges vastly outnumber true edges ($O(N^2)$ vs. $O(N)$), so AUROC can look optimistically high even when precision on top-ranked predictions is low.</details>
