# Module 3 Study Guide: Atlas of Network Models & The Scale-Free Courtroom

## 1. The Core Problem in Plain English
Suppose your empirical network has a few huge hubs and many low-degree nodes. Two distinct traps wait for you: (1) claiming a strict "power law" using a broken log-log straight line fit, and (2) claiming "Preferential Attachment built this system!" solely from looking at $P(k)$.
- **Input:** Empirical degree sequence $\{k_i\}$ (and domain context).
- **Hidden Unknown:** Does the tail fit a strict Pareto power law better than Log-Normal/Weibull, and which generative or statistical model family makes sense?
- **Output:** Equal-$(N, E)$ atlas benchmarks, CSN tail tuple $(\hat{\alpha}, k_{\min}, p_{\mathrm{KS}})$, and Vuong likelihood ratio $R$.
- **Method Roles:** `ER / WS / BA / RGG / Fitness / Duplication` `[Generative Model]`, `ERGM / Latent Space / GGM` `[Statistical Inference]`, `CSN MLE + KS + Vuong` `[Statistical Inference]`, `OLS Log-Log Slope` `[Heuristic Score]` *(statistically invalid!)*.

---

## 2. Formula Decoder (Term-by-Term + Tiny Numeric Example)

1. **Continuous & Discrete CSN Power-Law MLE:**
   $$\hat{\alpha} = 1 + n \left[ \sum_{i=1}^n \ln \frac{x_i}{x_{\min}} \right]^{-1} \quad (\text{discrete uses Hurwitz zeta } \zeta(\alpha, k_{\min}))$$
   *Tiny example:* If $n=4$ tail degrees are $[10, 20, 40, 80]$ with $x_{\min}=10$, then $\sum \ln(x_i/10) = 0 + \ln 2 + \ln 4 + \ln 8 = 6\ln 2 \approx 4.16$, giving $\hat{\alpha} = 1 + 4/4.16 \approx 1.96$.
2. **Choosing $k_{\min}$ via Kolmogorov–Smirnov (KS) Distance:**
   $$D = \max_{k \ge k_{\min}} |S(k) - P_{\text{fit}}(k)|$$
   Pick the $k_{\min}$ that minimizes $D$, then bootstrap synthetic tails to get $p_{\mathrm{KS}}$. **Rule:** If $p_{\mathrm{KS}} < 0.10$, reject pure power law!
3. **Vuong Likelihood-Ratio Test:**
   $$R = \sum_{i=1}^n \left[ \ell_{\text{PL}}(x_i) - \ell_{\text{Alt}}(x_i) \right]$$
   $R > 0$ favors Power-Law; $R < 0$ favors Log-Normal/Weibull (check two-sided $p$-value).
4. **Statistical Models Disambiguated:**
   - **ERGM:** $P(G) \propto \exp(\sum \theta_a g_a(G))$ — tests triangles/homophily statistically (watch for MCMC degeneracy).
   - **Latent Space:** $P(A_{ij}=1) = \sigma(\alpha - \|z_i - z_j\|)$ — embeds latent similarity coordinates.
   - **GGM (Statistical):** $\Theta = \Sigma^{-1}$ precision matrix zeros $\iff$ conditional independence.
   - **GNM (Biophysical):** Kirchhoff Laplacian $\Gamma$ of 3D protein $C_\alpha$ springs predicting thermal fluctuations $\langle \Delta R_i^2 \rangle$.

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_equal_ne_visual_topologies.png`
![Equal-NE Atlas](fig01_equal_ne_visual_topologies.png)
- **What to Look For:** Six networks with the **same** $N$ and $E$! Notice how Lattice and RGG have high clustering ($C \approx 0.6$) and long paths, whereas BA and Configuration create star hubs ($k_{\max} \approx 45$) with near-zero clustering.

### Figure 2: `fig02_small_world_ws_phase_window.png`
![WS Phase Window](fig02_small_world_ws_phase_window.png)
- **What to Look For:** The Emerald shaded zone around $p \approx 0.01$—only 1% rewired edges collapses global path length while local clustering stays high.

### Figure 3: `fig03_arxiv_scale_free_courtroom.png`
![Scale-Free Courtroom](fig03_arxiv_scale_free_courtroom.png)
- **What to Look For:** Left panel plots the unbinned **CCDF** $P(K \ge k)$ with both CSN Power-Law and Log-Normal tails; right panel shows the sharp KS valley picking $k_{\min}=3$.

### Figure 4: `fig04_ols_disaster_vs_mle_accuracy.png`
![OLS Disaster](fig04_ols_disaster_vs_mle_accuracy.png)
- **What to Look For:** Simply changing linear bin count from 8 to 32 makes $\alpha_{\text{OLS}}$ swing wildly around the unbiased CSN MLE ($\hat{\alpha} = 1.85$).

### Figure 5: `fig05_mechanism_nonidentifiability_and_ggm_vs_gnm.png`
![Mechanism & GGM vs GNM](fig05_mechanism_nonidentifiability_and_ggm_vs_gnm.png)
- **What to Look For:** Panel 1 shows three distinct mechanisms (BA, Fitness, Duplication–Divergence) overlapping on the CCDF plot; Panels 2 & 3 visually contrast a statistical GGM precision matrix against a biophysical GNM protein spring Laplacian.

---

## 4. Common Pitfalls & Scientific Guardrails
- **Broido & Clauset (2019) vs. Voitalov/Holme:** Strict pure Pareto power laws are rare across empirical graphs, yet heavy-tailed heterogeneity ($\langle k^2 \rangle / \langle k \rangle \gg 1$) still dominates physical dynamics!
- Finite-window subsamples have lower statistical power in the Vuong test than full $N>25,000$ citation networks.

---

## 5. Self-Check Quiz
1. **Why is plotting the CCDF $P(K \ge k)$ better than a linearly binned PDF histogram?**
   <details><summary>Reveal answer</summary>Linear histograms compress sparse high-degree tail bins into noisy flat plateaus and introduce arbitrary bin-width bias; the CCDF uses every data point directly with zero binning.</details>
2. **If a biological PPI network has a heavy-tailed degree distribution, does that prove it grew via Barabási–Albert preferential attachment?**
   <details><summary>Reveal answer</summary>No! Gene duplication–divergence and intrinsic fitness models also generate heavy-tailed degrees without linear preferential attachment.</details>
3. **What is the key physical difference between GGM and GNM?**
   <details><summary>Reveal answer</summary>GGM is a statistical Gaussian Graphical Model where edges come from nonzeros in the inverse covariance (precision) matrix $\Sigma^{-1}$; GNM is a biophysical Gaussian Network Model of elastic harmonic springs between protein residues.</details>
4. **If $p_{\mathrm{KS}} = 0.45$ and Vuong $R = -3.2$ ($p = 0.01$), what is the honest conclusion?**
   <details><summary>Reveal answer</summary>Even though a power law cannot be rejected alone ($p_{\mathrm{KS}} \ge 0.10$), Log-Normal fits significantly better ($R < 0, p < 0.05$), so you should not claim a strict power law.</details>
