# The 12 Conceptual Traps in Network Science (And How to Fix Each One)

Every trap below appears in published literature—and is reproduced explicitly in this repository's notebooks.

1. **Trap 1: Closeness Centrality on Disconnected Graphs (Module 1)**
   - *The Fallacy:* Standard Closeness $C(u) = (N-1)/\sum_v d(u,v)$ breaks when $d(u,v) = \infty$ (or NetworkX silently normalizes only within each component, distorting small isolated components).
   - *The Fix:* Always use **Harmonic Centrality** $H(u) = \sum_{v \neq u} 1/d(u,v)$ with $1/\infty = 0$, and check the multiplicity of $\lambda = 0$ in $L = D - A$.

2. **Trap 2: Confusing $A^k$ Walks with Simple Paths & Hubs with Bridges (Module 1)**
   - *The Fallacy:* Reading $(A^k)_{ij}$ as "simple paths of length $k$" (it includes backtracking walks like $0 \to 1 \to 0 \to 1$), or ranking importance solely by degree $k$ while missing $k=2$ **articulation bridges**.
   - *The Fix:* Pair Degree with Betweenness, articulation points, and bridge-edge checks.

3. **Trap 3: Modularity $Q$ Hallucinates Order & Suffers the Resolution Limit (Module 2)**
   - *The Fallacy:* Running Louvain on a pure Erdős–Rényi random graph outputs $Q \approx 0.3$–$0.5$ and colorful communities out of pure Poisson noise; meanwhile on a ring of small cliques ($k_c < \sqrt{2E}$), standard $Q$ ($\gamma=1$) merges distinct cliques together.
   - *The Fix:* Use **DC-SBM + Minimum Description Length (MDL)**, which selects $K^* = 1$ on pure noise and handles core–periphery/bipartite blocks.

4. **Trap 4: Conflating Observed Degree Shape with Generative Mechanism (Module 3)**
   - *The Fallacy:* *"My degree distribution looks power-law, therefore my system grew by Barabási–Albert preferential attachment."*
   - *The Fix:* Fitness, Duplication–Divergence, and multiplicative growth all yield heavy tails. Test mechanisms directly against longitudinal growth/attachment data, not static $P(k)$.

5. **Trap 5: Log-Log Histogram OLS Regression Illusion (Module 3)**
   - *The Fallacy:* Fitting a straight OLS line to a linearly binned log-log degree histogram. Arbitrary bin widths compress tails, break Gaussian error assumptions, and lack a valid $p$-value.
   - *The Fix:* Use **CCDF + Clauset–Shalizi–Newman MLE $(\hat{\alpha}, k_{\min})$ + KS bootstrap + Vuong likelihood-ratio test** against Log-Normal and Weibull.

6. **Trap 6: Confusing GGM (Statistical) with GNM (Biophysical) (Module 3)**
   - *The Fallacy:* Both get called "Gaussian Networks", leading students to mix up Precision Matrices $\Theta = \Sigma^{-1}$ (conditional independence) with elastic Kirchhoff spring Laplacians $\Gamma$ (protein thermal fluctuations).
   - *The Fix:* Always write out **Gaussian Graphical Model (GGM)** vs. **Gaussian Network Model (GNM)** explicitly.

7. **Trap 7: "Why Use Geometry on Non-Spatial Graphs?" & Literal $\mathbb{H}^2$ Fallacy (Module 4)**
   - *The Fallacy:* Either dismissing latent geometry on social/biological graphs because nodes lack GPS coordinates, or claiming brains literally live inside a physical hyperbolic disk.
   - *The Fix:* Latent coordinates $(r, \theta)$ are an effective compressed language uniting hierarchy (popularity) and similarity—always validate predictive power (e.g., greedy routing or link prediction).

8. **Trap 8: Equating Negative Ricci Curvature with Automatic Fragility (Module 4)**
   - *The Fallacy:* Assuming any edge with $\kappa < 0$ will shatter the network if removed. Basic Forman-Ricci ($4 - k_u - k_v$) becomes hugely negative on a hub's dead-end leaf edge (`k_u=20, k_v=1`) where removal causes $\Delta S = 0$!
   - *The Fix:* Cross-check Ollivier-Ricci, Forman-Ricci, Edge Betweenness, and single-edge perturbation $\Delta S$.

9. **Trap 9: Unconditional Molloy–Reed & Topology $\neq$ Power Flow (Module 5)**
   - *The Fallacy:* Applying $\langle k^2\rangle/\langle k\rangle > 2$ to clustered/correlated finite graphs, assuming interdependent collapse is always 1st-order (ignoring coupling $q$), or equating topological Power Grid disconnection with real electrical blackout physics.
   - *The Fix:* State locally tree-like limits, test tunable coupling $q$, include Motter–Lai load cascades, and state domain physics caveats.

10. **Trap 10: Conflating $\lambda = \beta/\mu$ with $T$, Ignoring Hub Localization & Overgeneralizing Centola (Module 6)**
    - *The Fallacy:* Mixing SIS $\lambda_c = \langle k \rangle / \langle k^2 \rangle$ with SIR $T_c = \langle k \rangle / (\langle k^2 \rangle - \langle k \rangle)$, trusting QMF $1/\Lambda_{\max}(A)$ when eigenvectors localize on a star hub, or claiming clustering *always* helps complex contagion regardless of $\theta$ or seed size.
    - *The Fix:* Benchmark every analytical threshold against Monte Carlo and compute the QMF Inverse Participation Ratio (IPR).

11. **Trap 11: The 3-Layer Control Paradox & MSF Over-Claiming (Module 7)**
    - *The Fallacy:* Using Liu Maximum Matching ($N_D$ without self-dynamics) to claim a real biological/power network is "easily controlled", ignoring Cowan self-dynamics ($A_{ii}\neq 0$) and Controllability Gramian $W_c(T)$ energy explosion ($E_{\min} \sim 10^{18}$), or applying $\lambda_N/\lambda_2$ to unbounded MSF systems.
    - *The Fix:* Audit all 3 control layers (`Liu` $\to$ `Cowan` $\to$ `Gramian`) and state bounded MSF validity.

12. **Trap 12: Static Time-Aggregation & Naive Correlation Thresholding (Module 8)**
    - *The Fallacy:* Flattening temporal contacts into a static graph (creating impossible backward-in-time paths), forcing **Simplicial Complexes** onto group data that violates **Downward Closure**, or thresholding Pearson correlation matrices (which are **not** transitive and invent fake small-world triangles out of pure noise).
    - *The Fix:* Use time-respecting paths, Hypergraphs when sub-faces are absent, and Partial Correlation / GGM (`GraphicalLassoCV`) with strict Gaussianity & $n \gg p$ caveats.
