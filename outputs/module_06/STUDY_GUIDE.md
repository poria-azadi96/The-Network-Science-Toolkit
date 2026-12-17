# Module 6 Study Guide: Mean-Field Theory, Spreading Dynamics & Complex Contagion

## 1. The Core Problem in Plain English
When a pathogen, rumor, or behavior spreads across a graph, exact stochastic equations track $2^N$ states—impossible for large $N$. We climb a ladder of mean-field approximations (Homogeneous MF $\to$ HMF $\to$ QMF $\to$ Non-Backtracking Message Passing) to predict epidemic thresholds, and we test where those approximations break!
- **Input:** Contact graph $G$, infection/recovery parameters $(\beta, \mu)$ or transmissibility $T$, or adoption threshold $\theta$.
- **Hidden Unknown:** Critical outbreak threshold ($\lambda_c$ or $T_c$), final size $R_\infty$, and whether clustering helps or hurts.
- **Output:** Analytical thresholds benchmarked against Monte Carlo SIS/SIR curves, IPR localization check, and sensor lead times.
- **Method Roles:** `HMF / QMF / Non-Backtracking` `[Statistical Inference]` / `[Local Diagnostic]`, `Monte Carlo SIS/SIR / Centola / Bounded Confidence` `[Dynamical Model]`.

---

## 2. Formula Decoder (Separating SIS $\lambda_c$ vs. SIR $T_c$)

1. **Random-Walk Mixing & Stationary Distribution:**
   $$\pi_i = \frac{k_i}{2E}, \qquad \tau_{\text{mix}} \sim \frac{1}{1 - |\lambda_2(P)|}$$
   Higher spectral gap $1 - |\lambda_2(P)|$ means diffusion mixes exponentially faster.
2. **Never Conflate Rate Ratio $\lambda = \beta/\mu$ with Transmissibility $T$:**
   - **HMF SIS (reinfection allowed):** $\lambda_c^{\text{SIS}} = \dfrac{\langle k \rangle}{\langle k^2 \rangle}$
   - **Percolation SIR (bond transmissibility $T \in [0,1]$):** $T_c^{\text{SIR}} = \dfrac{\langle k \rangle}{\langle k^2 \rangle - \langle k \rangle}$ *(note the $-\langle k \rangle$: an infected node cannot reinfect the neighbor it caught the disease from!)*
   - **Continuous-time Markovian HMF SIR:** $\lambda_c^{\text{SIR}} = \dfrac{\langle k \rangle}{\langle k^2 \rangle - 2\langle k \rangle}$
3. **QMF & Non-Backtracking Matrix $B$:**
   $$\lambda_c^{\text{QMF}} \approx \frac{1}{\Lambda_{\max}(A)}, \qquad T_c^{\text{NB}} \approx \frac{1}{\Lambda_{\max}(B)}, \qquad \mathrm{IPR} = \sum_i v_i^4$$
   - If $\mathrm{IPR} \to O(1)$, the principal eigenvector of $A$ has **localized on a single star hub**, causing QMF to underestimate the true global epidemic threshold!

---

## 3. How to Read Figures 01–05

### Figure 1: `fig01_random_walk_mixing_and_stationary.png`
![Random Walks](fig01_random_walk_mixing_and_stationary.png)
- **What to Look For:** Panel 1 proves $\pi_i = k_i/(2E)$ sits cleanly on the straight diagonal; Panel 2 shows BA's large spectral gap driving TV distance to zero orders of magnitude faster than a 1D lattice.

### Figure 2: `fig02_epidemic_thresholds_sis_vs_sir.png`
![SIS vs SIR](fig02_epidemic_thresholds_sis_vs_sir.png)
- **What to Look For:** Left panel plots SIS prevalence vs. $\lambda = \beta/\mu$ (with HMF and QMF vertical lines); right panel plots SIR outbreak size vs. transmissibility $T$ (with Percolation and Non-Backtracking lines).

### Figure 3: `fig03_centola_simple_vs_complex_contagion.png`
![Complex Contagion](fig03_centola_simple_vs_complex_contagion.png)
- **What to Look For:** When $\theta=2$ social reinforcement is required, destroying local triangles via random rewiring ($p > 0.1$) **stalls** global adoption—the opposite of simple pathogen spreading!
- **Misconception Destroyed:** *"Shortcuts always speed up contagion."* (Regime-dependent: depends on $\theta$, seed cluster size, and noise.)

### Figure 4: `fig04_opinion_dynamics_bounded_confidence.png`
![Opinion Dynamics](fig04_opinion_dynamics_bounded_confidence.png)
- **What to Look For:** Narrow confidence tolerance ($\varepsilon = 0.14$) locks opinions into fragmented crimson clusters; wide tolerance ($\varepsilon = 0.45$) produces green consensus.

### Figure 5: `fig05_hub_localization_and_friendship_sensor.png`
![Localization & Sensor](fig05_hub_localization_and_friendship_sensor.png)
- **What to Look For:** Panel 1 shows eigenvector mass spiking onto Node 0 (hub); Panel 2 contrasts its huge IPR ($0.197$) vs. a 4-regular graph ($0.016$); Panel 3 shows friend-nominated sensors catching SocioPatterns outbreaks $-0.03$ steps earlier!

---

## 4. Common Pitfalls & Scientific Guardrails
- Always verify mean-field threshold formulas with stochastic Monte Carlo simulations.
- Remember that Centola's wide-bridge advantage is **model- and threshold-dependent**, not an unconditional universal law.

---

## 5. Self-Check Quiz
1. **Why is there a $-\langle k \rangle$ in $T_c^{\text{SIR}} = \langle k \rangle / (\langle k^2 \rangle - \langle k \rangle)$ but not in $\lambda_c^{\text{SIS}}$?**
   <details><summary>Reveal answer</summary>In SIR, recovered nodes cannot be reinfected, so a newly infected node can only transmit along its remaining $k - 1$ (excess) edges, subtracting $\langle k \rangle$ from $\langle k^2 \rangle$.</details>
2. **What does a high Inverse Participation Ratio ($\mathrm{IPR} = \sum v_i^4 \approx 0.5$) warn you about QMF?**
   <details><summary>Reveal answer</summary>The principal eigenvector is localized on one hub and its immediate neighbors, meaning $1/\Lambda_{\max}(A)$ reflects local hub activation rather than a sustainable global endemic state.</details>
3. **Why do random shortcuts hurt Complex Contagion ($\theta = 2$) in Watts–Strogatz networks?**
   <details><summary>Reveal answer</summary>Random shortcuts break the local redundant triangles ("wide bridges") needed for a node to receive simultaneous reinforcement from 2+ already-adopted neighbors.</details>
4. **How does the Friendship Paradox give early outbreak warning without mapping the whole network?**
   <details><summary>Reveal answer</summary>Asking random people to name a friend samples nodes with mean degree $\langle k^2 \rangle / \langle k \rangle \ge \langle k \rangle$, which sit closer to infection hubs and get hit earlier.</details>
