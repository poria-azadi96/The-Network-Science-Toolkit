# Module 2 Toy Lab & Sandbox Results

## 1. Two-Term MDL Decomposition (24-Node ER Noise vs. Planted 2-Block)
```text
                    Graph  K  Data_Nats  Model_Penalty_Nats  Total_Sigma
      ER_Noise (True K=1)  1      147.1                 3.2        150.3
      ER_Noise (True K=1)  2      147.0                30.3        177.3
      ER_Noise (True K=1)  3      146.6                51.3        197.9
Planted_2Block (True K=2)  1      244.1                 3.2        247.3
Planted_2Block (True K=2)  2      198.5                31.4        229.9
Planted_2Block (True K=2)  3      226.2                54.0        280.2
```

## 2. Experiment Sandbox Output
- **Probe (`gamma=1.4`, `swaps=6.0xE`):** Louvain `K=6`, `Q=0.522`; Maslov–Sneppen clustering `0.047` vs. observed `0.113`.
