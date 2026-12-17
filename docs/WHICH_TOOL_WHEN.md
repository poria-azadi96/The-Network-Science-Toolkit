# Which Tool Should I Use? — Cross-Module Decision Guide

When students get lost in network science, it is rarely because the math is impossible—it is because **different tool families answer completely different questions**. This guide maps your actual research question to the right tool across Modules 01–08 and explicitly labels every tool's **role**.

## Role Badges Used Across This Repository

| Badge | Meaning | Examples |
| :--- | :--- | :--- |
| **`[Generative Model]`** | A stochastic recipe that *builds* synthetic graphs from a rule to test hypotheses or generate nulls. | Erdős–Rényi, Watts–Strogatz, Barabási–Albert, RGG, Hyperbolic $\mathbb{H}^2$, SBM |
| **`[Statistical Inference]`** | Fits a probabilistic model to observed data to infer hidden parameters/groups and test significance. | DC-SBM + MDL, CSN MLE $(\hat{\alpha}, k_{\min})$, Vuong test, GraphicalLassoCV (GGM) |
| **`[Heuristic Score]`** | A fast scalar objective or proxy score without a full generative likelihood or $p$-value. | Modularity $Q$, Forman-Ricci $F_{\text{aug}}$, OLS log-log slope *(biased!)* |
| **`[Optimization / Search]`** | An algorithm that searches for a maximum/minimum of an objective or combinatorial problem. | Louvain, Leiden, MCMC / greedy MDL search, Hopcroft–Karp Maximum Matching |
| **`[Local Diagnostic]`** | Measures a structural property of individual nodes, edges, or neighborhoods. | Harmonic Centrality, Betweenness, Ollivier-Ricci $\kappa_{\text{OR}}$, Fiedler vector $v_2$ |
| **`[Dynamical Model]`** | Evolves states on (or with) a graph over time to study thresholds, cascades, or control. | Site/Bond Percolation, SIS/SIR, Centola Threshold, Kuramoto RK4, Gramian $W_c(T)$ |

---

## Decision Tree: *"What Data Do I Have & What Do I Want to Know?"*

| My Question / Research Goal | Module | Recommended Tool & Role | What Is the Input $\to$ Output? | What NOT to Use |
| :--- | :---: | :--- | :--- | :--- |
| *"Which nodes are critical bridges, even if my graph is disconnected?"* | **01** | **Harmonic Centrality** + **Betweenness** + **Articulation Points** `[Local Diagnostic]` | Graph $G$ $\to$ per-node bridge & distance scores | Raw **Closeness** alone (breaks at $d=\infty$) or **Degree** alone |
| *"Where is the structural bottleneck cut in my graph?"* | **01** | **Laplacian $L=D-A$** + **Fiedler vector $v_2$** `[Local Diagnostic]` | Sparse $G$ $\to$ $\lambda_2$ & sign-split partition | Powers $A^k$ (counts walks, not cuts) |
| *"Is my clustering, motif count, or community score real or just degree noise?"* | **02** | **Maslov–Sneppen Rewiring** + **$Z$-score** `[Generative Model]` | Graph $G$ $\to$ null ensemble distribution & $Z$ | Reporting raw $C$ or $Q$ with no null model |
| *"Do my nodes form genuine communities, core–periphery, or zero structure ($K^*=1$)?"* | **02** | **DC-SBM** `[Statistical Inference]` + **MDL** (`Σ`) | Edge list $G$ $\to$ block IDs or honest $K^*=1$ | **Louvain / $Q$** `[Optimization / Heuristic]` alone (Resolution Limit + hallucinates clusters in ER) |
| *"Is my degree distribution truly a scale-free power law?"* | **03** | **CCDF + CSN MLE + KS Bootstrap + Vuong Test** `[Statistical Inference]` | Degree vector $\{k_i\}$ $\to$ $(\hat{\alpha}, k_{\min}, p_{\text{KS}}, R_{\text{Vuong}})$ | **OLS regression on log-log histogram** `[Heuristic Score]` |
| *"Do my nodes sit in a latent hierarchy + similarity space that supports greedy routing?"* | **04** | **Hyperbolic $\mathbb{H}^2$ Popularity–Similarity** `[Generative Model]` | Node coords $(r_i, \theta_i)$ $\to$ routing success & stretch | Euclidean 2D layout (cannot fit exponential tree growth + heavy tails) |
| *"Which edges act as geometric bottlenecks (fast vs. exact)?"* | **04** | **Ollivier-Ricci $\kappa_{\text{OR}}$** (exact OT) + **Forman $F_{\text{aug}}$** + **Betweenness** `[Local Diagnostic]` | Graph $G$ $\to$ edge curvatures cross-checked with $\Delta S$ | Claiming $\kappa < 0 \implies$ automatic fragility without perturbation check |
| *"When does random failure or targeted attack shatter my network (or coupled layers)?"* | **05** | **Generating Functions ($G_0, G_1$)** + **Adaptive Attack** + **Coupled Cascade ($q$)** `[Dynamical Model]` | Graph(s) + coupling $q$ $\to$ $S(p)$, $p_c$, transition order | Unconditional **Molloy–Reed** on loopy/correlated graphs; ignoring power-flow physics |
| *"What is the epidemic threshold and when do shortcuts fail?"* | **06** | **HMF / QMF / Non-Backtracking** benchmarked against **Monte Carlo SIS/SIR** + **Centola** `[Dynamical Model]` | Graph + $(\beta, \mu)$ or $T$ $\to$ $\lambda_c^{\text{SIS}}, T_c^{\text{SIR}}, \rho_\infty, R_\infty$ | Conflating rate ratio $\lambda=\beta/\mu$ with transmissibility $T$; trusting QMF without IPR check |
| *"Will coupled oscillators lock, and how expensive is external control?"* | **07** | **Kuramoto RK4** + **Liu Matching** + **Cowan Self-Loops** + **Gramian $W_c(T)$** `[Dynamical Model]` | $(A, B, \omega, T)$ $\to$ $r(t), N_D, \kappa(W_c), E_{\min}$ | Claiming controllability from **Liu $N_D$** alone without checking **Gramian $E_{\min}$** |
| *"Can interactions happen across time, groups, or noisy measurements?"* | **08** | **Time-Respecting Paths**, **Hypergraphs**, **GraphicalLassoCV (GGM)** `[Statistical Inference]` | Events $(u,v,t)$, teams, or data $X$ $\to$ causal reach, hypergraph, $\Theta=\Sigma^{-1}$ | Static aggregation, forced simplicial closure, or **naive Pearson thresholding** |

