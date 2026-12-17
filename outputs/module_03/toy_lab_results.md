# Module 3 Toy Lab & Sandbox Results

## 1. 3-Node Markov Chain (GGM) vs. 4-Residue Spring (GNM)
- **Pearson indirect correlation `corr(X, Z)`:** `0.640` (false indirect triangle)
- **GGM precision `Theta[X, Z]`:** `-0.023` (direct link eliminated)
- **GNM 4-residue Kirchhoff diagonal degrees:** `[1, 2, 2, 1]`

## 2. Step-by-Step CSN MLE & Vuong Test on Synthetic Log-Normal Tail
- **Tail support (`xmin=5`):** `n_tail=159`, manual `alpha_hat=2.403`
- **Vuong vs. Log-Normal:** `R=17.75` (`p=0.034`, rejects strict Power-Law in favor of Log-Normal)

## 3. Experiment Sandbox Output
- **Binning/Cutoff Probe (`n_bins=20`, `xmin=4`):** `alpha_OLS=1.31` vs. forced MLE `alpha=1.86` (KS-optimal `xmin=3`, `alpha=1.85`).
