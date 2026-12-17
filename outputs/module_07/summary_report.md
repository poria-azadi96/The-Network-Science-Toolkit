# Module 7 Summary Report & Audit Verdict

- **Power Grid Subnetwork MSF Eigenratio:** $\lambda_N / \lambda_2 = 170.10$ (applicable strictly to bounded Type-II MSF regimes).
- **3-Layer Control Paradox (Directed SF, N=40):**
  - Layer 1 (Liu 2011, no self-dynamics): $N_D = 29$ (drivers avoid hubs: mean degree $1.5$ vs. network $2.8$).
  - Layer 2 (Cowan 2012, with self-dynamics $A_{ii} \neq 0$): $N_D = 7$.
  - Layer 3 (Controllability Gramian $W_c(T)$): 1-actuator energy $E_{\min} = 1.99e+18$ drops to $1.49e+00$ at $M=25$.
- **Plain-English Verdict:** Structural controllability via Maximum Matching is NOT practical controllability; always inspect nodal self-dynamics and Gramian energy $E_{\min}$.

### Module 7 Executable Audit Card

| Check | Status | Metric | Interpretation |
| :--- | :---: | :--- | :--- |
| 1-2. Representation & Connectivity | **PASS** | `N=60, E=74, components=1` | Single connected component; still pair Degree with Betweenness/articulation points to catch low-k bridges. |
