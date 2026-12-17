"""Rich 6-9 KB student STUDY_GUIDE.md and enriched summary_report.md builders for Modules 01-08."""
from __future__ import annotations


def guide_module_1(ctx: dict) -> tuple[str, str]:
    summary = f"""# Module 1 Summary Report & Audit Verdict

- **Dataset Mode:** Compact Classroom Subsample (`power_grid`: $N={ctx['n_pg']}, E={ctx['e_pg']}$; full Watts–Strogatz benchmark is $N=4,941, E=6,594$).
- **Spectral Connectivity:** Algebraic connectivity $\\lambda_2 = {ctx['lambda_2']:.5f}$ (very small, reflecting sparse regional coupling across {ctx['n_art']} articulation substations).
- **Walks vs. Paths Proof:** On $P_4$, $(A^3)_{{0,1}} = {ctx['a3_01']}$ (backtracking walks $0\\to1\\to0\\to1$ + $0\\to1\\to2\\to1$ are counted).
- **Bridge Paradox:** Degree-2 bridge node 16 reaches Betweenness $= {ctx['bc_bridge']:.4f}$, outranking degree-7 clique hubs (BC $= {ctx['bc_hub']:.4f}$).
- **Plain-English Verdict:** Raw degree counts and naive Closeness miss structural bottlenecks; pair Harmonic Centrality, Betweenness, and Laplacian $\\lambda_2$—and never infer electrical AC/DC grid stability from topology alone.

{ctx['audit_md']}
"""
    guide = f"""# Module 1 Study Guide: From Reality to Graph — Representation, Spectrum & Centrality Paradoxes

## 1. The Core Problem in Plain English
Before running any algorithm, a researcher must turn a messy real-world system (power stations, proteins, or conversations) into a mathematical matrix $A$. Every modeling choice—direction, weight semantics, sign, projection, or sampling window—silently changes every downstream metric.
- **Input:** Raw entities, interaction logs, and an observation window $\\Delta t$.
- **Hidden Unknown:** Which nodes/edges are truly structural bottlenecks, and which apparent hubs or cliques are merely measurement or projection artifacts?
- **Output:** Sparse adjacency $A$, Laplacian $L = D - A$, spectrum $\\lambda_1 \\le \\lambda_2 \\le \\dots \\le \\lambda_N$, and robust centrality rankings.
- **Method Roles:** `Adjacency A` / `Laplacian L` `[Local Diagnostic]`, `Fiedler Bisection v_2` `[Local Diagnostic]`, `Harmonic & Betweenness Centrality` `[Local Diagnostic]`, `PageRank` `[Local Diagnostic]`, `Sampling Simulator` `[Generative Model]`.

---

## 2. Formula Decoder (Term-by-Term + Tiny Numeric Example)

1. **Powers of Adjacency Count Walks, NOT Simple Paths:**
   $$(A^k)_{{ij}} = \\text{{number of length-}}k\\text{{ walks from }}i\\text{{ to }}j$$
   *Tiny example:* On path $0-1-2-3$, $(A^3)_{{0,1}} = 2$ because $0 \\to 1 \\to 0 \\to 1$ and $0 \\to 1 \\to 2 \\to 1$ revisit nodes!
2. **Graph Laplacian & Component Counting:**
   $$L = D - A, \\qquad x^T L x = \\sum_{{(i,j)\\in E}} (x_i - x_j)^2 \\ge 0$$
   - $D$: diagonal degree matrix ($D_{{ii}} = k_i$).
   - **Rule:** The number of eigenvalues equal to $0$ equals the exact number of connected components. When connected, $\\lambda_2 > 0$ (**algebraic connectivity**) bounds how hard the graph is to cut.
3. **Why Harmonic Centrality Replaces Closeness on Disconnected Graphs:**
   $$C_{{\\text{{close}}}}(u) = \\frac{{N-1}}{{\\sum_{{v\\neq u}} d(u,v)}} \\quad \\text{{vs.}} \\quad H(u) = \\sum_{{v\\neq u}} \\frac{{1}}{{d(u,v)}}$$
   - If even one pair has $d(u,v) = \\infty$, raw Closeness breaks (or silently restricts to the small component), whereas $1/\\infty = 0$ keeps Harmonic Centrality smooth and comparable across components.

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
- **What to Look For:** In Panel 1, the crimson articulation points sit at low degrees ($k=2,3,4$) yet reach Betweenness $\\approx 0.45$. Panel 2 shows $\\lambda_2 = {ctx['lambda_2']:.4f}$ close to zero, confirming fragile inter-regional bridges.
- **Misconception Destroyed:** *"High degree = high criticality."*

### Figure 4: `fig04_sampling_bias_and_missing_links.png`
![Sampling Bias](fig04_sampling_bias_and_missing_links.png)
- **What to Look For:** Snowball/BFS crawling (crimson) climbs above the true $\\langle k \\rangle$ and captures hubs much faster than random node sampling (cobalt), distorting degree heterogeneity.
- **Misconception Destroyed:** *"A 30% web/social crawl gives an unbiased snapshot of degree distribution."*

### Figure 5: `fig05_audit_walks_closeness_bridge_paradox.png`
![Failure Audit](fig05_audit_walks_closeness_bridge_paradox.png)
- **What to Look For:** Panel A prints $(A^3)_{{0,1}} = {ctx['a3_01']}$; Panel B shows Closeness distorting $K_8 + K_3$ while Harmonic preserves scale; Panel C shows Eigenvector centrality collapsing onto one star hub compared to PageRank; Panel D visually isolates the $k=2$ crimson bridge node.

---

## 4. Common Pitfalls & Scientific Guardrails
- **Dataset Scope:** Bundled `power_grid` is a compact $N={ctx['n_pg']}$ classroom subsample; the full Watts–Strogatz grid has $N=4,941, E=6,594$.
- **Physics Boundary:** Topological centrality on a power grid does **not** solve AC/DC Kirchhoff power-flow equations.

---

## 5. Self-Check Quiz
1. **Why is $(A^3)_{{0,0}} = 0$ on a tree, yet $(A^3)_{{0,1}} > 0$ on a path $0-1-2-3$?**
   <details><summary>Reveal answer</summary>A tree has no odd cycles (no closed 3-step walks back to 0), so diagonal entries of $A^3$ are 0. However, $0\\to 1\\to 0\\to 1$ and $0\\to 1\\to 2\\to 1$ are valid length-3 walks from 0 to 1.</details>
2. **If a graph splits into 3 disconnected components, what is the multiplicity of $\\lambda = 0$ in $L = D - A$?**
   <details><summary>Reveal answer</summary>Exactly 3, because the indicator vector of each connected component lies in the null space of $L$ ($L \\mathbf{{1}}_c = 0$).</details>
3. **Why does PageRank prevent the extreme hub-localization trap seen in pure Eigenvector Centrality?**
   <details><summary>Reveal answer</summary>PageRank adds a random teleportation probability $(1-\\alpha)$ uniformly across all nodes, preventing random walks from trapping all spectral mass on a single high-degree hub and its leaves.</details>
4. **In a bipartite author–paper graph, why does projecting onto authors inflate clustering?**
   <details><summary>Reveal answer</summary>Every $m$-author paper creates a full $K_m$ clique among co-authors in the projection, turning single group events into dense triangles.</details>
"""
    return summary, guide


