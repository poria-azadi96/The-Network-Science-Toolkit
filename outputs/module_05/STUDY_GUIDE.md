# Module 5 Study Guide: Percolation, Generating Functions & Cascades

### 1. Visual Percolation Phase Transition
![Percolation Snapshots](fig01_percolation_visual_snapshots.png)
- **Key Visual Insight:** Show students how clusters remain tiny at $p=0.12$, coalesce at $p=0.25$, and form a macroscopic crimson backbone at $p=0.65$.

### 2. Generating Functions & Molloy–Reed Criterion
![Generating Functions](fig02_generating_functions_and_molloy_reed.png)
- **Key Visual Insight:** The fixed point $u=1-p+pG_1(u)$ moves away from $u=1$ precisely when $p > p_c = 1/(\langle k^2\rangle/\langle k\rangle - 1)$.

### 3. Robust-Yet-Fragile Paradox
![Robust Yet Fragile](fig03_robust_yet_fragile_ba_vs_er.png)
- **Self-Check Question:** *"Why does BA tolerate 40% random node loss yet collapse at ~15% targeted hub attack, whereas ER treats both similarly?"*

### 4. Interdependent Cascades & Coupling Strength $q$
![Interdependent Coupling](fig04_interdependent_cascade_coupling_q.png)
- **Key Visual Insight:** Panel A traces the bounce-back cascade step by step; Panel B proves Parshani et al. (2010): lowering $q$ restores continuous 2nd-order transitions!

### 5. Power Grid Attacks & Load Overload Cascades
![Power Grid & Load](fig05_powergrid_attacks_and_load_cascade.png)
- **Scientific Guardrail:** Topological analysis of the power grid graph alone does NOT determine real AC/DC electrical power-flow stability or voltage collapse.
