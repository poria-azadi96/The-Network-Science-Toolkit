# Module 2 Study Guide: Null Models, Statistical Inference & The Community Detection Trap

## 1. The Core Problem in Plain English
You are handed an edge list $G$, **without** the hidden organizational chart or functional group labels. Your goal is to decide two things: (1) Are the clusters and triangles you see genuinely surprising given node degrees? (2) If groups exist, what is the true partition—or should the model honestly report $K^* = 1$ (no structure)?
- **Input:** Unlabeled edge list $G=(V,E)$.
- **Hidden Unknown:** Latent group memberships $b_i$ and block affinity matrix $\omega_{rs}$.
- **Output:** Null $Z$-scores, partition vector `Group_ID`, or honest $K^*=1$ rejection on noise.
- **Method Roles:** `Maslov–Sneppen` `[Generative Model]`, `Modularity Q` `[Heuristic Score]`, `Louvain / Leiden` `[Optimization / Search]`, `SBM / DC-SBM + MDL` `[Statistical Inference]`.

---

## 2. Formula Decoder (Separating Heuristic $Q$ from Generative DC-SBM + MDL)

| Method | Role | Input $\to$ Output | Critical Failure or Strength |
| :--- | :--- | :--- | :--- |
| **Modularity $Q$** | `[Heuristic Score]` | $(G, \text{partition}) \to \text{scalar } Q$ | Assumes assortativity; Resolution Limit merges cliques when $k_c < \sqrt{2E}$ |
| **Louvain / Leiden** | `[Optimization / Search]` | $G \to \text{high-}Q\text{ partition}$ | Always splits even pure ER noise into colorful groups ($Q \approx 0.3$–$0.5$) |
| **DC-SBM** | `[Statistical Inference]` | $G \to (\theta_i, \omega_{rs}, b_i)$ | Decouples node degree $\theta_i$ from block affinity $\omega_{rs}$; captures core–periphery |
| **MDL ($\Sigma$)** | `[Statistical Inference]` | $(G, b) \to \text{nats } \Sigma$ | Penalizes extra blocks automatically; selects $K^* = 1$ on pure random graphs |

1. **Modularity $Q$:**
   $$Q = \frac{1}{2E} \sum_{i,j} \left[ A_{ij} - \gamma \frac{k_i k_j}{2E} \right] \delta(c_i, c_j)$$
   - First term $A_{ij}$: actual edge; second term $k_i k_j / (2E)$: expected edges under Configuration null.
2. **Minimum Description Length (MDL, Peixoto):**
   $$\Sigma(G, b) = \underbrace{-\ln P(G \mid b)}_{\text{Data Entropy (fits better as }K\uparrow\text{)}} + \underbrace{-\ln P(b)}_{\text{Model Penalty (grows as }K\uparrow\text{)}}$$
   *Why $K^*=1$ wins on ER noise:* Splitting an ER graph into $K=2$ barely reduces Data Entropy because edges are uniformly random, so the extra Model Penalty makes $\Sigma(K=2) > \Sigma(K=1)$!

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_null_models_visual_comparison.png`
![Null Models](fig01_null_models_visual_comparison.png)
- **What to Look For:** Compare clustering $C$ and $\max k$ across the three panels: ER destroys hubs; Maslov–Sneppen preserves exact node degrees while breaking local triangles.

### Figure 2: `fig02_yeast_ppi_motif_zscore_and_partitions.png`
![Yeast PPI Audit](fig02_yeast_ppi_motif_zscore_and_partitions.png)
- **What to Look For:** Left panel shows Yeast PPI triangles sitting $Z=21.6$ standard deviations above the rewired null. Middle panel compares NMI against external GO/complex annotations.
- **Misconception Destroyed:** *"Yeast GO/complex labels are 100% absolute ground truth."* (They are noisy external validation evidence, incomplete from assay bias.)

### Figure 3: `fig03_resolution_and_degeneracy_landscape.png`
![Resolution Landscape](fig03_resolution_and_degeneracy_landscape.png)
- **What to Look For:** Panel 1 shows $K$ climbing monotonically with $\gamma$; Panel 3 shows seed-to-seed NMI $< 1.0$, proving high-$Q$ partitions are degenerate across random starts.

### Figure 4: `fig04_resolution_limit_ring_of_cliques.png`
![Resolution Limit](fig04_resolution_limit_ring_of_cliques.png)
- **What to Look For:** Thirty-two crisp $K_4$ cliques arranged on a ring, yet standard Louvain ($\gamma=1$) merges adjacent pairs into $K=14$ crimson clusters!

### Figure 5: `fig05_nonassortative_blocks_and_mdl_audit.png`
![Non-Assortative & MDL](fig05_nonassortative_blocks_and_mdl_audit.png)
- **What to Look For:** Core–Periphery (dense top-left + off-diagonal strip) and Bipartite (empty diagonal blocks!) violate Modularity's assortative assumption. On pure ER noise ($K_{\text{true}}=1$), Louvain hallucinates $K=10$ while DC-SBM MDL selects $K^*=1$.

---

## 4. Common Pitfalls & Scientific Guardrails
- Never report a single Louvain run without checking seed stability and $\gamma$ sensitivity.
- Always compare against a null graph (ER or Configuration) before claiming community discovery.

---

## 5. Self-Check Quiz
1. **If Louvain returns $Q = 0.42$ on your network, does that prove real communities exist?**
   <details><summary>Reveal answer</summary>No! Even a sparse Erdős–Rényi random graph routinely achieves $Q \approx 0.3$–$0.5$ under Louvain optimization because maximizing $Q$ fits random Poisson fluctuations.</details>
2. **Why does Degree-Corrected SBM (DC-SBM) outperform standard SBM on biological networks?**
   <details><summary>Reveal answer</summary>Standard SBM assumes uniform expected degrees within each block, forcing it to split hubs from low-degree leaves; DC-SBM adds node propensity $\theta_i$ so hubs and leaves can belong to the same functional block.</details>
3. **In MDL, what prevents overfitting ($K \to N$)?**
   <details><summary>Reveal answer</summary>The model complexity term $-\ln P(b)$ (cost of specifying the partition and block edge counts $\omega_{rs}$) rises rapidly as $K$ increases, penalizing splits that do not genuinely compress the edge list.</details>
4. **Why can Modularity $Q$ fail on a Core–Periphery network?**
   <details><summary>Reveal answer</summary>Modularity rewards dense edges *within* every group and sparse edges *between* groups, whereas a periphery connects densely to the core and almost not at all to itself.</details>