def guide_module_2(ctx: dict) -> tuple[str, str]:
    summary = f"""# Module 2 Summary Report & Audit Verdict

- **Dataset Mode:** Compact Classroom Subsample (`yeast_ppi`: $N={ctx['n_ppi']}, E={ctx['e_ppi']}$).
- **Motif Null Benchmark:** Observed triangles $= {ctx['obs_tri']}$ vs. Maslov–Sneppen null $= {ctx['null_tri']:.1f} \\pm {ctx['null_std']:.1f}$ ($Z = {ctx['z_tri']:.2f}$).
- **ER Noise Illusion vs. MDL:** On pure Erdős–Rényi noise, Louvain invents $K={ctx['k_er_louv']}$ clusters ($Q={ctx['q_er']:.2f}$), whereas DC-SBM MDL selects $K^*={ctx['k_er_mdl']}$.
- **Resolution Limit:** On a Ring of 32 $K_4$ cliques, Louvain ($\\gamma=1$) merges neighboring cliques down to $K={ctx['k_rc']}$.
- **Plain-English Verdict:** High $Q$ never proves communities exist. Benchmark motifs against degree-preserving nulls and prefer DC-SBM + MDL over raw Modularity maximization.

{ctx['audit_md']}
"""
    guide = f"""# Module 2 Study Guide: Null Models, Statistical Inference & The Community Detection Trap

## 1. The Core Problem in Plain English
You are handed an edge list $G$, **without** the hidden organizational chart or functional group labels. Your goal is to decide two things: (1) Are the clusters and triangles you see genuinely surprising given node degrees? (2) If groups exist, what is the true partition—or should the model honestly report $K^* = 1$ (no structure)?
- **Input:** Unlabeled edge list $G=(V,E)$.
- **Hidden Unknown:** Latent group memberships $b_i$ and block affinity matrix $\\omega_{{rs}}$.
- **Output:** Null $Z$-scores, partition vector `Group_ID`, or honest $K^*=1$ rejection on noise.
- **Method Roles:** `Maslov–Sneppen` `[Generative Model]`, `Modularity Q` `[Heuristic Score]`, `Louvain / Leiden` `[Optimization / Search]`, `SBM / DC-SBM + MDL` `[Statistical Inference]`.

---

## 2. Formula Decoder (Separating Heuristic $Q$ from Generative DC-SBM + MDL)

| Method | Role | Input $\\to$ Output | Critical Failure or Strength |
| :--- | :--- | :--- | :--- |
| **Modularity $Q$** | `[Heuristic Score]` | $(G, \\text{{partition}}) \\to \\text{{scalar }} Q$ | Assumes assortativity; Resolution Limit merges cliques when $k_c < \\sqrt{{2E}}$ |
| **Louvain / Leiden** | `[Optimization / Search]` | $G \\to \\text{{high-}}Q\\text{{ partition}}$ | Always splits even pure ER noise into colorful groups ($Q \\approx 0.3$–$0.5$) |
| **DC-SBM** | `[Statistical Inference]` | $G \\to (\\theta_i, \\omega_{{rs}}, b_i)$ | Decouples node degree $\\theta_i$ from block affinity $\\omega_{{rs}}$; captures core–periphery |
| **MDL ($\\Sigma$)** | `[Statistical Inference]` | $(G, b) \\to \\text{{nats }} \\Sigma$ | Penalizes extra blocks automatically; selects $K^* = 1$ on pure random graphs |

1. **Modularity $Q$:**
   $$Q = \\frac{{1}}{{2E}} \\sum_{{i,j}} \\left[ A_{{ij}} - \\gamma \\frac{{k_i k_j}}{{2E}} \\right] \\delta(c_i, c_j)$$
   - First term $A_{{ij}}$: actual edge; second term $k_i k_j / (2E)$: expected edges under Configuration null.
2. **Minimum Description Length (MDL, Peixoto):**
   $$\\Sigma(G, b) = \\underbrace{{-\\ln P(G \\mid b)}}_{{\\text{{Data Entropy (fits better as }}K\\uparrow\\text{{)}}}} + \\underbrace{{-\\ln P(b)}}_{{\\text{{Model Penalty (grows as }}K\\uparrow\\text{{)}}}}$$
   *Why $K^*=1$ wins on ER noise:* Splitting an ER graph into $K=2$ barely reduces Data Entropy because edges are uniformly random, so the extra Model Penalty makes $\\Sigma(K=2) > \\Sigma(K=1)$!

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_null_models_visual_comparison.png`
![Null Models](fig01_null_models_visual_comparison.png)
- **What to Look For:** Compare clustering $C$ and $\\max k$ across the three panels: ER destroys hubs; Maslov–Sneppen preserves exact node degrees while breaking local triangles.

### Figure 2: `fig02_yeast_ppi_motif_zscore_and_partitions.png`
![Yeast PPI Audit](fig02_yeast_ppi_motif_zscore_and_partitions.png)
- **What to Look For:** Left panel shows Yeast PPI triangles sitting $Z={ctx['z_tri']:.1f}$ standard deviations above the rewired null. Middle panel compares NMI against external GO/complex annotations.
- **Misconception Destroyed:** *"Yeast GO/complex labels are 100% absolute ground truth."* (They are noisy external validation evidence, incomplete from assay bias.)

### Figure 3: `fig03_resolution_and_degeneracy_landscape.png`
![Resolution Landscape](fig03_resolution_and_degeneracy_landscape.png)
- **What to Look For:** Panel 1 shows $K$ climbing monotonically with $\\gamma$; Panel 3 shows seed-to-seed NMI $< 1.0$, proving high-$Q$ partitions are degenerate across random starts.

### Figure 4: `fig04_resolution_limit_ring_of_cliques.png`
![Resolution Limit](fig04_resolution_limit_ring_of_cliques.png)
- **What to Look For:** Thirty-two crisp $K_4$ cliques arranged on a ring, yet standard Louvain ($\\gamma=1$) merges adjacent pairs into $K={ctx['k_rc']}$ crimson clusters!

### Figure 5: `fig05_nonassortative_blocks_and_mdl_audit.png`
![Non-Assortative & MDL](fig05_nonassortative_blocks_and_mdl_audit.png)
- **What to Look For:** Core–Periphery (dense top-left + off-diagonal strip) and Bipartite (empty diagonal blocks!) violate Modularity's assortative assumption. On pure ER noise ($K_{{\\text{{true}}}}=1$), Louvain hallucinates $K={ctx['k_er_louv']}$ while DC-SBM MDL selects $K^*={ctx['k_er_mdl']}$.

---

## 4. Common Pitfalls & Scientific Guardrails
- Never report a single Louvain run without checking seed stability and $\\gamma$ sensitivity.
- Always compare against a null graph (ER or Configuration) before claiming community discovery.

---

## 5. Self-Check Quiz
1. **If Louvain returns $Q = 0.42$ on your network, does that prove real communities exist?**
   <details><summary>Reveal answer</summary>No! Even a sparse Erdős–Rényi random graph routinely achieves $Q \\approx 0.3$–$0.5$ under Louvain optimization because maximizing $Q$ fits random Poisson fluctuations.</details>
2. **Why does Degree-Corrected SBM (DC-SBM) outperform standard SBM on biological networks?**
   <details><summary>Reveal answer</summary>Standard SBM assumes uniform expected degrees within each block, forcing it to split hubs from low-degree leaves; DC-SBM adds node propensity $\\theta_i$ so hubs and leaves can belong to the same functional block.</details>
3. **In MDL, what prevents overfitting ($K \\to N$)?**
   <details><summary>Reveal answer</summary>The model complexity term $-\\ln P(b)$ (cost of specifying the partition and block edge counts $\\omega_{{rs}}$) rises rapidly as $K$ increases, penalizing splits that do not genuinely compress the edge list.</details>
4. **Why can Modularity $Q$ fail on a Core–Periphery network?**
   <details><summary>Reveal answer</summary>Modularity rewards dense edges *within* every group and sparse edges *between* groups, whereas a periphery connects densely to the core and almost not at all to itself.</details>
"""
    return summary, guide


