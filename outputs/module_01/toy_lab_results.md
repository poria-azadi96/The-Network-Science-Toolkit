# Module 1 Toy Lab & Sandbox Results

## 1. 6-Node Disconnected Graph (Closeness Breakdown vs. Harmonic Survival)
```text
 Node       Component  Degree  NX_Closeness  Harmonic_H
    0 Comp A (size 4)       2          0.45         2.5
    1 Comp A (size 4)       2          0.45         2.5
    2 Comp A (size 4)       3          0.60         3.0
    3 Comp A (size 4)       1          0.36         2.0
    4 Comp B (size 2)       1          0.20         1.0
    5 Comp B (size 2)       1          0.20         1.0
```
- **Laplacian eigenvalues:** `[0.0, 0.0, 1.0, 2.0, 3.0, 4.0]` (exact multiplicity of `0` = `2` components).

## 2. 9-Node Double-K4 Bridge Paradox
- **Bridge node 8 (`k=2`):** Betweenness = `0.5714`
- **Clique hub 0 (`k=4`):** Betweenness = `0.5357`

## 3. Experiment Sandbox Output
- **Sampling Probe (`snowball`, frac=0.35):** Observed `N=170`, `<k>=2.58` (full `2.72`), `C=0.059`.
