# Module 1 Study Guide: From Reality to Graph — Representation, Spectrum & Centrality Paradoxes

## 1. The Core Problem in Plain English
Before running any algorithm, a researcher must turn a messy real-world system (power stations, proteins, or conversations) into a mathematical matrix $A$. Every modeling choice—direction, weight semantics, sign, projection, or sampling window—silently changes every downstream metric.
- **Input:** Raw entities, interaction logs, and an observation window $\Delta t$.
- **Hidden Unknown:** Which nodes/edges are truly structural bottlenecks, and which apparent hubs or cliques are merely measurement or projection artifacts?
- **Output:** Sparse adjacency $A$, Laplacian $L = D - A$, spectrum $\lambda_1 \le \lambda_2 \le \dots \le \lambda_N$, and robust centrality rankings.
- **Method Roles:** `Adjacency A` / `Laplacian L` `[Local Diagnostic]`, `Fiedler Bisection v_2` `[Local Diagnostic]`, `Harmonic & Betweenness Centrality` `[Local Diagnostic]`, `PageRank` `[Local Diagnostic]`, `Sampling Simulator` `[Generative Model]`.

---

## 2. Formula Decoder (Term-by-Term + Tiny Numeric Example)

1. **Powers of Adjacency Count Walks, NOT Simple Paths:**
   $$(A^k)_{ij} = \text{number of length-}k\text{ walks from }i\text{ to }j$$
   *Tiny example:* On path $0-1-2-3$, $(A^3)_{0,1} = 2$ because $0 \to 1 \to 0 \to 1$ and $0 \to 1 \to 2 \to 1$ revisit nodes!
2. **Graph Laplacian & Component Counting:**
   $$L = D - A, \qquad x^T L x = \sum_{(i,j)\in E} (x_i - x_j)^2 \ge 0$$
   - $D$: diagonal degree matrix ($D_{ii} = k_i$).
   - **Rule:** The number of eigenvalues equal to $0$ equals the exact number of connected components. When connected, $\lambda_2 > 0$ (**algebraic connectivity**) bounds how hard the graph is to cut.
3. **Why Harmonic Centrality Replaces Closeness on Disconnected Graphs:**
   $$C_{\text{close}}(u) = \frac{N-1}{\sum_{v\neq u} d(u,v)} \quad \text{vs.} \quad H(u) = \sum_{v\neq u} \frac{1}{d(u,v)}$$
   - If even one pair has $d(u,v) = \infty$, raw Closeness breaks (or silently restricts to the small component), whereas $1/\infty = 0$ keeps Harmonic Centrality smooth and comparable across components.

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_network_taxonomy_and_representations.png`
![Representation Taxonomy](fig01_network_taxonomy_and_representations.png)
- **What to Look For:** Compare Panel 2 (thick edges can mean high conductance *or* short distance—you must know which!) and Panel 4 (a single 4-member group projects into a dense $K_4$ clique with clustering $C=1.0$).
- **Misconception Destroyed:** *"Triangles in a co-authorship or gene-sharing projection mean social triadic closure."* (Often it is just group size projected onto pairs!)

### Figure 2: `fig02_fiedler_spectral_partitioning.png`
![Fiedler Partitioning](fig02_fiedler_spectral_partitioning.png)
- **What to Look For:** Left panel colors nodes by the sign of $v_2(i)$ (Cobalt $v_2 < 0$ vs. Teal $v_2 > 0$); the crimson edges are the sparse cut. Right panel shows the sharp step jump in sorted $v_2(i)$ right across the bottleneck.
- **Misconception Destroyed:** *"Graph partitioning needs arbitrary guesswork."* (The second Laplacian eigenvector gives a principled relaxation of minimum normalized cut.)

### Figure 3: `fig03_powergrid_centrality_and_kcore.png`
![Power Grid Centrality](fig03_powergrid_centrality_and_kcore.png)
- **What to Look For:** In Panel 1, the crimson articulation points sit at low degrees ($k=2,3,4$) yet reach Betweenness $\approx 0.45$. Panel 2 shows $\lambda_2 = 0.0008$ close to zero, confirming fragile inter-regional bridges.
- **Misconception Destroyed:** *"High degree = high criticality."*

### Figure 4: `fig04_sampling_bias_and_missing_links.png`
![Sampling Bias](fig04_sampling_bias_and_missing_links.png)
- **What to Look For:** Snowball/BFS crawling (crimson) climbs above the true $\langle k \rangle$ and captures hubs much faster than random node sampling (cobalt), distorting degree heterogeneity.
- **Misconception Destroyed:** *"A 30% web/social crawl gives an unbiased snapshot of degree distribution."*

### Figure 5: `fig05_audit_walks_closeness_bridge_paradox.png`
![Failure Audit](fig05_audit_walks_closeness_bridge_paradox.png)
- **What to Look For:** Panel A prints $(A^3)_{0,1} = 2$; Panel B shows Closeness distorting $K_8 + K_3$ while Harmonic preserves scale; Panel C shows Eigenvector centrality collapsing onto one star hub compared to PageRank; Panel D visually isolates the $k=2$ crimson bridge node.

---

## 4. Common Pitfalls & Scientific Guardrails
- **Dataset Scope:** Bundled `power_grid` is a compact $N=486$ classroom subsample; the full Watts–Strogatz grid has $N=4,941, E=6,594$.
- **Physics Boundary:** Topological centrality on a power grid does **not** solve AC/DC Kirchhoff power-flow equations.

---

## 5. Self-Check Quiz
1. **Why is $(A^3)_{0,0} = 0$ on a tree, yet $(A^3)_{0,1} > 0$ on a path $0-1-2-3$?**
   <details><summary>Reveal answer</summary>A tree has no odd cycles (no closed 3-step walks back to 0), so diagonal entries of $A^3$ are 0. However, $0\to 1\to 0\to 1$ and $0\to 1\to 2\to 1$ are valid length-3 walks from 0 to 1.</details>
2. **If a graph splits into 3 disconnected components, what is the multiplicity of $\lambda = 0$ in $L = D - A$?**
   <details><summary>Reveal answer</summary>Exactly 3, because the indicator vector of each connected component lies in the null space of $L$ ($L \mathbf{1}_c = 0$).</details>
3. **Why does PageRank prevent the extreme hub-localization trap seen in pure Eigenvector Centrality?**
   <details><summary>Reveal answer</summary>PageRank adds a random teleportation probability $(1-\alpha)$ uniformly across all nodes, preventing random walks from trapping all spectral mass on a single high-degree hub and its leaves.</details>
4. **In a bipartite author–paper graph, why does projecting onto authors inflate clustering?**
   <details><summary>Reveal answer</summary>Every $m$-author paper creates a full $K_m$ clique among co-authors in the projection, turning single group events into dense triangles.</details>
