# Module 4 Toy Lab & Sandbox Results

## 1. Explicit Ollivier-Ricci $W_1$ Cost on Tiny Motifs
```text
          Motif    W1  kappa_OR
Clique K4 (0,1) 0.333     0.667
Square C4 (0,1) 1.000     0.000
   Bridge (2,3) 1.667    -0.667
```

## 2. Hand-Verifiable Forman Hub-Leaf Trap vs. True Cut Bridge
- **Star Hub-Leaf `(k_u=20, k_v=1)`:** `F = 4 - 20 - 1 = -17.0` (extreme false alarm; removing a leaf gives `Delta S = 0`).
- **Barbell Bridge `(2,3)` (`k_u=3, k_v=3`, 0 triangles):** `F = -2.0`, `F_aug = -2.0` (true cut disconnecting 3 vs. 3).

## 3. Experiment Sandbox Output
- **Hyperbolic Temperature Probe (`T=0.35`):** `C=0.580`, Greedy Success=`100.0%`, Stretch=`1.04`.
