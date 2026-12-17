# Module 1 Study Guide: Representation, Spectrum & Centrality Paradoxes

## Lecture Roadmap (Open Figures in Order)

### 1. Representation Choices & The Bipartite Projection Trap
![Representation Taxonomy](fig01_network_taxonomy_and_representations.png)
- **Key Visual Insight:** Before computing any metric, modeling choices (direction, edge weights as strength vs. distance, +/- signs, and one-mode projections) define what the matrix $A$ even means. Point to Panel 4: one 4-author paper projects into a $K_4$ clique with clustering $C=1$.
- **Self-Check Question:** *"If we double edge weights $w_{ij}$, does shortest path length go up or down?"* (Answer: Down if $w_{ij}$ is conductance/capacity, up if $w_{ij}$ is physical distance!)

### 2. Spectral Geometry: Fiedler Vector & Bottleneck Cut
![Fiedler Partitioning](fig02_fiedler_spectral_partitioning.png)
- **Key Visual Insight:** $\lambda_2 = 0.329$ measures algebraic connectivity; sorting the second Laplacian eigenvector $v_2$ splits the two communities cleanly at $v_2 = 0$ across the 3 crimson cut edges.
- **Self-Check Question:** *"What happens to $\lambda_2$ and the multiplicity of $\lambda=0$ if we delete those 3 crimson edges?"*

### 3. Real-World Power Grid: Bridges, Spectrum & K-Cores
![Power Grid Centrality](fig03_powergrid_centrality_and_kcore.png)
- **Key Visual Insight:** On the US Western Power Grid ($N=486, E=660$), low-degree articulation substations ($k=2, 3$) achieve peak Betweenness. Small $\lambda_2=0.0008$ reflects sparse regional coupling.
- **Scientific Guardrail:** Topological analysis of the power grid graph alone does NOT determine real AC/DC electrical power-flow stability or voltage collapse.

### 4. Sampling Bias: Why Observed Graphs Lie
![Sampling Bias](fig04_sampling_bias_and_missing_links.png)
- **Key Visual Insight:** Snowball/BFS crawling over-samples hubs (inflating $\langle k \rangle$ and $k_{\max}$ early), while random node sampling misses hubs and underestimates degree heterogeneity.

### 5. Four-Panel Methodological Failure Audit
![Failure Audit](fig05_audit_walks_closeness_bridge_paradox.png)
- **Key Visual Insight:** (A) $(A^3)_{0,1}=2$ counts walks, not simple paths; (B) Closeness distorts disconnected graphs, whereas Harmonic Centrality works cleanly; (C) Eigenvector centrality concentrates 20.0% of mass onto one hub vs. 36.2% in PageRank; (D) A $k=2$ bridge node reaches BC=0.53.