def guide_module_3(ctx: dict) -> tuple[str, str]:
    summary = f"""# Module 3 Summary Report & Audit Verdict

- **Dataset Mode:** Compact Classroom Subsample (`arxiv`: $N={ctx['n_arx']}, E={ctx['e_arx']}$; full arXiv Hep-Th benchmarks span $N\\sim 27,000+$ for higher Vuong power).
- **CSN Power-Law Fit:** $\\hat{{\\alpha}} = {ctx['alpha']:.3f}$, $k_{{\\min}} = {ctx['kmin']}$, $p_{{\\mathrm{{KS}}}} = {ctx['p_ks']:.3f}$.
- **Vuong Model Comparison:** vs. Log-Normal $R={ctx['r_ln']:.2f}$ ($p={ctx['p_ln']:.3f}$); vs. Weibull $R={ctx['r_wb']:.2f}$ ($p={ctx['p_wb']:.3f}$).
- **OLS Failure:** Linearly binned log-log OLS returns bin-sensitive $\\alpha_{{\\mathrm{{OLS}}}} = {ctx['alpha_ols']:.2f}$.
- **Plain-English Verdict:** Never eyeball a log-log plot or run OLS on histogram bins; always pair CCDF + CSN MLE + KS bootstrap + Vuong test, and never claim BA mechanism from degree shape alone.

{ctx['audit_md']}
"""
    guide = f"""# Module 3 Study Guide: Atlas of Network Models & The Scale-Free Courtroom

## 1. The Core Problem in Plain English
Suppose your empirical network has a few huge hubs and many low-degree nodes. Two distinct traps wait for you: (1) claiming a strict "power law" using a broken log-log straight line fit, and (2) claiming "Preferential Attachment built this system!" solely from looking at $P(k)$.
- **Input:** Empirical degree sequence $\\{{k_i\\}}$ (and domain context).
- **Hidden Unknown:** Does the tail fit a strict Pareto power law better than Log-Normal/Weibull, and which generative or statistical model family makes sense?
- **Output:** Equal-$(N, E)$ atlas benchmarks, CSN tail tuple $(\\hat{{\\alpha}}, k_{{\\min}}, p_{{\\mathrm{{KS}}}})$, and Vuong likelihood ratio $R$.
- **Method Roles:** `ER / WS / BA / RGG / Fitness / Duplication` `[Generative Model]`, `ERGM / Latent Space / GGM` `[Statistical Inference]`, `CSN MLE + KS + Vuong` `[Statistical Inference]`, `OLS Log-Log Slope` `[Heuristic Score]` *(statistically invalid!)*.

---

## 2. Formula Decoder (Term-by-Term + Tiny Numeric Example)

1. **Continuous & Discrete CSN Power-Law MLE:**
   $$\\hat{{\\alpha}} = 1 + n \\left[ \\sum_{{i=1}}^n \\ln \\frac{{x_i}}{{x_{{\\min}}}} \\right]^{{-1}} \\quad (\\text{{discrete uses Hurwitz zeta }} \\zeta(\\alpha, k_{{\\min}}))$$
   *Tiny example:* If $n=4$ tail degrees are $[10, 20, 40, 80]$ with $x_{{\\min}}=10$, then $\\sum \\ln(x_i/10) = 0 + \\ln 2 + \\ln 4 + \\ln 8 = 6\\ln 2 \\approx 4.16$, giving $\\hat{{\\alpha}} = 1 + 4/4.16 \\approx 1.96$.
2. **Choosing $k_{{\\min}}$ via Kolmogorov–Smirnov (KS) Distance:**
   $$D = \\max_{{k \\ge k_{{\\min}}}} |S(k) - P_{{\\text{{fit}}}}(k)|$$
   Pick the $k_{{\\min}}$ that minimizes $D$, then bootstrap synthetic tails to get $p_{{\\mathrm{{KS}}}}$. **Rule:** If $p_{{\\mathrm{{KS}}}} < 0.10$, reject pure power law!
3. **Vuong Likelihood-Ratio Test:**
   $$R = \\sum_{{i=1}}^n \\left[ \\ell_{{\\text{{PL}}}}(x_i) - \\ell_{{\\text{{Alt}}}}(x_i) \\right]$$
   $R > 0$ favors Power-Law; $R < 0$ favors Log-Normal/Weibull (check two-sided $p$-value).
4. **Statistical Models Disambiguated:**
   - **ERGM:** $P(G) \\propto \\exp(\\sum \\theta_a g_a(G))$ — tests triangles/homophily statistically (watch for MCMC degeneracy).
   - **Latent Space:** $P(A_{{ij}}=1) = \\sigma(\\alpha - \\|z_i - z_j\\|)$ — embeds latent similarity coordinates.
   - **GGM (Statistical):** $\\Theta = \\Sigma^{{-1}}$ precision matrix zeros $\\iff$ conditional independence.
   - **GNM (Biophysical):** Kirchhoff Laplacian $\\Gamma$ of 3D protein $C_\\alpha$ springs predicting thermal fluctuations $\\langle \\Delta R_i^2 \\rangle$.

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_equal_ne_visual_topologies.png`
![Equal-NE Atlas](fig01_equal_ne_visual_topologies.png)
- **What to Look For:** Six networks with the **same** $N$ and $E$! Notice how Lattice and RGG have high clustering ($C \\approx 0.6$) and long paths, whereas BA and Configuration create star hubs ($k_{{\\max}} \\approx 45$) with near-zero clustering.

### Figure 2: `fig02_small_world_ws_phase_window.png`
![WS Phase Window](fig02_small_world_ws_phase_window.png)
- **What to Look For:** The Emerald shaded zone around $p \\approx 0.01$—only 1% rewired edges collapses global path length while local clustering stays high.

### Figure 3: `fig03_arxiv_scale_free_courtroom.png`
![Scale-Free Courtroom](fig03_arxiv_scale_free_courtroom.png)
- **What to Look For:** Left panel plots the unbinned **CCDF** $P(K \\ge k)$ with both CSN Power-Law and Log-Normal tails; right panel shows the sharp KS valley picking $k_{{\\min}}={ctx['kmin']}$.

### Figure 4: `fig04_ols_disaster_vs_mle_accuracy.png`
![OLS Disaster](fig04_ols_disaster_vs_mle_accuracy.png)
- **What to Look For:** Simply changing linear bin count from 8 to 32 makes $\\alpha_{{\\text{{OLS}}}}$ swing wildly around the unbiased CSN MLE ($\\hat{{\\alpha}} = {ctx['alpha']:.2f}$).

### Figure 5: `fig05_mechanism_nonidentifiability_and_ggm_vs_gnm.png`
![Mechanism & GGM vs GNM](fig05_mechanism_nonidentifiability_and_ggm_vs_gnm.png)
- **What to Look For:** Panel 1 shows three distinct mechanisms (BA, Fitness, Duplication–Divergence) overlapping on the CCDF plot; Panels 2 & 3 visually contrast a statistical GGM precision matrix against a biophysical GNM protein spring Laplacian.

---

## 4. Common Pitfalls & Scientific Guardrails
- **Broido & Clauset (2019) vs. Voitalov/Holme:** Strict pure Pareto power laws are rare across empirical graphs, yet heavy-tailed heterogeneity ($\\langle k^2 \\rangle / \\langle k \\rangle \\gg 1$) still dominates physical dynamics!
- Finite-window subsamples have lower statistical power in the Vuong test than full $N>25,000$ citation networks.

---

## 5. Self-Check Quiz
1. **Why is plotting the CCDF $P(K \\ge k)$ better than a linearly binned PDF histogram?**
   <details><summary>Reveal answer</summary>Linear histograms compress sparse high-degree tail bins into noisy flat plateaus and introduce arbitrary bin-width bias; the CCDF uses every data point directly with zero binning.</details>
2. **If a biological PPI network has a heavy-tailed degree distribution, does that prove it grew via Barabási–Albert preferential attachment?**
   <details><summary>Reveal answer</summary>No! Gene duplication–divergence and intrinsic fitness models also generate heavy-tailed degrees without linear preferential attachment.</details>
3. **What is the key physical difference between GGM and GNM?**
   <details><summary>Reveal answer</summary>GGM is a statistical Gaussian Graphical Model where edges come from nonzeros in the inverse covariance (precision) matrix $\\Sigma^{{-1}}$; GNM is a biophysical Gaussian Network Model of elastic harmonic springs between protein residues.</details>
4. **If $p_{{\\mathrm{{KS}}}} = 0.45$ and Vuong $R = -3.2$ ($p = 0.01$), what is the honest conclusion?**
   <details><summary>Reveal answer</summary>Even though a power law cannot be rejected alone ($p_{{\\mathrm{{KS}}}} \\ge 0.10$), Log-Normal fits significantly better ($R < 0, p < 0.05$), so you should not claim a strict power law.</details>
"""
    return summary, guide


