# Module 7 Study Guide: Synchronization & The 3-Layer Control Paradox

### 1. Kuramoto Phasor Circle & Collective Rhythm
![Kuramoto Phasors](fig01_kuramoto_phasor_circle_and_dynamics.png)
- **Key Visual Insight:** Show the crimson mean-field arrow growing from near-zero at $K=0.15$ to aligned locking at $K=2.50$. Distinguish **frequency sync** from **phase sync**.

### 2. Explosive Synchronization & MSF Eigenratio Limits
![Explosive & MSF](fig02_standard_vs_explosive_synchronization.png)
- **Key Visual Insight:** Correlating $\omega_i \propto k_i$ creates an abrupt first-order jump. Remind students: $\lambda_N/\lambda_2$ applies **only** to bounded Type-II MSF regimes!

### 3. Control Layer 1 (Liu 2011) vs. Layer 2 (Cowan 2012)
![Liu vs Cowan](fig03_layer1_vs_layer2_matching_and_selfloops.png)
- **Self-Check Question:** *"Why do Liu's driver nodes avoid hubs—and why does adding simple nodal decay self-loops collapse $N_D$ from 29 down to 7?"*

### 4. Control Layer 3: Practical Controllability Gramian $W_c(T)$
![Gramian Energy](fig04_layer3_gramian_energy_and_horizon.png)
- **Key Visual Insight:** With $M=1$ actuator, Kalman rank says "controllable", yet $E_{\min} \approx 2.0e+18$—physically impossible!

### 5. Emergent Sync vs. External Control Synthesis
![Sync vs Control](fig05_sync_vs_control_synthesis_dashboard.png)
- **Key Visual Insight:** Degree heterogeneity widens both $\lambda_N/\lambda_2$ and Gramian ill-conditioning.
