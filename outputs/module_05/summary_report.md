# Module 5 Summary Report & Audit Verdict

- **Dataset Mode:** Compact Classroom Subsample (`power_grid`: $N=486, E=660$; full Watts–Strogatz grid is $N=4,941, E=6,594$).
- **Molloy–Reed Tree Limit:** BA $\langle k^2 \rangle / \langle k \rangle = 12.45$ ($p_c \approx 0.09$) vs. ER $6.90$ ($p_c \approx 0.17$).
- **Power Grid Attack Gap (15% Removed):** Betweenness attack drops $S$ to $0.169$ vs. Random failure $0.516$.
- **Plain-English Verdict:** Heavy tails resist random failure yet shatter under hub attacks; interdependent cascades shift from 1st-order collapse back to continuous 2nd-order when coupling $q$ is lowered; topology alone never predicts electrical blackouts.

### Module 5 Executable Audit Card

| Check | Status | Metric | Interpretation |
| :--- | :---: | :--- | :--- |
| 1-2. Representation & Connectivity | **PASS** | `N=486, E=660, components=1` | Single connected component; still pair Degree with Betweenness/articulation points to catch low-k bridges. |
| 3. Sampling Stability | **PASS** | `<k>=2.72, node_sub=2.23, snowball=2.70` | Snowball crawling biases degree upward relative to true <k>; verify metric stability under missingness. |
