# Module 8 Toy Lab & Sandbox Results

## 1. 4-Node Temporal Contact Sequence (`0=A, 1=B, 2=C, 3=D`)
```text
 u  v  t
 1  2  1
 2  3  2
 0  1  4
```
- **From source `0 (A)`:** `static_reachable=4` vs. `temporal_reachable=2` -> `2` impossible static paths (`0->2, 0->3`).

## 2. Filled 2-Simplex vs. Hypergraph Downward Closure
- **Filled 2-Simplex:** `{'n_hyperedges': 4, 'n_higher_order': 1, 'satisfies_downward_closure': True, 'missing_subfaces_count': 0, 'projected_pairwise_edges': 3, 'projected_triangles': 1}`
- **Missing Sub-Face Hypergraph:** `{'n_hyperedges': 2, 'n_higher_order': 1, 'satisfies_downward_closure': False, 'missing_subfaces_count': 2, 'projected_pairwise_edges': 3, 'projected_triangles': 1}`

## 3. Experiment Sandbox Output
- **Noise Threshold Probe (`n=180`, `tau=0.14`):** Pearson fake edges=`12` (`C=0.00`) vs. GGM=`0`.