def guide_module_4(ctx: dict) -> tuple[str, str]:
    summary = f"""# Module 4 Summary Report & Audit Verdict

- **Hyperbolic $\\mathbb{{H}}^2$ Baseline ($N=140, T=0.2$):** Clustering $C = {ctx['hyp_clust']:.3f}$, Greedy Routing Success $= {ctx['route_succ']:.1%}$ (mean stretch $= {ctx['route_stretch']:.2f}$).
- **Ollivier vs. Forman Disagreement (Yeast PPI 90-node subgraph):** Correlation $r = {ctx['r_or_fr']:.2f}$; {ctx['n_cuts']} edges disconnect the subgraph upon single-edge removal.
- **Plain-English Verdict:** Hyperbolic geometry resolves the clustering + heavy-tail puzzle, while negative Ricci curvature highlights candidate bottlenecks that **must** be cross-checked against Betweenness and perturbation $\\Delta S$.

{ctx['audit_md']}
"""
    guide = f"""# Module 4 Study Guide: Disentangling Topology from Geometry — Hyperbolic Space & Ricci Curvature

## 1. The Core Problem in Plain English
Even when a network has no physical GPS coordinates (e.g., Internet routers, PPIs, or citations), pure adjacency topology cannot explain **two engineering problems**: (1) how real graphs achieve both tight triangles *and* hubs while staying navigable without a global map; (2) how to score individual edges locally to spot structural bottlenecks without running expensive global shortest paths.
- **Input:** Unweighted graph $G$ (or latent coordinates $(r_i, \\theta_i)$ in $\\mathbb{{H}}^2$).
- **Hidden Unknown:** Latent hierarchy/similarity coordinates and local geometric edge bottlenecks.
- **Output:** Greedy routing success rate, Wasserstein-1 **Ollivier-Ricci** $\\kappa_{{\\text{{OR}}}}$, and combinatorial **Forman-Ricci** $F_{{\\text{{aug}}}}$.
- **Method Roles:** `Hyperbolic RHG` `[Generative Model]`, `Greedy Routing` `[Local Diagnostic]`, `Ollivier-Ricci` `[Local Diagnostic]`, `Forman-Ricci` `[Heuristic Score]` / `[Local Diagnostic]`.

---

## 2. Formula Decoder (Term-by-Term + Tiny Numeric Example)

1. **Why Flat 2D Space Fails Trees — Exponential Hyperbolic Room:**
   In Euclidean space, circle circumference grows linearly ($2\\pi R$). In hyperbolic space ($\\kappa = -1$), circumference grows **exponentially** ($2\\pi \\sinh R \\sim e^R$), giving plenty of room for tree leaves on the rim while keeping hubs near $r \\approx 0$!
   $$\\cosh d_{{\\mathbb{{H}}}} = \\cosh r_i \\cosh r_j - \\sinh r_i \\sinh r_j \\cos(\\Delta\\theta_{{ij}})$$
   - **Radius $r_i$:** Popularity / hierarchy (smaller $r_i \\implies$ higher degree).
   - **Angle $\\theta_i$:** Similarity (close $\\Delta\\theta \\implies$ clustering).
2. **Ollivier-Ricci Curvature (Optimal Transport):**
   $$\\kappa_{{\\text{{OR}}}}(u, v) = 1 - \\frac{{W_1(\\mu_u, \\mu_v)}}{{d(u, v)}}$$
   *Tiny example:* Place uniform mass on neighbors of $u$ and $v$:
   - On a **clique $K_4$**, neighbors overlap heavily $\\implies W_1 < 1 \\implies \\kappa_{{\\text{{OR}}}} > 0$.
   - On a **barbell bridge**, neighbors sit in separate cliques ($d=3$ apart) $\\implies W_1 > 1 \\implies \\kappa_{{\\text{{OR}}}} < 0$.
3. **Augmented Forman-Ricci (Combinatorial):**
   $$F_{{\\text{{aug}}}}(e) = 4 - k_u - k_v + 3\\,\\#(\\text{{triangles containing }} e)$$
   *Watch the false-alarm trap:* A hub ($k_u=20$) attached to a dead-end leaf ($k_v=1$) has $F = 4 - 20 - 1 = -17$ (huge negative!) even though deleting that leaf changes nothing globally ($\\Delta S \\approx 0$)!

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_poincare_disk_and_geodesic_routing.png`
![Poincare Greedy Routing](fig01_poincare_disk_and_geodesic_routing.png)
- **What to Look For:** Follow the crimson path in the Poincaré disk: a rim node forwards to a neighbor closer in $d_{{\\mathbb{{H}}}}$, climbing inward to a central hub, crossing angle, and descending to the target—reaching {ctx['route_succ']:.1%} success with zero global routing tables!

### Figure 2: `fig02_euclidean_vs_hyperbolic_dual_puzzle.png`
![Dual Puzzle](fig02_euclidean_vs_hyperbolic_dual_puzzle.png)
- **What to Look For:** Left panel places BA (high CV, low $C$), RGG (low CV, high $C$), and **only $\\mathbb{{H}}^2$** in the top-right corner! Right panel shows rising temperature $T$ destroying both clustering and routing.

### Figure 3: `fig03_curvature_motif_gallery.png`
![Curvature Motifs](fig03_curvature_motif_gallery.png)
- **What to Look For:** Green edges = positive curvature ($K_6$ clique, OR $= +0.80$); blue = flat 2D grid (OR $= 0.00$); crimson = barbell bottleneck bridge (OR $= -0.60$).

### Figure 4: `fig04_ollivier_vs_forman_disagreement.png`
![Ollivier vs Forman](fig04_ollivier_vs_forman_disagreement.png)
- **What to Look For:** Correlation between Ollivier and Forman on Yeast PPI is only $r={ctx['r_or_fr']:.2f}$—they measure distinct geometric features (optimal transport vs. degree/triangle arithmetic).

### Figure 5: `fig05_bottleneck_cross_validation_audit.png`
![Bottleneck Cross-Check](fig05_bottleneck_cross_validation_audit.png)
- **What to Look For:** Notice blue dots in the left scatter that have $\\kappa_{{\\text{{OR}}}} < 0$ yet $\\Delta S = 0$! Negative curvature flags candidate bottlenecks, which you **must** cross-check against Betweenness and perturbation $\\Delta S$.

---

## 4. Common Pitfalls & Scientific Guardrails
- Never claim brains or social networks literally sit in physical hyperbolic space; $\\mathbb{{H}}^2$ is an effective latent geometry.
- Never equate negative Forman or Ollivier curvature with automatic system fragility without running cut/perturbation checks.

---

## 5. Self-Check Quiz
1. **Why can't a 2D Euclidean Random Geometric Graph produce both high clustering and scale-free hubs?**
   <details><summary>Reveal answer</summary>Because uniform density in flat $\\mathbb{{R}}^2$ gives every node roughly the same local ball area $\\pi r_c^2$, capping degree variance unless extreme density inhomogeneity is imposed.</details>
2. **In the Popularity–Similarity model, what do $r_i$, $\\theta_i$, and $T$ represent?**
   <details><summary>Reveal answer</summary>$r_i$ encodes popularity/hierarchy (smaller $r$ = older/hub), $\\theta_i$ encodes similarity (nearby angles form triangles), and $T$ controls geometric noise (higher $T$ lowers clustering).</details>
3. **Give an example where Forman-Ricci is strongly negative yet edge removal barely affects global connectivity.**
   <details><summary>Reveal answer</summary>A pendant/leaf edge attached to a high-degree hub ($k_u=20, k_v=1, \\#\\Delta=0$): $F = 4 - 20 - 1 = -17$, yet removing the leaf only detaches 1 node.</details>
4. **Why does Ollivier-Ricci scale slower ($O(k^3)$ per edge) than Forman-Ricci ($O(1)$)?**
   <details><summary>Reveal answer</summary>Ollivier-Ricci solves a linear-programming / optimal-transport problem ($W_1$) over each edge's neighborhood measures, whereas Forman-Ricci only counts degrees and triangles.</details>
"""
    return summary, guide


