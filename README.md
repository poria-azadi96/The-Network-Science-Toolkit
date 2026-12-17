# The-Network-Science-Toolkit

**Official Computational Companion for the 12-Hour Workshop: *Physics & Science of Complex Networks***  
**Author:** Poria Azadi — Biomolecular Modeling Laboratory, Institute of Biochemistry and Biophysics (IBB), University of Tehran  
**Repository:** [`poria-azadi96/The-Network-Science-Toolkit`](https://github.com/poria-azadi96/The-Network-Science-Toolkit)

> **Self-Study Guides, Visual Gallery & Conceptual Atlases:**
> - **Decision Tree & Method Roles:** [`docs/WHICH_TOOL_WHEN.md`](docs/WHICH_TOOL_WHEN.md)
> - **Generative & Statistical Model Atlas:** [`docs/MODEL_MECHANISMS_ATLAS.md`](docs/MODEL_MECHANISMS_ATLAS.md)
> - **12 Classic Conceptual Traps:** [`docs/CONCEPTUAL_TRAPS.md`](docs/CONCEPTUAL_TRAPS.md)
> - **Visual Study Gallery (48 Figures + 8 Rich `STUDY_GUIDE.md` Files + Toy Lab Results):** [`outputs/README.md`](outputs/README.md)

---

## 3-Minute Quickstart

```bash
git clone https://github.com/poria-azadi96/The-Network-Science-Toolkit.git
cd The-Network-Science-Toolkit
pip install -r requirements.txt
# Or via Conda:
# conda env create -f environment.yml && conda activate network-science-toolkit

# 1. Verify environment & all shared utilities + executable 10-point audit runner:
pytest -v

# 2. Check local dataset mode (or pass --download for full upstream benchmarks):
python datasets/fetch_datasets.py

# 3. Execute all 8 active-learning notebooks & regenerate all 40 figures + study guides:
python run_all_notebooks.py
```

Or run the **Executable 10-Point Audit Card** directly on any NetworkX graph in Python:

```python
import networkx as nx
from shared_utils import audit_runner

g = nx.watts_strogatz_graph(120, 6, 0.12, seed=42)
checks = audit_runner.run_full_audit_card(g, name="MyResearchGraph", seed=42)
print(audit_runner.audit_to_dataframe(checks).to_string(index=False))
```

---

## Classroom Subsamples vs. Full Benchmarks (`datasets/`)

> **Important Note on Dataset Sizes:** By default, the bundled CSVs under `datasets/` (`power_grid`, `yeast_ppi`, `arxiv`, `sociopatterns`) are **`compact_classroom_subsample`** snapshots designed so all 8 notebooks run 100% offline in ~60 seconds.  
> - Because subsamples contain fewer nodes (e.g., `power_grid` $N=486, E=660$ vs. full Watts–Strogatz $N=4,941, E=6,594$; `arxiv` $N=220$ vs. multi-thousand citation snapshots), extreme-tail statistical tests such as **Vuong's likelihood-ratio test** carry lower statistical power than full-scale benchmarks—check `metadata.json` (`dataset_mode`) at the top of each notebook.  
> - Run `python datasets/fetch_datasets.py --download` to fetch full upstream archives when available.

---

## 8-Module Syllabus & Colab Links

Every notebook starts with a **30-second Problem / Input $\to$ Hidden $\to$ Output map**, a **Hand-Verifiable Toy Lab (4–24 nodes)**, **Predict-Before-You-Run** prompts, **Parameter Sandboxes (`TRY CHANGING THESE PARAMETERS`)**, an **Executable Audit Card**, and **Mini-Exercises**.

| Mod | Notebook & Open in Colab | Core Question | Toughest Concept Decoded | Dataset | Study Guide | Audit Items |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| **01** | [`Module_01_Foundations_Spectrum.ipynb`](notebooks/Module_01_Foundations_Spectrum.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/poria-azadi96/The-Network-Science-Toolkit/blob/main/notebooks/Module_01_Foundations_Spectrum.ipynb) | When do raw degree and Closeness lie about node criticality? | Disconnected Closeness breakdown vs. Harmonic + $v_0^2$ Hub Localization | `power_grid` | [`STUDY_GUIDE.md`](outputs/module_01/STUDY_GUIDE.md) | 1, 2, 3, 10 |
| **02** | [`Module_02_NullModels_Communities.ipynb`](notebooks/Module_02_NullModels_Communities.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/poria-azadi96/The-Network-Science-Toolkit/blob/main/notebooks/Module_02_NullModels_Communities.ipynb) | How do we separate real modules from random noise & resolution bias? | Two-term MDL ($\text{Data} + \text{Model}$), Resolution Limit & non-assortative blocks | `yeast_ppi` + Synthetic SBM | [`STUDY_GUIDE.md`](outputs/module_02/STUDY_GUIDE.md) | 5, 6 |
| **03** | [`Module_03_ModelAtlas_ScaleFreeAudit.ipynb`](notebooks/Module_03_ModelAtlas_ScaleFreeAudit.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/poria-azadi96/The-Network-Science-Toolkit/blob/main/notebooks/Module_03_ModelAtlas_ScaleFreeAudit.ipynb) | Does a heavy degree tail survive rigorous statistical courtroom auditing? | OLS log-log binning bias, CSN MLE + Vuong test, & **GGM vs. GNM** | `arxiv` + Model Atlas | [`STUDY_GUIDE.md`](outputs/module_03/STUDY_GUIDE.md) | 4, 8 |
| **04** | [`Module_04_Topology_vs_Geometry_Ricci.ipynb`](notebooks/Module_04_Topology_vs_Geometry_Ricci.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/poria-azadi96/The-Network-Science-Toolkit/blob/main/notebooks/Module_04_Topology_vs_Geometry_Ricci.ipynb) | Why does hyperbolic geometry unify hubs + triangles and route without maps? | $\mathbb{H}^2$ tree room, explicit $W_1$ Ollivier-Ricci, & Forman hub-leaf false alarm | `yeast_ppi` + `power_grid` | [`STUDY_GUIDE.md`](outputs/module_04/STUDY_GUIDE.md) | 9 |
| **05** | [`Module_05_Percolation_Interdependent.ipynb`](notebooks/Module_05_Percolation_Interdependent.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/poria-azadi96/The-Network-Science-Toolkit/blob/main/notebooks/Module_05_Percolation_Interdependent.ipynb) | When does infrastructure collapse smoothly vs. snap discontinuously? | Excess-degree stub bias, $G_0/G_1$ cobweb, & coupling $q$ transition order | `power_grid` + Coupled ER | [`STUDY_GUIDE.md`](outputs/module_05/STUDY_GUIDE.md) | 7, 9 |
| **06** | [`Module_06_MeanField_Spreading_Contagion.ipynb`](notebooks/Module_06_MeanField_Spreading_Contagion.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/poria-azadi96/The-Network-Science-Toolkit/blob/main/notebooks/Module_06_MeanField_Spreading_Contagion.ipynb) | When do shortcuts accelerate spreading vs. kill social reinforcement? | SIS ($\lambda_c$) vs. SIR ($T_c$), QMF localization, & Centola wide bridges | `sociopatterns` + BA/WS | [`STUDY_GUIDE.md`](outputs/module_06/STUDY_GUIDE.md) | 7, 10 |
| **07** | [`Module_07_Kuramoto_ControlParadox.ipynb`](notebooks/Module_07_Kuramoto_ControlParadox.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/poria-azadi96/The-Network-Science-Toolkit/blob/main/notebooks/Module_07_Kuramoto_ControlParadox.ipynb) | Why does structural matching disagree with practical control energy? | MSF scope limit ($\lambda_N/\lambda_2$) & **3-Layer Control Paradox** (Liu/Cowan/$W_c$) | `power_grid` subnetwork | [`STUDY_GUIDE.md`](outputs/module_07/STUDY_GUIDE.md) | 9, 10 |
| **08** | [`Module_08_Temporal_HigherOrder_Audit.ipynb`](notebooks/Module_08_Temporal_HigherOrder_Audit.ipynb)<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/poria-azadi96/The-Network-Science-Toolkit/blob/main/notebooks/Module_08_Temporal_HigherOrder_Audit.ipynb) | How do static aggregation, projections, and raw correlations fake structure? | Causal timestamp paths, Hypergraph downward closure, & GGM vs. $\tau$-thresholding | `sociopatterns` + `arxiv` | [`STUDY_GUIDE.md`](outputs/module_08/STUDY_GUIDE.md) | 1–10 |

