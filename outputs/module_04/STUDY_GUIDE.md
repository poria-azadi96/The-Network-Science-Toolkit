# Module 4 Study Guide: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature

## 1. The Core Problem in Plain English
Even when a network has no physical GPS coordinates (e.g., Internet routers, PPIs, or citations), pure adjacency topology cannot explain **two engineering problems**: (1) how real graphs achieve both tight triangles *and* hubs while staying navigable without a global map; (2) how to score individual edges locally to spot structural bottlenecks without running expensive global shortest paths.
- **Input:** Unweighted graph $G$ (or latent coordinates $(r_i, \theta_i)$ in $\mathbb{H}^2$).
- **Hidden Unknown:** Latent hierarchy/similarity coordinates and local geometric edge bottlenecks.
- **Output:** Greedy routing success rate, Wasserstein-1 **Ollivier-Ricci** $\kappa_{\text{OR}}$, and combinatorial **Forman-Ricci** $F_{\text{aug}}$.
- **Method Roles:** `Hyperbolic RHG` `[Generative Model]`, `Greedy Routing` `[Local Diagnostic]`, `Ollivier-Ricci` `[Local Diagnostic]`, `Forman-Ricci` `[Heuristic Score]` / `[Local Diagnostic]`.

---

## 2. Formula Decoder (Term-by-Term + Tiny Numeric Example)

1. **Why Flat 2D Space Fails Trees — Exponential Hyperbolic Room:**
   In Euclidean space, circle circumference grows linearly ($2\pi R$). In hyperbolic space ($\kappa = -1$), circumference grows **exponentially** ($2\pi \sinh R \sim e^R$), giving plenty of room for tree leaves on the rim while keeping hubs near $r \approx 0$!
   $$\cosh d_{\mathbb{H}} = \cosh r_i \cosh r_j - \sinh r_i \sinh r_j \cos(\Delta\theta_{ij})$$
   - **Radius $r_i$:** Popularity / hierarchy (smaller $r_i \implies$ higher degree).
   - **Angle $\theta_i$:** Similarity (close $\Delta\theta \implies$ clustering).
2. **Ollivier-Ricci Curvature (Optimal Transport):**
   $$\kappa_{\text{OR}}(u, v) = 1 - \frac{W_1(\mu_u, \mu_v)}{d(u, v)}$$
   *Tiny example:* Place uniform mass on neighbors of $u$ and $v$:
   - On a **clique $K_4$**, neighbors overlap heavily $\implies W_1 < 1 \implies \kappa_{\text{OR}} > 0$.
   - On a **barbell bridge**, neighbors sit in separate cliques ($d=3$ apart) $\implies W_1 > 1 \implies \kappa_{\text{OR}} < 0$.
3. **Augmented Forman-Ricci (Combinatorial):**
   $$F_{\text{aug}}(e) = 4 - k_u - k_v + 3\,\#(\text{triangles containing } e)$$
   *Watch the false-alarm trap:* A hub ($k_u=20$) attached to a dead-end leaf ($k_v=1$) has $F = 4 - 20 - 1 = -17$ (huge negative!) even though deleting that leaf changes nothing globally ($\Delta S \approx 0$)!

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_poincare_disk_and_geodesic_routing.png`
![Poincare Greedy Routing](fig01_poincare_disk_and_geodesic_routing.png)
- **What to Look For:** Follow the crimson path in the Poincaré disk: a rim node forwards to a neighbor closer in $d_{\mathbb{H}}$, climbing inward to a central hub, crossing angle, and descending to the target—reaching 100.0% success with zero global routing tables!

### Figure 2: `fig02_euclidean_vs_hyperbolic_dual_puzzle.png`
![Dual Puzzle](fig02_euclidean_vs_hyperbolic_dual_puzzle.png)
- **What to Look For:** Left panel places BA (high CV, low $C$), RGG (low CV, high $C$), and **only $\mathbb{H}^2$** in the top-right corner! Right panel shows rising temperature $T$ destroying both clustering and routing.

### Figure 3: `fig03_curvature_motif_gallery.png`
![Curvature Motifs](fig03_curvature_motif_gallery.png)
- **What to Look For:** Green edges = positive curvature ($K_6$ clique, OR $= +0.80$); blue = flat 2D grid (OR $= 0.00$); crimson = barbell bottleneck bridge (OR $= -0.60$).

### Figure 4: `fig04_ollivier_vs_forman_disagreement.png`
![Ollivier vs Forman](fig04_ollivier_vs_forman_disagreement.png)
- **What to Look For:** Correlation between Ollivier and Forman on Yeast PPI is only $r=0.39$—they measure distinct geometric features (optimal transport vs. degree/triangle arithmetic).

### Figure 5: `fig05_bottleneck_cross_validation_audit.png`
![Bottleneck Cross-Check](fig05_bottleneck_cross_validation_audit.png)
- **What to Look For:** Notice blue dots in the left scatter that have $\kappa_{\text{OR}} < 0$ yet $\Delta S = 0$! Negative curvature flags candidate bottlenecks, which you **must** cross-check against Betweenness and perturbation $\Delta S$.

---

## 4. Common Pitfalls & Scientific Guardrails
- Never claim brains or social networks literally sit in physical hyperbolic space; $\mathbb{H}^2$ is an effective latent geometry.
- Never equate negative Forman or Ollivier curvature with automatic system fragility without running cut/perturbation checks.

---

## 5. Self-Check Quiz
1. **Why can't a 2D Euclidean Random Geometric Graph produce both high clustering and scale-free hubs?**
   <details><summary>Reveal answer</summary>Because uniform density in flat $\mathbb{R}^2$ gives every node roughly the same local ball area $\pi r_c^2$, capping degree variance unless extreme density inhomogeneity is imposed.</details>
2. **In the Popularity–Similarity model, what do $r_i$, $\theta_i$, and $T$ represent?**
   <details><summary>Reveal answer</summary>$r_i$ encodes popularity/hierarchy (smaller $r$ = older/hub), $\theta_i$ encodes similarity (nearby angles form triangles), and $T$ controls geometric noise (higher $T$ lowers clustering).</details>
3. **Give an example where Forman-Ricci is strongly negative yet edge removal barely affects global connectivity.**
   <details><summary>Reveal answer</summary>A pendant/leaf edge attached to a high-degree hub ($k_u=20, k_v=1, \#\Delta=0$): $F = 4 - 20 - 1 = -17$, yet removing the leaf only detaches 1 node.</details>
4. **Why does Ollivier-Ricci scale slower ($O(k^3)$ per edge) than Forman-Ricci ($O(1)$)?**
   <details><summary>Reveal answer</summary>Ollivier-Ricci solves a linear-programming / optimal-transport problem ($W_1$) over each edge's neighborhood measures, whereas Forman-Ricci only counts degrees and triangles.</details>
