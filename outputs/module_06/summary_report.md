# Module 6 Summary Report & Audit Verdict

- **Epidemic Thresholds (BA, N=160):** HMF SIS $\lambda_c^{\mathrm{SIS}}=0.085$, QMF SIS $\lambda_c^{\mathrm{QMF}}=0.094$, Percolation SIR $T_c^{\mathrm{SIR}}=0.093$, Non-Backtracking SIR $T_c^{\mathrm{NB}}=0.116$.
- **Hub Localization Breakdown:** Star+Ring IPR $= 0.197$ vs. 4-Regular IPR $= 0.016$.
- **SocioPatterns Sensor (Subsample 1638 events):** Friend-nominated cohort mean degree $= 20.4$ vs. random $= 20.1$ (early-warning lead $= -0.03$ steps).
- **Plain-English Verdict:** Never mix rate ratio $\lambda=\beta/\mu$ with transmissibility $T$; always check QMF for hub localization (IPR) and benchmark analytical thresholds against Monte Carlo.

### Module 6 Executable Audit Card

| Check | Status | Metric | Interpretation |
| :--- | :---: | :--- | :--- |
| 1-2. Representation & Connectivity | **PASS** | `N=100, E=1008, components=1` | Single connected component; still pair Degree with Betweenness/articulation points to catch low-k bridges. |