def guide_module_5(ctx: dict) -> tuple[str, str]:
    summary = f"""# Module 5 Summary Report & Audit Verdict

- **Dataset Mode:** Compact Classroom Subsample (`power_grid`: $N={ctx['n_pg']}, E={ctx['e_pg']}$; full Watts–Strogatz grid is $N=4,941, E=6,594$).
- **Molloy–Reed Tree Limit:** BA $\\langle k^2 \\rangle / \\langle k \\rangle = {ctx['mr_ba']:.2f}$ ($p_c \\approx {ctx['pc_ba']:.2f}$) vs. ER ${ctx['mr_er']:.2f}$ ($p_c \\approx {ctx['pc_er']:.2f}$).
- **Power Grid Attack Gap (15% Removed):** Betweenness attack drops $S$ to ${ctx['s_betw_15']:.3f}$ vs. Random failure ${ctx['s_rand_15']:.3f}$.
- **Plain-English Verdict:** Heavy tails resist random failure yet shatter under hub attacks; interdependent cascades shift from 1st-order collapse back to continuous 2nd-order when coupling $q$ is lowered; topology alone never predicts electrical blackouts.

{ctx['audit_md']}
"""
    guide = f"""# Module 5 Study Guide: Statistical Physics of Networks — Percolation & Interdependent Cascades

## 1. The Core Problem in Plain English
Real infrastructure (power grids, communication networks, supply chains) fails in two ways: random component wear-and-tear or targeted attacks/cascades. We want to predict the critical survival threshold $p_c$ where the giant connected component $S(p)$ vanishes—and understand when collapse is gradual (2nd-order) vs. sudden and catastrophic (1st-order).
- **Input:** Topology $G$ (or coupled layers $G_A, G_B$ with coupling $q$), occupation $p$, or removal strategy.
- **Hidden Unknown:** Critical percolation threshold $p_c$ and order of phase transition.
- **Output:** Giant component curve $S(p)$, mutual giant component $S_\\infty(p)$, and overload cascade survival.
- **Method Roles:** `Site/Bond Percolation` `[Dynamical Model]`, `Generating Functions G_0/G_1 & Molloy-Reed` `[Statistical Inference]` / `[Local Diagnostic]`, `Coupled Cascade & Motter-Lai` `[Dynamical Model]`.

---

## 2. Formula Decoder (Term-by-Term + Tiny Numeric Example)

1. **The Excess-Degree Inspection Paradox:**
   $$q_k = \\frac{{(k+1) P(k+1)}}{{\\langle k \\rangle}}, \\qquad \\langle k_{{\\text{{ex}}}} \\rangle = \\frac{{\\langle k^2 \\rangle}}{{\\langle k \\rangle}} - 1$$
   *Why following a random edge hits hubs:* A node with degree $k=10$ owns 10 edge stubs, making it $10\\times$ more likely to sit at the end of a random edge than a degree-1 leaf!
2. **Molloy–Reed Criterion (Uncorrelated Locally Tree-Like Configuration Limit, $N \\to \\infty$):**
   $$\\frac{{\\langle k^2 \\rangle}}{{\\langle k \\rangle}} > 2, \\qquad p_c = \\frac{{1}}{{\\langle k^2 \\rangle / \\langle k \\rangle - 1}}$$
   *Tiny example:* If $\\langle k \\rangle = 4$ and $\\langle k^2 \\rangle = 24$, then $\\langle k^2 \\rangle / \\langle k \\rangle = 6 > 2$, giving $p_c = 1/(6-1) = 0.20$.
3. **Generating Function Fixed Point:**
   $$G_0(x) = \\sum_k P(k) x^k, \\quad G_1(x) = \\frac{{G_0'(x)}}{{\\langle k \\rangle}}, \\quad u = 1 - p + p G_1(u), \\quad S = 1 - G_0(u)$$
   $u$ is the probability that following a random edge fails to reach the giant component.

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_percolation_visual_snapshots.png`
![Percolation Snapshots](fig01_percolation_visual_snapshots.png)
- **What to Look For:** Watch the crimson giant component grow from isolated fragments ($S=0.08$) to a spanning backbone ($S=0.55$) to full connectivity ($S=1.00$).

### Figure 2: `fig02_generating_functions_and_molloy_reed.png`
![Generating Functions](fig02_generating_functions_and_molloy_reed.png)
- **What to Look For:** Left panel matches Monte Carlo points onto the exact $G_0, G_1$ curve; right panel shows the nontrivial fixed point $u < 1$ emerging only when $p > p_c$!

### Figure 3: `fig03_robust_yet_fragile_ba_vs_er.png`
![Robust Yet Fragile](fig03_robust_yet_fragile_ba_vs_er.png)
- **What to Look For:** The huge gap between green (random failure) and crimson (targeted hub attack) in BA vs. the narrow gap in ER.
- **Misconception Destroyed:** *"Scale-free networks are unconditionally robust."* (They are robust to random errors, fragile to hub attacks.)

### Figure 4: `fig04_interdependent_cascade_coupling_q.png`
![Interdependent Coupling](fig04_interdependent_cascade_coupling_q.png)
- **What to Look For:** Panel 1 traces failures bouncing back and forth between layers at $q=1.0$ until total collapse. Panel 2 proves Parshani et al. (2010): reducing coupling $q$ shifts the abrupt 1st-order cliff back into a smooth 2nd-order curve!

### Figure 5: `fig05_powergrid_attacks_and_load_cascade.png`
![Power Grid & Load](fig05_powergrid_attacks_and_load_cascade.png)
- **What to Look For:** Left panel compares Betweenness vs. Degree vs. Forman attacks on the Power Grid; right panel shows Motter–Lai overload cascades when capacity tolerance $\\alpha$ is small even after losing **one** node!

---

## 4. Common Pitfalls & Scientific Guardrails
- **Molloy–Reed Validity:** Strictly valid in uncorrelated, locally tree-like configuration limits ($N \\to \\infty$). Loops and clustering shift real $p_c$.
- **Power Grid Caveat:** {ctx['caveat']}

---

## 5. Self-Check Quiz
1. **Why is the average degree of a random neighbor $\\langle k_{{\\text{{nn}}}} \\rangle = \\langle k^2 \\rangle / \\langle k \\rangle$ always $\\ge \\langle k \\rangle$?**
   <details><summary>Reveal answer</summary>Because $\\langle k^2 \\rangle / \\langle k \\rangle = \\langle k \\rangle + \\mathrm{{Var}}(k)/\\langle k \\rangle \\ge \\langle k \\rangle$, due to stub-inspection bias toward higher-degree nodes.</details>
2. **Are ALL interdependent two-layer networks guaranteed to suffer discontinuous 1st-order collapse?**
   <details><summary>Reveal answer</summary>No! Parshani, Buldyrev & Havlin (2010) proved that reducing dependency coupling strength $q$ below a critical $q_c$ restores a continuous 2nd-order phase transition.</details>
3. **Why can a single edge failure trigger a blackout even while the static power-grid graph remains 99% connected?**
   <details><summary>Reveal answer</summary>Load redistribution (Motter–Lai) shifts flow onto neighboring lines, pushing them above capacity $C_i = (1+\\alpha)L_i(0)$ and causing an overload cascade.</details>
4. **Why does adaptive Betweenness attack often fracture modular infrastructure faster than static Degree attack?**
   <details><summary>Reveal answer</summary>Because modular networks rely on low-degree inter-module bridges rather than high-degree local hubs; Betweenness targets those bridges directly.</details>
"""
    return summary, guide


