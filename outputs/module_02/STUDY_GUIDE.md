# Module 2 Study Guide: Null Models & The Community Detection Trap

### 1. Null Model Anatomy: ER vs. Maslov–Sneppen
![Null Models](fig01_null_models_visual_comparison.png)
- **Key Visual Insight:** ER destroys hubs, whereas Maslov–Sneppen preserves exact node degrees while randomizing higher-order triangles ($C$ drops sharply).

### 2. Yeast PPI Motif Z-Score & Community Validation
![Yeast PPI Audit](fig02_yeast_ppi_motif_zscore_and_partitions.png)
- **Key Visual Insight:** Triangle count (381) sits $Z=21.6$ standard deviations above degree-preserving null. Compare Louvain vs. DC-SBM NMI (0.95 vs. 0.97) against external GO/complex labels.
- **Self-Check Question:** *"Why should we never call Yeast functional complexes 'absolute ground truth'?"*

### 3. Resolution Sensitivity & Degeneracy Plateau
![Resolution Landscape](fig03_resolution_and_degeneracy_landscape.png)
- **Key Visual Insight:** Changing $\gamma$ changes $K$ continuously; even at fixed $\gamma$, different random seeds give distinct partitions (seed NMI $< 1$).

### 4. Resolution Limit on a Ring of 32 Cliques
![Resolution Limit](fig04_resolution_limit_ring_of_cliques.png)
- **Key Visual Insight:** Visually inspect the crimson merged clique pairs ($K=14$ instead of $32$)! Notice how standard Modularity ($\gamma=1$) merges neighboring cliques when $k_c < \sqrt{2E}$.

### 5. Non-Assortative Blocks & Rejecting Pure Noise via MDL
![Non-Assortative & MDL](fig05_nonassortative_blocks_and_mdl_audit.png)
- **Key Visual Insight:** Modularity $Q$ assumes diagonal assortative blocks and hallucinates 10 clusters ($Q=0.36$) inside pure ER randomness. DC-SBM + MDL selects $K=1$ on ER noise and recovers Core–Periphery structure.
