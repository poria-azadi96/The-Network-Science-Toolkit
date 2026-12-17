# The-Network-Science-Toolkit

**Official Computational Companion for the 12-Hour Workshop: *Physics & Science of Complex Networks***  
**Author:** Poria Azadi — Biomolecular Modeling Laboratory, Institute of Biochemistry and Biophysics (IBB), University of Tehran  
**Repository:** `poria-azadi96/The-Network-Science-Toolkit`

> **Visual Study Gallery & Self-Study Guides:** Browse all **40 pre-rendered high-resolution figures** in [`outputs/README.md`](outputs/README.md), or open each module's dedicated [`STUDY_GUIDE.md`](outputs/module_01/STUDY_GUIDE.md) directly inside `outputs/module_01/` through `outputs/module_08/`.

## Architecture

```text
The-Network-Science-Toolkit/
├── datasets/
│   ├── fetch_datasets.py         # Reproducible dataset loaders + offline verified fallbacks
│   ├── synthetic_benchmarks.py   # Equal-(N, E) generative models & planted SBM benchmarks
│   ├── power_grid/               # US Western Power Grid subset/cache
│   ├── yeast_ppi/                # Curated Yeast PPI interaction network + functional labels
│   ├── arxiv/                    # Directed citation & hypergraph co-authorship subset
│   └── sociopatterns/            # Temporal contact stream (u, v, t)
├── shared_utils/                 # Modular, type-hinted scientific library
│   ├── plotting_style.py         # Projector-ready Matplotlib palette & STUDY_GUIDE exporters
│   ├── representation_spectral.py
│   ├── null_models_communities.py
│   ├── generative_atlas_powerlaw.py
│   ├── geometry_curvature.py
│   ├── percolation_cascades.py
│   ├── meanfield_spreading.py
│   ├── sync_control.py
│   └── temporal_higherorder_audit.py
├── notebooks/                    # 8 executed research notebooks (Modules 01–08)
├── outputs/                      # 40 pre-rendered PNG figures, CSVs & self-study guides
│   ├── README.md                 # Visual Study Gallery embedding all 40 figures
│   └── module_01/ ... module_08/ # fig01..fig05 (.png), STUDY_GUIDE.md, summary_report.md, summary_metrics.csv
├── audit/                        # 10-Point Network Audit Checklist & Live Paper Worksheet
├── tests/                        # Automated unit tests (pytest)
└── run_all_notebooks.py          # One-command batch execution & output regeneration
```

## Installation

```bash
pip install -r requirements.txt
# or via conda:
conda env create -f environment.yml && conda activate network-science-toolkit
```

## Workshop Modules & Study Guides

| Module | Topic | Notebook | Study Guide & Figures |
| :--- | :--- | :--- | :--- |
| **01** | Representation, Spectrum & Centrality Paradoxes | [`Module_01_Foundations_Spectrum.ipynb`](notebooks/Module_01_Foundations_Spectrum.ipynb) | [`STUDY_GUIDE.md`](outputs/module_01/STUDY_GUIDE.md) |
| **02** | Null Models, Modularity Traps & DC-SBM Inference | [`Module_02_NullModels_Communities.ipynb`](notebooks/Module_02_NullModels_Communities.ipynb) | [`STUDY_GUIDE.md`](outputs/module_02/STUDY_GUIDE.md) |
| **03** | Atlas of Network Models & The Scale-Free Courtroom | [`Module_03_ModelAtlas_ScaleFreeAudit.ipynb`](notebooks/Module_03_ModelAtlas_ScaleFreeAudit.ipynb) | [`STUDY_GUIDE.md`](outputs/module_03/STUDY_GUIDE.md) |
| **04** | Hyperbolic Geometry & Discrete Ricci Curvature | [`Module_04_Topology_vs_Geometry_Ricci.ipynb`](notebooks/Module_04_Topology_vs_Geometry_Ricci.ipynb) | [`STUDY_GUIDE.md`](outputs/module_04/STUDY_GUIDE.md) |
| **05** | Percolation, Generating Functions & Interdependent Cascades | [`Module_05_Percolation_Interdependent.ipynb`](notebooks/Module_05_Percolation_Interdependent.ipynb) | [`STUDY_GUIDE.md`](outputs/module_05/STUDY_GUIDE.md) |
| **06** | Mean-Field Hierarchy, SIS/SIR & Complex Contagion | [`Module_06_MeanField_Spreading_Contagion.ipynb`](notebooks/Module_06_MeanField_Spreading_Contagion.ipynb) | [`STUDY_GUIDE.md`](outputs/module_06/STUDY_GUIDE.md) |
| **07** | Collective Synchronization & The 3-Layer Control Paradox | [`Module_07_Kuramoto_ControlParadox.ipynb`](notebooks/Module_07_Kuramoto_ControlParadox.ipynb) | [`STUDY_GUIDE.md`](outputs/module_07/STUDY_GUIDE.md) |
| **08** | Temporal, Multilayer, Higher-Order & Correlation Audit | [`Module_08_Temporal_HigherOrder_Audit.ipynb`](notebooks/Module_08_Temporal_HigherOrder_Audit.ipynb) | [`STUDY_GUIDE.md`](outputs/module_08/STUDY_GUIDE.md) |

## Dataset Citations & Scientific Caveats

1. **US Western Power Grid** (Watts & Strogatz, *Nature* 1998): *Caveat:* Topological connectivity, betweenness, or Ricci curvature on this graph does **not** determine real AC/DC electrical power-flow stability or voltage collapse.
2. **Yeast PPI** (Curated protein–protein interaction benchmark): *Caveat:* Functional annotations (complexes / GO categories) represent external validation evidence, **not** absolute ground truth, and remain subject to experimental assay bias.
3. **arXiv Citations & Co-Authorship**: *Caveat:* Finite observation windows truncate citation tails; bipartite/hypergraph co-authorship loses group-level distinctions when projected into pairwise cliques.
4. **SocioPatterns Temporal Contacts**: *Caveat:* Static aggregation invents impossible non-causal paths; burstiness and observation duration shape epidemic lead times.

## Running Tests & Regenerating Outputs

```bash
pytest -v
python run_all_notebooks.py
```
