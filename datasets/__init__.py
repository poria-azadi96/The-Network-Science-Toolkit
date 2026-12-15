"""Dataset loaders and synthetic network benchmark generators."""
from .fetch_datasets import (
    ensure_all_datasets,
    load_arxiv,
    load_power_grid,
    load_sociopatterns,
    load_yeast_ppi,
)
from .synthetic_benchmarks import (
    generate_bipartite_benchmark,
    generate_core_periphery_sbm,
    generate_equal_ne_family,
    generate_planted_assortative_sbm,
)

__all__ = [
    "ensure_all_datasets",
    "load_power_grid",
    "load_yeast_ppi",
    "load_arxiv",
    "load_sociopatterns",
    "generate_equal_ne_family",
    "generate_planted_assortative_sbm",
    "generate_core_periphery_sbm",
    "generate_bipartite_benchmark",
]