---

## Clarifying Statistical Network Models (Module 3) vs. Biophysical GNM

| Tool | Role | Input $\to$ Output | When to Use It | Key Caveat |
| :--- | :--- | :--- | :--- | :--- |
| **Configuration / Chung–Lu** | `[Generative Model]` | Degree sequence $\{k_i\}$ $\to$ randomized null graphs | Testing whether a pattern is merely an artifact of node degrees | Configuration matches exact degrees; Chung–Lu matches expected degrees $p_{ij}=w_i w_j/\sum w$ |
| **ERGM** *(Exponential Random Graph)* | `[Statistical Inference]` | Observed graph $G$ + target motif stats $g_a(G)$ $\to$ fitted weights $\theta_a$ | Testing whether triangles, reciprocity, or homophily occur beyond chance | Naive triangle terms can cause **MCMC degeneracy** (all-empty or all-full graphs) |
| **Latent Space Model** | `[Statistical Inference]` | Observed graph $G$ $\to$ latent positions $z_i \in \mathbb{R}^d$ (or $\mathbb{H}^2$) | Explaining homophily & transitivity via unobserved similarity geometry | Identifiability up to rotation/translation; requires coordinate inference |
| **GGM** *(Gaussian Graphical Model)* | `[Statistical Inference]` | $n \times p$ continuous node observations $X$ $\to$ sparse Precision Matrix $\Theta = \Sigma^{-1}$ | Separating **direct** conditional dependencies from indirect correlations | Assumes multivariate Gaussianity, sparsity, $n \gg p$; **undirected association $\neq$ causation** |
| **GNM** *(Gaussian Network Model)* | `[Dynamical Model]` | Protein 3D $C_\alpha$ coordinates ($r_c$ cutoff) $\to$ Kirchhoff Laplacian $\Gamma$ & fluctuations | Predicting biophysical protein thermal fluctuations $\langle \Delta R_i^2 \rangle$ | **Completely different from GGM!** Elastic harmonic physics, not statistical inference |

## Separating Community Detection Roles (Module 2)

- **$Q$ (Modularity):** `[Heuristic Score]` — measures intra-community edge excess over the configuration null; blind to non-assortative blocks and biased by the Resolution Limit.
- **Louvain / Leiden:** `[Optimization / Search]` — greedy algorithms that search for high-$Q$ partitions (Leiden adds a refinement step guaranteeing connected communities). They *always* return communities even on pure randomness.
- **SBM / DC-SBM:** `[Generative Model]` / `[Statistical Inference]` — assumes nodes belong to latent blocks $b_i$ with block-to-block affinity $\omega_{rs}$ (and degree propensity $\theta_i$ in DC-SBM).
- **MDL ($\Sigma$):** `[Statistical Inference]` — Peixoto's Minimum Description Length balances data fit ($-\ln P(G|b)$) against model complexity ($-\ln P(b)$), naturally selecting $K^* = 1$ on pure random graphs.
- **MCMC / Greedy MDL:** `[Optimization / Search]` — the sampling/search engine used to minimize $\Sigma$ over candidate partitions.
