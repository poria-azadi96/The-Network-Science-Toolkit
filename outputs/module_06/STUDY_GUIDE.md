# Module 6 Study Guide: Spreading Dynamics & Complex Contagion

### 1. Random Walk Mixing & Spectral Gap
![Random Walks](fig01_random_walk_mixing_and_stationary.png)
- **Key Visual Insight:** $\pi_i = k_i/(2E)$ holds exactly on undirected graphs; BA's large spectral gap mixes exponentially faster than a 1D lattice.

### 2. SIS vs. SIR Threshold Hierarchy
![SIS vs SIR](fig02_epidemic_thresholds_sis_vs_sir.png)
- **Key Visual Insight:** Strictly separate rate ratio $\lambda = \beta/\mu$ (SIS) from bond transmissibility $T$ (SIR). Notice how Non-Backtracking ($T_c=0.116$) corrects finite-tree SIR overestimates.

### 3. Centola's Complex Contagion Reversal
![Complex Contagion](fig03_centola_simple_vs_complex_contagion.png)
- **Self-Check Question:** *"Why did randomizing links help simple flu spreading yet completely stall behavior adoption ($\theta=2$)?"*

### 4. Bounded Confidence Opinion Fragmentation
![Opinion Dynamics](fig04_opinion_dynamics_bounded_confidence.png)
- **Key Visual Insight:** Narrow tolerance ($\varepsilon=0.14$) locks nodes into polarized echo chambers; wide tolerance ($\varepsilon=0.45$) merges them into consensus.

### 5. Hub Localization Trap & SocioPatterns Friendship Sensor
![Localization & Sensor](fig05_hub_localization_and_friendship_sensor.png)
- **Key Visual Insight:** QMF predicts an unrealistically low threshold when the principal eigenvector localizes on one star hub. Conversely, excess-degree bias turns friends into an early-warning outbreak sensor (-0.03 steps ahead).
