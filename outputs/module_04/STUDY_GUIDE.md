# Module 4 Study Guide: Hyperbolic Geometry & Discrete Ricci Curvature

### 1. Poincaré Disk & Map-Free Greedy Routing
![Poincare Greedy Routing](fig01_poincare_disk_and_geodesic_routing.png)
- **Key Visual Insight:** Follow the crimson path! Without knowing the global topology, greedy forwarding naturally jumps inward toward high-degree radial hubs, crosses angle, and descends to the target rim with 100.0% success.

### 2. Resolving the Clustering + Heavy-Tail Puzzle
![Dual Puzzle](fig02_euclidean_vs_hyperbolic_dual_puzzle.png)
- **Key Visual Insight:** BA has hubs without clustering; Euclidean RGG has clustering without hubs; **only $\mathbb{H}^2$ achieves both**. Raising temperature $T$ melts both clustering and navigability.

### 3. Curvature Motif Gallery
![Curvature Motifs](fig03_curvature_motif_gallery.png)
- **Key Visual Insight:** Show the three archetypes: positive clique ($K_6$), flat grid, and negative bottleneck bridge.

### 4. Ollivier-Ricci vs. Forman-Ricci Disagreement
![Ollivier vs Forman](fig04_ollivier_vs_forman_disagreement.png)
- **Key Visual Insight:** Correlation is $r=0.39$—they measure optimal transport overlap vs. combinatorial degree/triangles, so they do not always agree!

### 5. Cross-Validating Structural Bottlenecks
![Bottleneck Cross-Check](fig05_bottleneck_cross_validation_audit.png)
- **Self-Check Question:** *"If an edge has $\kappa_{\mathrm{OR}} < 0$ or $F_{\mathrm{aug}} < 0$, is the network guaranteed to break if we delete it?"* (Point to blue dots with $\kappa < 0$ and $\Delta S = 0$—always cross-check!)