---

## Discipline Reading Paths

- **Biology & Biophysics Track:** Start with `docs/CONCEPTUAL_TRAPS.md` $\to$ **Module 02** (Yeast PPI null models & DC-SBM) $\to$ **Module 03** (biological **GNM** springs vs. statistical **GGM** gene/protein inference) $\to$ **Module 04** (Ricci bottlenecks) $\to$ **Module 08** (group hypergraphs & noise-filtering GGM).
- **Statistical Physics Track:** **Module 01** (Laplacian diffusion) $\to$ **Module 05** ($G_0/G_1$ percolation & 1st- vs. 2nd-order interdependent phase transitions) $\to$ **Module 06** (HMF/QMF/Non-Backtracking SIS vs. SIR) $\to$ **Module 07** (Kuramoto explosive sync & MSF limits).
- **Computer Science & Data Science Track:** `docs/WHICH_TOOL_WHEN.md` $\to$ **Module 01** (PageRank, sampling bias) $\to$ **Module 02** (Louvain/Leiden pitfalls & MDL) $\to$ **Module 03** (CSN + Vuong scale-free audit) $\to$ **Module 04** ($\mathbb{H}^2$ map-free greedy routing) $\to$ **Module 08** (temporal causality & AUROC/AUPRC link prediction).

---

