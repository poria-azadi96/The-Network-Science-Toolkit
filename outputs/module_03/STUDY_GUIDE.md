# Module 3 Study Guide: Model Atlas & The Scale-Free Courtroom

### 1. Visual Equal-(N, E) Atlas Across 6 Network Families
![Equal-NE Atlas](fig01_equal_ne_visual_topologies.png)
- **Key Visual Insight:** Same $N$ and $E$, wildly different geometry! Point out how Watts–Strogatz preserves Lattice clustering while shrinking path length, and RGG clusters spatially.

### 2. Watts–Strogatz Small-World Window
![WS Phase Window](fig02_small_world_ws_phase_window.png)
- **Key Visual Insight:** Notice the shaded Emerald window around $p \approx 0.01$: global path length drops by >60% while local clustering stays nearly intact.

### 3. The Scale-Free Courtroom on arXiv Citations
![Scale-Free Courtroom](fig03_arxiv_scale_free_courtroom.png)
- **Key Visual Insight:** Always plot the **CCDF** (never binned PDF) and pick $k_{\min}=3$ via minimum KS distance, then test Log-Normal/Weibull via Vuong ($R=28.54$).
- **Self-Check Question:** *"If $p_{\mathrm{KS}} = 0.97 > 0.10$, does that prove a power law is the ONLY valid fit?"* (No—you must check Vuong against competing tails!)

### 4. Why OLS on Log-Log Histograms Fails
![OLS Disaster](fig04_ols_disaster_vs_mle_accuracy.png)
- **Key Visual Insight:** Show students how simply changing linear bin count shifts $\alpha_{\mathrm{OLS}}$ wildly around the true CSN MLE ($\hat{\alpha}=1.85$).

### 5. Mechanism Non-Identifiability & GGM vs. GNM
![Mechanism & GGM vs GNM](fig05_mechanism_nonidentifiability_and_ggm_vs_gnm.png)
- **Key Visual Insight:** Three completely distinct generative rules produce visually indistinguishable heavy tails. Never confuse **GGM** (statistical precision matrix) with **GNM** (elastic protein dynamics).