def guide_module_6(ctx: dict) -> tuple[str, str]:
    summary = f"""# Module 6 Summary Report & Audit Verdict

- **Epidemic Thresholds (BA, N=160):** HMF SIS $\\lambda_c^{{\\mathrm{{SIS}}}}={ctx['lam_hmf']:.3f}$, QMF SIS $\\lambda_c^{{\\mathrm{{QMF}}}}={ctx['lam_qmf']:.3f}$, Percolation SIR $T_c^{{\\mathrm{{SIR}}}}={ctx['t_sir']:.3f}$, Non-Backtracking SIR $T_c^{{\\mathrm{{NB}}}}={ctx['t_nb']:.3f}$.
- **Hub Localization Breakdown:** Star+Ring IPR $= {ctx['ipr_star']:.3f}$ vs. 4-Regular IPR $= {ctx['ipr_reg']:.3f}$.
- **SocioPatterns Sensor (Subsample {ctx['sp_events']} events):** Friend-nominated cohort mean degree $= {ctx['deg_friend']:.1f}$ vs. random $= {ctx['deg_rand']:.1f}$ (early-warning lead $= {ctx['lead']:.2f}$ steps).
- **Plain-English Verdict:** Never mix rate ratio $\\lambda=\\beta/\\mu$ with transmissibility $T$; always check QMF for hub localization (IPR) and benchmark analytical thresholds against Monte Carlo.

{ctx['audit_md']}
"""
    guide = f"""# Module 6 Study Guide: Mean-Field Theory, Spreading Dynamics & Complex Contagion

## 1. The Core Problem in Plain English
When a pathogen, rumor, or behavior spreads across a graph, exact stochastic equations track $2^N$ states—impossible for large $N$. We climb a ladder of mean-field approximations (Homogeneous MF $\\to$ HMF $\\to$ QMF $\\to$ Non-Backtracking Message Passing) to predict epidemic thresholds, and we test where those approximations break!
- **Input:** Contact graph $G$, infection/recovery parameters $(\\beta, \\mu)$ or transmissibility $T$, or adoption threshold $\\theta$.
- **Hidden Unknown:** Critical outbreak threshold ($\\lambda_c$ or $T_c$), final size $R_\\infty$, and whether clustering helps or hurts.
- **Output:** Analytical thresholds benchmarked against Monte Carlo SIS/SIR curves, IPR localization check, and sensor lead times.
- **Method Roles:** `HMF / QMF / Non-Backtracking` `[Statistical Inference]` / `[Local Diagnostic]`, `Monte Carlo SIS/SIR / Centola / Bounded Confidence` `[Dynamical Model]`.

---

## 2. Formula Decoder (Separating SIS $\\lambda_c$ vs. SIR $T_c$)

1. **Random-Walk Mixing & Stationary Distribution:**
   $$\\pi_i = \\frac{{k_i}}{{2E}}, \\qquad \\tau_{{\\text{{mix}}}} \\sim \\frac{{1}}{{1 - |\\lambda_2(P)|}}$$
   Higher spectral gap $1 - |\\lambda_2(P)|$ means diffusion mixes exponentially faster.
2. **Never Conflate Rate Ratio $\\lambda = \\beta/\\mu$ with Transmissibility $T$:**
   - **HMF SIS (reinfection allowed):** $\\lambda_c^{{\\text{{SIS}}}} = \\dfrac{{\\langle k \\rangle}}{{\\langle k^2 \\rangle}}$
   - **Percolation SIR (bond transmissibility $T \\in [0,1]$):** $T_c^{{\\text{{SIR}}}} = \\dfrac{{\\langle k \\rangle}}{{\\langle k^2 \\rangle - \\langle k \\rangle}}$ *(note the $-\\langle k \\rangle$: an infected node cannot reinfect the neighbor it caught the disease from!)*
   - **Continuous-time Markovian HMF SIR:** $\\lambda_c^{{\\text{{SIR}}}} = \\dfrac{{\\langle k \\rangle}}{{\\langle k^2 \\rangle - 2\\langle k \\rangle}}$
3. **QMF & Non-Backtracking Matrix $B$:**
   $$\\lambda_c^{{\\text{{QMF}}}} \\approx \\frac{{1}}{{\\Lambda_{{\\max}}(A)}}, \\qquad T_c^{{\\text{{NB}}}} \\approx \\frac{{1}}{{\\Lambda_{{\\max}}(B)}}, \\qquad \\mathrm{{IPR}} = \\sum_i v_i^4$$
   - If $\\mathrm{{IPR}} \\to O(1)$, the principal eigenvector of $A$ has **localized on a single star hub**, causing QMF to underestimate the true global epidemic threshold!

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_random_walk_mixing_and_stationary.png`
![Random Walks](fig01_random_walk_mixing_and_stationary.png)
- **What to Look For:** Panel 1 proves $\\pi_i = k_i/(2E)$ sits cleanly on the straight diagonal; Panel 2 shows BA's large spectral gap driving TV distance to zero orders of magnitude faster than a 1D lattice.

### Figure 2: `fig02_epidemic_thresholds_sis_vs_sir.png`
![SIS vs SIR](fig02_epidemic_thresholds_sis_vs_sir.png)
- **What to Look For:** Left panel plots SIS prevalence vs. $\\lambda = \\beta/\\mu$ (with HMF and QMF vertical lines); right panel plots SIR outbreak size vs. transmissibility $T$ (with Percolation and Non-Backtracking lines).

### Figure 3: `fig03_centola_simple_vs_complex_contagion.png`
![Complex Contagion](fig03_centola_simple_vs_complex_contagion.png)
- **What to Look For:** When $\\theta=2$ social reinforcement is required, destroying local triangles via random rewiring ($p > 0.1$) **stalls** global adoption—the opposite of simple pathogen spreading!
- **Misconception Destroyed:** *"Shortcuts always speed up contagion."* (Regime-dependent: depends on $\\theta$, seed cluster size, and noise.)

### Figure 4: `fig04_opinion_dynamics_bounded_confidence.png`
![Opinion Dynamics](fig04_opinion_dynamics_bounded_confidence.png)
- **What to Look For:** Narrow confidence tolerance ($\\varepsilon = 0.14$) locks opinions into fragmented crimson clusters; wide tolerance ($\\varepsilon = 0.45$) produces green consensus.

### Figure 5: `fig05_hub_localization_and_friendship_sensor.png`
![Localization & Sensor](fig05_hub_localization_and_friendship_sensor.png)
- **What to Look For:** Panel 1 shows eigenvector mass spiking onto Node 0 (hub); Panel 2 contrasts its huge IPR (${ctx['ipr_star']:.3f}$) vs. a 4-regular graph (${ctx['ipr_reg']:.3f}$); Panel 3 shows friend-nominated sensors catching SocioPatterns outbreaks ${ctx['lead']:.2f}$ steps earlier!

---

## 4. Common Pitfalls & Scientific Guardrails
- Always verify mean-field threshold formulas with stochastic Monte Carlo simulations.
- Remember that Centola's wide-bridge advantage is **model- and threshold-dependent**, not an unconditional universal law.

---

## 5. Self-Check Quiz
1. **Why is there a $-\\langle k \\rangle$ in $T_c^{{\\text{{SIR}}}} = \\langle k \\rangle / (\\langle k^2 \\rangle - \\langle k \\rangle)$ but not in $\\lambda_c^{{\\text{{SIS}}}}$?**
   <details><summary>Reveal answer</summary>In SIR, recovered nodes cannot be reinfected, so a newly infected node can only transmit along its remaining $k - 1$ (excess) edges, subtracting $\\langle k \\rangle$ from $\\langle k^2 \\rangle$.</details>
2. **What does a high Inverse Participation Ratio ($\\mathrm{{IPR}} = \\sum v_i^4 \\approx 0.5$) warn you about QMF?**
   <details><summary>Reveal answer</summary>The principal eigenvector is localized on one hub and its immediate neighbors, meaning $1/\\Lambda_{{\\max}}(A)$ reflects local hub activation rather than a sustainable global endemic state.</details>
3. **Why do random shortcuts hurt Complex Contagion ($\\theta = 2$) in Watts–Strogatz networks?**
   <details><summary>Reveal answer</summary>Random shortcuts break the local redundant triangles ("wide bridges") needed for a node to receive simultaneous reinforcement from 2+ already-adopted neighbors.</details>
4. **How does the Friendship Paradox give early outbreak warning without mapping the whole network?**
   <details><summary>Reveal answer</summary>Asking random people to name a friend samples nodes with mean degree $\\langle k^2 \\rangle / \\langle k \\rangle \\ge \\langle k \\rangle$, which sit closer to infection hubs and get hit earlier.</details>
"""
    return summary, guide