## Architecture

```text
The-Network-Science-Toolkit/
├── docs/                         # Cross-module reference guides & conceptual atlases
│   ├── WHICH_TOOL_WHEN.md        # Decision tree, role badges & statistical vs. generative models
│   ├── MODEL_MECHANISMS_ATLAS.md # Complete 19-model table (rules, intuition & caveats)
│   └── CONCEPTUAL_TRAPS.md       # 12 workshop fallacies with concrete numeric fixes
├── datasets/
│   ├── fetch_datasets.py         # Reproducible loaders + classroom subsamples & --download CLI
│   ├── synthetic_benchmarks.py   # Equal-(N, E) generative models & planted SBM benchmarks
│   ├── power_grid/               # US Western Power Grid subset/cache
│   ├── yeast_ppi/                # Curated Yeast PPI interaction network + functional labels
│   ├── arxiv/                    # Directed citation & hypergraph co-authorship subset
│   └── sociopatterns/            # Temporal contact stream (u, v, t)
├── shared_utils/                 # Modular, type-hinted scientific library
│   ├── audit_runner.py           # Executable 10-Point Audit Card (PASS / WARN / FAIL)
│   ├── study_guides.py           # Self-study guide & summary report generators
│   ├── plotting_style.py         # Projector-ready Matplotlib palette & exporters
│   ├── representation_spectral.py
│   ├── null_models_communities.py
│   ├── generative_atlas_powerlaw.py
│   ├── geometry_curvature.py
│   ├── percolation_cascades.py
│   ├── meanfield_spreading.py
│   ├── sync_control.py
│   └── temporal_higherorder_audit.py
├── notebooks/                    # 8 executed active-learning notebooks (Modules 01–08)
├── outputs/                      # 48 PNG figures, Toy Lab results, CSVs, audit cards & STUDY_GUIDE.md files
│   ├── README.md                 # Visual Study Gallery embedding all 48 figures
│   └── module_01/ ... module_08/ # fig00..fig05 (.png), toy_lab_results.md, audit_card.csv, STUDY_GUIDE.md, summary_report.md, summary_metrics.csv
├── audit/                        # 10-Point Network Audit Checklist & Live Paper Worksheet
├── tests/                        # Automated unit tests (pytest)
└── run_all_notebooks.py          # One-command batch execution & output regeneration
```

---

## Dataset Citations & Scientific Caveats

1. **US Western Power Grid** (Watts & Strogatz, *Nature* 1998): *Caveat:* Topological connectivity, betweenness, or Ricci curvature on this graph does **not** determine real AC/DC electrical power-flow stability or voltage collapse.
2. **Yeast PPI** (Curated protein–protein interaction benchmark): *Caveat:* Functional annotations (complexes / GO categories) represent external validation evidence, **not** absolute ground truth, and remain subject to experimental assay bias.
3. **arXiv Citations & Co-Authorship**: *Caveat:* Finite observation windows truncate citation tails; bipartite/hypergraph co-authorship loses group-level distinctions when projected into pairwise cliques.
4. **SocioPatterns Temporal Contacts**: *Caveat:* Static aggregation invents impossible non-causal paths; burstiness and observation duration shape epidemic lead times.
