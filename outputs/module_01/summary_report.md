# Module 1 Summary Report & Audit Verdict

- **Dataset Mode:** Compact Classroom Subsample (`power_grid`: $N=486, E=660$; full Watts–Strogatz benchmark is $N=4,941, E=6,594$).
- **Spectral Connectivity:** Algebraic connectivity $\lambda_2 = 0.00085$ (very small, reflecting sparse regional coupling across 64 articulation substations).
- **Walks vs. Paths Proof:** On $P_4$, $(A^3)_{0,1} = 2$ (backtracking walks $0\to1\to0\to1$ + $0\to1\to2\to1$ are counted).
- **Bridge Paradox:** Degree-2 bridge node 16 reaches Betweenness $= 0.5333$, outranking degree-7 clique hubs (BC $= 0.0000$).
- **Plain-English Verdict:** Raw degree counts and naive Closeness miss structural bottlenecks; pair Harmonic Centrality, Betweenness, and Laplacian $\lambda_2$—and never infer electrical AC/DC grid stability from topology alone.

### Module 1 Executable Audit Card

| Check | Status | Metric | Interpretation |
| :--- | :---: | :--- | :--- |
| 1-2. Representation & Connectivity | **PASS** | `N=486, E=660, components=1` | Single connected component; still pair Degree with Betweenness/articulation points to catch low-k bridges. |
| 3. Sampling Stability | **PASS** | `<k>=2.72, node_sub=1.84, snowball=2.67` | Snowball crawling biases degree upward relative to true <k>; verify metric stability under missingness. |