def guide_module_7(ctx: dict) -> tuple[str, str]:
    summary = f"""# Module 7 Summary Report & Audit Verdict

- **Power Grid Subnetwork MSF Eigenratio:** $\\lambda_N / \\lambda_2 = {ctx['msf_pg']:.2f}$ (applicable strictly to bounded Type-II MSF regimes).
- **3-Layer Control Paradox (Directed SF, N=40):**
  - Layer 1 (Liu 2011, no self-dynamics): $N_D = {ctx['liu_nd']}$ (drivers avoid hubs: mean degree ${ctx['drv_deg']:.1f}$ vs. network ${ctx['net_deg']:.1f}$).
  - Layer 2 (Cowan 2012, with self-dynamics $A_{{ii}} \\neq 0$): $N_D = {ctx['cowan_nd']}$.
  - Layer 3 (Controllability Gramian $W_c(T)$): 1-actuator energy $E_{{\\min}} = {ctx['e_m1']:.2e}$ drops to ${ctx['e_m25']:.2e}$ at $M=25$.
- **Plain-English Verdict:** Structural controllability via Maximum Matching is NOT practical controllability; always inspect nodal self-dynamics and Gramian energy $E_{{\\min}}$.

{ctx['audit_md']}
"""
    guide = f"""# Module 7 Study Guide: Collective Synchronization & The Control Paradox

## 1. The Core Problem in Plain English
Module 7 contrasts two opposite ways to organize a network: (1) **Synchronization** (internal coupling $K$ lets oscillators lock autonomously), and (2) **Control** (external actuators $B u(t)$ steer node states to a desired target). The notorious trap here is confusing *structural rank controllability* on paper with *physically affordable control energy*.
- **Input:** Adjacency/Laplacian $(A, L)$, natural frequencies $\\omega_i$, input matrix $B$, and horizon $T$.
- **Hidden Unknown:** Critical locking $K_c$, explosive hysteresis, true driver count $N_D$, and physical control energy $E_{{\\min}}$.
- **Output:** Order parameter $r(t)$, MSF $\\lambda_N/\\lambda_2$, Liu vs. Cowan $N_D$, and Gramian $E_{{\\min}}$.
- **Method Roles:** `Kuramoto RK4` `[Dynamical Model]`, `MSF Eigenratio` `[Local Diagnostic]`, `Liu Maximum Matching` `[Optimization / Search]`, `Cowan Self-Loop SCC` `[Local Diagnostic]`, `Controllability Gramian W_c` `[Dynamical Model]`.

---

## 2. Formula Decoder (The 3 Layers of the Control Paradox)

1. **Kuramoto Coupled Oscillators & Order Parameter:**
   $$\\dot{{\\theta}}_i = \\omega_i + K \\sum_j A_{{ij}} \\sin(\\theta_j - \\theta_i), \\qquad r(t) e^{{i\\psi(t)}} = \\frac{{1}}{{N}} \\sum_j e^{{i\\theta_j(t)}}$$
   - **Frequency sync:** $\\dot{{\\theta}}_i \\to \\Omega$ (common speed, phases may hold constant offsets). **Phase sync:** $\\theta_i \\approx \\theta_j$ ($r \\to 1$).
2. **Master Stability Function (MSF) Scope Limit:**
   $$\\frac{{\\lambda_N}}{{\\lambda_2}} < \\frac{{\\alpha_2}}{{\\alpha_1}}$$
   *Valid ONLY for identical oscillators in bounded (Type-II) MSF stability intervals $[\\alpha_1, \\alpha_2]$!*
3. **The 3-Layer Control Paradox ($\\dot{{x}} = A x + B u$):**
   - **Layer 1 (Liu, Slotine & Barabási 2011):** Directed Maximum Matching assuming $A_{{ii}} = 0$ (no nodal self-dynamics). Unmatched nodes become drivers ($N_D={ctx['liu_nd']}$), avoiding hubs!
   - **Layer 2 (Cowan et al. 2012):** Add realistic nodal self-dynamics ($A_{{ii}} \\neq 0$, e.g., metabolic decay). Every node becomes self-matched, collapsing structural drivers to sink SCCs ($N_D={ctx['cowan_nd']}$)!
   - **Layer 3 (Practical Gramian $W_c(T)$):**
     $$W_c(T) = \\int_0^T e^{{At}} B B^T e^{{A^T t}}\\,dt, \\qquad E_{{\\min}} = \\Delta x^T W_c(T)^{{-1}} \\Delta x \\propto \\frac{{1}}{{\\lambda_{{\\min}}(W_c)}}$$
     With only 1 actuator, $W_c$ is astronomically ill-conditioned ($E_{{\\min}} \\approx {ctx['e_m1']:.1e}$)—completely uncontrollable in physical reality!

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_kuramoto_phasor_circle_and_dynamics.png`
![Kuramoto Phasors](fig01_kuramoto_phasor_circle_and_dynamics.png)
- **What to Look For:** Watch the scattered phases at $K=0.15$ ($r={ctx['r_low']:.2f}$) align tightly around the crimson mean vector at $K=2.50$ ($r={ctx['r_high']:.2f}$).

### Figure 2: `fig02_standard_vs_explosive_synchronization.png`
![Explosive & MSF](fig02_standard_vs_explosive_synchronization.png)
- **What to Look For:** Correlating $\\omega_i \\propto k_i$ holds back hubs until a sudden abrupt 1st-order jump! Right panel compares $\\lambda_N/\\lambda_2$ across topologies (note Power Grid's high ratio).

### Figure 3: `fig03_layer1_vs_layer2_matching_and_selfloops.png`
![Liu vs Cowan](fig03_layer1_vs_layer2_matching_and_selfloops.png)
- **What to Look For:** Crimson driver nodes sit on low-degree periphery (mean deg ${ctx['drv_deg']:.1f}$ vs. network ${ctx['net_deg']:.1f}$), while adding self-loops collapses $N_D$ from {ctx['liu_nd']} down to {ctx['cowan_nd']}!

### Figure 4: `fig04_layer3_gramian_energy_and_horizon.png`
![Gramian Energy](fig04_layer3_gramian_energy_and_horizon.png)
- **What to Look For:** A log-scale drop of **18 orders of magnitude** in $E_{{\\min}}$ as actuator count $M$ increases from 1 to 25 (and steep energy rise when time horizon $T$ shrinks).
- **Misconception Destroyed:** *"Kalman rank $= N$ means you can steer the network with 1 driver node."*

### Figure 5: `fig05_sync_vs_control_synthesis_dashboard.png`
![Sync vs Control](fig05_sync_vs_control_synthesis_dashboard.png)
- **What to Look For:** Jointly maps bounded MSF eigenratio $\\lambda_N/\\lambda_2$ against practical Gramian energy $E_{{\\min}}$ across canonical topologies.

---

## 4. Common Pitfalls & Scientific Guardrails
- Never apply MSF $\\lambda_N/\\lambda_2$ universally to non-identical or unbounded-MSF oscillators.
- Always pair structural controllability checks with self-loop analysis (Cowan) and finite-horizon Gramian energy $W_c(T)$.

---

## 5. Self-Check Quiz
1. **What is the difference between frequency synchronization and phase synchronization?**
   <details><summary>Reveal answer</summary>Frequency sync means all oscillators lock to a common angular velocity $\\dot{{\\theta}}_i \\to \\Omega$ (possibly with constant phase lags), whereas phase sync means their angles $\\theta_i(t)$ themselves coalesce ($r \\to 1$).</details>
2. **Why does degree–frequency correlation ($\\omega_i \\propto k_i$) produce explosive synchronization?**
   <details><summary>Reveal answer</summary>Hubs oscillate much faster than their low-degree neighbors, preventing gradual local cluster locking until coupling $K$ crosses a threshold where the entire network snaps into sync abruptly.</details>
3. **Why did Cowan et al. (2012) critique Liu et al. (2011)?**
   <details><summary>Reveal answer</summary>Liu et al. assumed zero nodal self-dynamics ($A_{{ii}}=0$); adding realistic self-dynamics allows every node to match itself, collapsing structural driver count to one per sink SCC.</details>
4. **If $N_D = 1$ passes Kalman rank, why is practical control still impossible?**
   <details><summary>Reveal answer</summary>Controllability signals decay exponentially with distance from the single actuator, making $\\lambda_{{\\min}}(W_c) \\sim 10^{{-18}}$ and $E_{{\\min}} \\sim 10^{{18}}$.</details>
"""
    return summary, guide


