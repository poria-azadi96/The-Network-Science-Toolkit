# Module 5 Study Guide: Statistical Physics of Networks — Percolation & Interdependent Cascades

## 1. The Core Problem in Plain English
Real infrastructure (power grids, communication networks, supply chains) fails in two ways: random component wear-and-tear or targeted attacks/cascades. We want to predict the critical survival threshold $p_c$ where the giant connected component $S(p)$ vanishes—and understand when collapse is gradual (2nd-order) vs. sudden and catastrophic (1st-order).
- **Input:** Topology $G$ (or coupled layers $G_A, G_B$ with coupling $q$), occupation $p$, or removal strategy.
- **Hidden Unknown:** Critical percolation threshold $p_c$ and order of phase transition.
- **Output:** Giant component curve $S(p)$, mutual giant component $S_\infty(p)$, and overload cascade survival.
- **Method Roles:** `Site/Bond Percolation` `[Dynamical Model]`, `Generating Functions G_0/G_1 & Molloy-Reed` `[Statistical Inference]` / `[Local Diagnostic]`, `Coupled Cascade & Motter-Lai` `[Dynamical Model]`.

---

## 2. Formula Decoder (Term-by-Term + Tiny Numeric Example)

1. **The Excess-Degree Inspection Paradox:**
   $$q_k = \frac{(k+1) P(k+1)}{\langle k \rangle}, \qquad \langle k_{\text{ex}} \rangle = \frac{\langle k^2 \rangle}{\langle k \rangle} - 1$$
   *Why following a random edge hits hubs:* A node with degree $k=10$ owns 10 edge stubs, making it $10\times$ more likely to sit at the end of a random edge than a degree-1 leaf!
2. **Molloy–Reed Criterion (Uncorrelated Locally Tree-Like Configuration Limit, $N \to \infty$):**
   $$\frac{\langle k^2 \rangle}{\langle k \rangle} > 2, \qquad p_c = \frac{1}{\langle k^2 \rangle / \langle k \rangle - 1}$$
   *Tiny example:* If $\langle k \rangle = 4$ and $\langle k^2 \rangle = 24$, then $\langle k^2 \rangle / \langle k \rangle = 6 > 2$, giving $p_c = 1/(6-1) = 0.20$.
3. **Generating Function Fixed Point:**
   $$G_0(x) = \sum_k P(k) x^k, \quad G_1(x) = \frac{G_0'(x)}{\langle k \rangle}, \quad u = 1 - p + p G_1(u), \quad S = 1 - G_0(u)$$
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
- **What to Look For:** Left panel compares Betweenness vs. Degree vs. Forman attacks on the Power Grid; right panel shows Motter–Lai overload cascades when capacity tolerance $\alpha$ is small even after losing **one** node!

---

## 4. Common Pitfalls & Scientific Guardrails
- **Molloy–Reed Validity:** Strictly valid in uncorrelated, locally tree-like configuration limits ($N \to \infty$). Loops and clustering shift real $p_c$.
- **Power Grid Caveat:** Topological analysis of the power grid graph alone does NOT determine real AC/DC electrical power-flow stability or voltage collapse.

---

## 5. Self-Check Quiz
1. **Why is the average degree of a random neighbor $\langle k_{\text{nn}} \rangle = \langle k^2 \rangle / \langle k \rangle$ always $\ge \langle k \rangle$?**
   <details><summary>Reveal answer</summary>Because $\langle k^2 \rangle / \langle k \rangle = \langle k \rangle + \mathrm{Var}(k)/\langle k \rangle \ge \langle k \rangle$, due to stub-inspection bias toward higher-degree nodes.</details>
2. **Are ALL interdependent two-layer networks guaranteed to suffer discontinuous 1st-order collapse?**
   <details><summary>Reveal answer</summary>No! Parshani, Buldyrev & Havlin (2010) proved that reducing dependency coupling strength $q$ below a critical $q_c$ restores a continuous 2nd-order phase transition.</details>
3. **Why can a single edge failure trigger a blackout even while the static power-grid graph remains 99% connected?**
   <details><summary>Reveal answer</summary>Load redistribution (Motter–Lai) shifts flow onto neighboring lines, pushing them above capacity $C_i = (1+\alpha)L_i(0)$ and causing an overload cascade.</details>
4. **Why does adaptive Betweenness attack often fracture modular infrastructure faster than static Degree attack?**
   <details><summary>Reveal answer</summary>Because modular networks rely on low-degree inter-module bridges rather than high-degree local hubs; Betweenness targets those bridges directly.</details>