def guide_module_8(ctx: dict) -> tuple[str, str]:
    summary = f"""# Module 8 Summary Report & Audit Verdict

- **SocioPatterns Temporal Causality (Subsample {ctx['sp_events']} events):** Burstiness $B = {ctx['burstiness']:.3f}$; static aggregation invented **{ctx['false_paths']}** impossible non-causal paths!
- **arXiv Higher-Order Downward Closure:** {ctx['missing_sub']} missing sub-faces $\\implies$ dataset is a **Hypergraph**, NOT a Simplicial Complex.
- **Correlation Thresholding Trap:** On pure IID Gaussian noise, naive $\\tau=0.09$ invents **{ctx['trap_edges']}** fake edges ($C={ctx['trap_clust']:.2f}$), whereas `GraphicalLassoCV` (GGM) recovers **{ctx['ggm_edges']}** edges.
- **Link Prediction (Stratified Holdout):** Adamic–Adar AUROC $= {ctx['aa_auroc']:.3f}$, AUPRC $= {ctx['aa_auprc']:.3f}$.
- **Plain-English Verdict:** Preserve time-respecting causality, distinguish hypergraphs from simplicial complexes via downward closure, and never threshold raw Pearson correlations.

{ctx['audit_md']}
"""
    guide = f"""# Module 8 Study Guide: Beyond Static Graphs, Network Reconstruction & Scientific Audit

## 1. The Core Problem in Plain English
Real systems unfold in time, involve simultaneous group interactions (3+ nodes at once), and often must be *reconstructed* from noisy time series rather than directly observed. Flattening time, squeezing groups into pairs, or thresholding Pearson correlations creates dramatic artifacts that look like real discoveries.
- **Input:** Event stream $(u, v, t)$, group hyperedges, multilayer snapshots, or continuous observations $X \\in \\mathbb{{R}}^{{n\\times p}}$.
- **Hidden Unknown:** Causal time-respecting reachability, true group vs. pairwise structure, and direct conditional dependencies $\\Theta = \\Sigma^{{-1}}$.
- **Output:** Temporal reachability, burstiness $B$, downward-closure verdict, GGM graph, and stratified AUROC/AUPRC.
- **Method Roles:** `Time-Respecting Paths / Burstiness` `[Local Diagnostic]`, `Supra-Adjacency / Hypergraph Checker` `[Local Diagnostic]`, `GraphicalLassoCV (GGM)` `[Statistical Inference]`, `Pearson Thresholding` `[Heuristic Score]` *(trap!)*.

---

## 2. Formula Decoder (Term-by-Term + Tiny Numeric Example)

1. **Why Static Aggregation Invents Impossible Causality:**
   If `(B, C)` happens at $t=1$ and `(A, B)` happens at $t=4$, $A$ **cannot** reach $C$ forward in time—yet static aggregation draws $A-B-C$ and assumes $A \\to C$ exists!
2. **Burstiness Index ($B \\in [-1, 1]$):**
   $$B = \\frac{{\\sigma_\\tau - \\mu_\\tau}}{{\\sigma_\\tau + \\mu_\\tau}}$$
   $B > 0$ = bursty clusters separated by long silences (like human messaging); $B = 0$ = Poisson; $B = -1$ = periodic clockwork.
3. **Hypergraph vs. Simplicial Complex (Downward Closure):**
   - **Hypergraph:** Edge $\\{{A, B, C\\}}$ can exist *without* $\\{{A, B\\}}, \\{{B, C\\}}, \\{{A, C\\}}$.
   - **Simplicial Complex:** Strictly requires **Downward Closure** (every sub-face must exist!).
4. **Why Pearson Correlation Is NOT Transitive vs. GGM Precision Matrix:**
   In chain $X \\to Y \\to Z$, $\\mathrm{{Corr}}(X, Z) > 0$ indirectly, so naive thresholding draws a fake $(X, Z)$ triangle! In a **GGM**, partial correlation $\\rho_{{ij|\\text{{rest}}}} = -\\Theta_{{ij}}/\\sqrt{{\\Theta_{{ii}}\\Theta_{{jj}}}}$ zeroes out $\\Theta_{{XZ}} = 0$ (assuming multivariate Gaussianity, sparsity, and $n \\gg p$).

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_temporal_causality_and_burstiness.png`
![Temporal Causality](fig01_temporal_causality_and_burstiness.png)
- **What to Look For:** Panel 1 diagrams the exact impossible path ($t=1$ then $t=4$); Panel 2 shows heavy-tailed inter-event silences ($B={ctx['burstiness']:.2f}$); Panel 3 counts {ctx['false_paths']} false static paths on SocioPatterns.

### Figure 2: `fig02_multilayer_supra_adjacency_and_higherorder.png`
![Supra-Adjacency & Higher Order](fig02_multilayer_supra_adjacency_and_higherorder.png)
- **What to Look For:** Left panel displays the block Supra-Adjacency $\\mathcal{{A}}$ (intra-layer diagonals $A^{{[\\alpha]}}$, inter-layer couplings $\\omega I$); right panel shows {ctx['missing_sub']} missing sub-faces in arXiv co-authorship (must use a Hypergraph!).

### Figure 3: `fig03_correlation_thresholding_trap_visual.png`
![Correlation Trap](fig03_correlation_thresholding_trap_visual.png)
- **What to Look For:** Pure IID Gaussian noise (true edges = **0**) spawns {ctx['trap_edges']} fake crimson edges at $\\tau=0.09$, while `GraphicalLassoCV` cleanly recovers {ctx['ggm_edges']} edges!
- **Misconception Destroyed:** *"Thresholding a correlation matrix at $|r| > \\tau$ reveals physical network connections."*

### Figure 4: `fig04_correlation_sweep_and_link_prediction.png`
![Sweep & Link Prediction](fig04_correlation_sweep_and_link_prediction.png)
- **What to Look For:** Left panel shows fake edges exploding as $\\tau$ drops; right panel evaluates link prediction with both AUROC and class-imbalance-aware AUPRC on a strict edge holdout.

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
   <details><summary>Reveal answer</summary>No! Time-respecting paths must be non-decreasing in timestamp ($t_1 \\le t_2$), though a static projection falsely connects $u-v-w$.</details>
2. **When should you model group data as a Hypergraph instead of a Simplicial Complex?**
   <details><summary>Reveal answer</summary>Whenever a higher-order group interaction does NOT imply all subset interactions also occurred separately (i.e. downward closure fails).</details>
3. **Name two strict assumptions required by Gaussian Graphical Models (Graphical Lasso).**
   <details><summary>Reveal answer</summary>Multivariate Gaussianity (or monotone copula transform), true underlying precision sparsity, and sufficient sample size ($n \\gg p$ or strong $\\ell_1$ tuning).</details>
4. **Why is AUPRC critical alongside AUROC for sparse network link prediction?**
   <details><summary>Reveal answer</summary>In sparse networks, true non-edges vastly outnumber true edges ($O(N^2)$ vs. $O(N)$), so AUROC can look optimistically high even when precision on top-ranked predictions is low.</details>
"""
    return summary, guide
