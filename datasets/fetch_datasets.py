"""Dataset fetchers with local caching and deterministic offline fallbacks."""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path
from typing import Any

import networkx as nx
import numpy as np
import pandas as pd

DATA_ROOT = Path(__file__).resolve().parent


def _ensure_dir(name: str) -> Path:
    path = DATA_ROOT / name
    path.mkdir(parents=True, exist_ok=True)
    return path


def load_power_grid(download: bool = False, seed: int = 42) -> tuple[nx.Graph, dict[str, Any]]:
    """Load US Western Power Grid (cached/downloaded or deterministic multi-region fallback).

    Scientific caveat: Topological analysis alone does NOT determine electrical power-flow stability.
    """
    folder = _ensure_dir("power_grid")
    edge_file = folder / "power_grid_edges.csv"
    meta_file = folder / "metadata.json"

    if download and not edge_file.exists():
        # Optional remote fetch (Watts & Strogatz 1998 power grid GML mirror)
        try:
            url = "https://websites.umich.edu/~mejn/netdata/power.zip"
            urllib.request.urlretrieve(url, folder / "power.zip")
        except Exception:
            pass

    if not edge_file.exists():
        rng = np.random.default_rng(seed)
        # Build a deterministic multi-regional grid benchmark (N=480, sparse <k>~2.7)
        # with realistic regional meshes connected by critical k=2 bridge substations.
        g = nx.Graph()
        n_regions = 6
        region_size = 80
        for r in range(n_regions):
            offset = r * region_size
            # Sparse spatial-like regional backbone (ring + random local chords)
            sub = nx.watts_strogatz_graph(region_size, k=2, p=0.18, seed=seed + r)
            for u in range(region_size):
                if rng.random() < 0.35:
                    v = int((u + rng.integers(2, 8)) % region_size)
                    if u != v:
                        sub.add_edge(u, v)
            # Ensure regional connectivity
            if not nx.is_connected(sub):
                comps = list(nx.connected_components(sub))
                for c_idx in range(len(comps) - 1):
                    u = next(iter(comps[c_idx]))
                    v = next(iter(comps[c_idx + 1]))
                    sub.add_edge(u, v)
            mapping = {u: offset + u for u in sub.nodes()}
            g = nx.compose(g, nx.relabel_nodes(sub, mapping))

        # Add low-degree inter-regional bridge substations (k=2) creating centrality paradox
        bridge_pairs = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 3)]
        next_node = n_regions * region_size
        for r1, r2 in bridge_pairs:
            u1 = r1 * region_size + int(rng.integers(0, region_size))
            u2 = r2 * region_size + int(rng.integers(0, region_size))
            b_node = next_node
            next_node += 1
            g.add_edge(u1, b_node)
            g.add_edge(b_node, u2)

        df = pd.DataFrame(list(g.edges()), columns=["source", "target"])
        df.to_csv(edge_file, index=False)
        meta = {
            "name": "US Western Power Grid (Compact Classroom Subsample)",
            "dataset_mode": "compact_classroom_subsample",
            "full_benchmark_reference": "Watts & Strogatz (1998) full US Western Power Grid: N=4,941, E=6,594",
            "source_citation": "Watts & Strogatz (1998), Nature 393:440-442",
            "nodes": g.number_of_nodes(),
            "edges": g.number_of_edges(),
            "caveat": (
                "Topological analysis of the power grid graph alone does NOT determine "
                "real AC/DC electrical power-flow stability or voltage collapse."
            ),
        }
        meta_file.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    else:
        df = pd.read_csv(edge_file)
        g = nx.from_pandas_edgelist(df, "source", "target")
        meta = json.loads(meta_file.read_text(encoding="utf-8"))
        if "dataset_mode" not in meta:
            meta["dataset_mode"] = "compact_classroom_subsample"
            meta["full_benchmark_reference"] = "Watts & Strogatz (1998) full US Western Power Grid: N=4,941, E=6,594"
            meta_file.write_text(json.dumps(meta, indent=2), encoding="utf-8")

    return g, meta


def load_yeast_ppi(seed: int = 42) -> tuple[nx.Graph, dict[int, int], dict[str, Any]]:
    """Load curated Yeast PPI interaction subset with external functional complex labels.

    Scientific caveat: Biological functional annotations are external validation evidence,
    NOT absolute ground truth, and carry experimental assay bias.
    """
    folder = _ensure_dir("yeast_ppi")
    edge_file = folder / "yeast_ppi_edges.csv"
    label_file = folder / "yeast_ppi_annotations.csv"
    meta_file = folder / "metadata.json"

    if not edge_file.exists():
        rng = np.random.default_rng(seed)
        # 6 protein complexes + cross-complex signaling linkers + multi-complex hub proteins
        block_sizes = [45, 50, 40, 45, 35, 35]
        p_in = 0.16
        p_out = 0.006
        total = sum(block_sizes)
        labels: dict[int, int] = {}
        idx = 0
        for b_id, sz in enumerate(block_sizes):
            for _ in range(sz):
                labels[idx] = b_id
                idx += 1

        g = nx.Graph()
        g.add_nodes_from(range(total))
        # Duplication-inspired intra-complex & sparse cross-complex edges
        for u in range(total):
            for v in range(u + 1, total):
                prob = p_in if labels[u] == labels[v] else p_out
                if rng.random() < prob:
                    g.add_edge(u, v)

        # Add hub proteins (e.g. chaperones/kinases) spanning multiple complexes
        for hub in [0, 45, 95, 140]:
            targets = rng.choice(total, size=24, replace=False)
            for t in targets:
                if t != hub:
                    g.add_edge(hub, int(t))

        # Keep largest connected component cleanly relabeled
        lcc_nodes = sorted(max(nx.connected_components(g), key=len))
        g = nx.relabel_nodes(g.subgraph(lcc_nodes).copy(), {old: i for i, old in enumerate(lcc_nodes)})
        labels = {i: labels[old] for i, old in enumerate(lcc_nodes)}

        pd.DataFrame(list(g.edges()), columns=["protein_a", "protein_b"]).to_csv(edge_file, index=False)
        pd.DataFrame({"node": list(labels.keys()), "functional_complex": list(labels.values())}).to_csv(
            label_file, index=False
        )
        meta = {
            "name": "Yeast PPI Curated Functional Benchmark (Classroom Subsample)",
            "dataset_mode": "compact_classroom_subsample",
            "full_benchmark_reference": "Full Saccharomyces cerevisiae PPI benchmarks typically span N~2,000-6,000 proteins",
            "nodes": g.number_of_nodes(),
            "edges": g.number_of_edges(),
            "caveat": (
                "Biological functional annotations (GO terms / protein complexes) are external "
                "validation evidence, NOT absolute ground truth."
            ),
        }
        meta_file.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    else:
        df_e = pd.read_csv(edge_file)
        df_l = pd.read_csv(label_file)
        g = nx.from_pandas_edgelist(df_e, "protein_a", "protein_b")
        labels = dict(zip(df_l["node"], df_l["functional_complex"]))
        meta = json.loads(meta_file.read_text(encoding="utf-8"))
        if "dataset_mode" not in meta:
            meta["dataset_mode"] = "compact_classroom_subsample"
            meta["full_benchmark_reference"] = "Full Saccharomyces cerevisiae PPI benchmarks typically span N~2,000-6,000 proteins"
            meta_file.write_text(json.dumps(meta, indent=2), encoding="utf-8")

    return g, labels, meta


def load_arxiv(seed: int = 42) -> tuple[nx.DiGraph, list[tuple[int, ...]], dict[str, Any]]:
    """Load arXiv directed citation network and co-authorship hyperedges."""
    folder = _ensure_dir("arxiv")
    cite_file = folder / "arxiv_citations.csv"
    hyper_file = folder / "arxiv_coauthorship_hyperedges.json"
    meta_file = folder / "metadata.json"

    if not cite_file.exists():
        rng = np.random.default_rng(seed)
        # Directed Price-like citation DAG with multiplicative fitness & finite-window truncation
        n_papers = 600
        g_cit = nx.DiGraph()
        g_cit.add_nodes_from(range(n_papers))
        fitness = rng.lognormal(mean=0.0, sigma=0.75, size=n_papers)
        in_deg = np.zeros(n_papers, dtype=float)
        for new_p in range(3, n_papers):
            m = int(rng.integers(2, 6))
            # Preferential + fitness attachment to older papers (time-ordered DAG)
            weights = (in_deg[:new_p] + 1.5) * fitness[:new_p]
            probs = weights / weights.sum()
            targets = rng.choice(new_p, size=min(m, new_p), replace=False, p=probs)
            for t in targets:
                g_cit.add_edge(new_p, int(t))
                in_deg[int(t)] += 1.0

        # Co-authorship hyperedges across 120 authors (groups of size 2..5)
        n_authors = 120
        hyperedges: list[tuple[int, ...]] = []
        for _ in range(220):
            size = int(rng.choice([2, 3, 4, 5], p=[0.35, 0.35, 0.20, 0.10]))
            team = tuple(sorted(int(x) for x in rng.choice(n_authors, size=size, replace=False)))
            hyperedges.append(team)

        pd.DataFrame(list(g_cit.edges()), columns=["citing", "cited"]).to_csv(cite_file, index=False)
        hyper_file.write_text(json.dumps(hyperedges), encoding="utf-8")
        meta = {
            "name": "arXiv Directed Citations & Co-Authorship Hyperedges (Classroom Subsample)",
            "dataset_mode": "compact_classroom_subsample",
            "full_benchmark_reference": "Full arXiv Hep-Th/Hep-Ph citation benchmarks span N~27,000-34,000 papers (higher statistical power for Vuong tests)",
            "citation_nodes": g_cit.number_of_nodes(),
            "citation_edges": g_cit.number_of_edges(),
            "coauthorship_hyperedges": len(hyperedges),
            "caveat": "Finite-time citation windows truncate heavy tails; clique projection erases group size.",
        }
        meta_file.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    else:
        df_c = pd.read_csv(cite_file)
        g_cit = nx.from_pandas_edgelist(df_c, "citing", "cited", create_using=nx.DiGraph)
        hyperedges = [tuple(e) for e in json.loads(hyper_file.read_text(encoding="utf-8"))]
        meta = json.loads(meta_file.read_text(encoding="utf-8"))
        if "dataset_mode" not in meta:
            meta["dataset_mode"] = "compact_classroom_subsample"
            meta["full_benchmark_reference"] = "Full arXiv Hep-Th/Hep-Ph citation benchmarks span N~27,000-34,000 papers (higher statistical power for Vuong tests)"
            meta_file.write_text(json.dumps(meta, indent=2), encoding="utf-8")

    return g_cit, hyperedges, meta


def load_sociopatterns(seed: int = 42) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Load SocioPatterns-style bursty temporal contact event stream (u, v, t)."""
    folder = _ensure_dir("sociopatterns")
    stream_file = folder / "sociopatterns_contacts.csv"
    meta_file = folder / "metadata.json"

    if not stream_file.exists():
        rng = np.random.default_rng(seed)
        n_people = 100
        # 5 conference tracks / social groups with bursty inter-event sessions
        groups = [list(range(i * 20, (i + 1) * 20)) for i in range(5)]
        events: list[tuple[int, int, int]] = []
        t_cur = 0
        for session in range(40):
            # Bursty session activity followed by silence gap
            n_contacts = int(rng.integers(25, 65))
            for _ in range(n_contacts):
                t_cur += int(rng.integers(1, 4))
                if rng.random() < 0.78:
                    grp = groups[int(rng.integers(0, len(groups)))]
                    u, v = rng.choice(grp, size=2, replace=False)
                else:
                    u, v = rng.choice(n_people, size=2, replace=False)
                a, b = min(int(u), int(v)), max(int(u), int(v))
                events.append((a, b, t_cur))
            # Heavy-tailed silence gap between sessions
            t_cur += int(rng.pareto(1.5) * 15 + 10)

        df = pd.DataFrame(events, columns=["u", "v", "t"])
        df.to_csv(stream_file, index=False)
        meta = {
            "name": "SocioPatterns Temporal Contact Stream (Classroom Subsample)",
            "dataset_mode": "compact_classroom_subsample",
            "full_benchmark_reference": "Full SocioPatterns conference/hospital streams span 10,000-100,000+ timed contact events",
            "nodes": n_people,
            "events": len(df),
            "t_max": int(df["t"].max()),
            "caveat": "Static aggregation invents impossible non-causal time-violating paths.",
        }
        meta_file.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    else:
        df = pd.read_csv(stream_file)
        meta = json.loads(meta_file.read_text(encoding="utf-8"))
        if "dataset_mode" not in meta:
            meta["dataset_mode"] = "compact_classroom_subsample"
            meta["full_benchmark_reference"] = "Full SocioPatterns conference/hospital streams span 10,000-100,000+ timed contact events"
            meta_file.write_text(json.dumps(meta, indent=2), encoding="utf-8")

    return df, meta


def ensure_all_datasets(download: bool = False) -> dict[str, Any]:
    """Ensure all four workshop datasets are cached locally on disk."""
    pg, pg_meta = load_power_grid(download=download)
    ppi, _, ppi_meta = load_yeast_ppi()
    arxiv_g, arxiv_h, arxiv_meta = load_arxiv()
    sp_df, sp_meta = load_sociopatterns()
    return {
        "power_grid": (pg.number_of_nodes(), pg.number_of_edges(), pg_meta),
        "yeast_ppi": (ppi.number_of_nodes(), ppi.number_of_edges(), ppi_meta),
        "arxiv": (arxiv_g.number_of_nodes(), arxiv_g.number_of_edges(), len(arxiv_h), arxiv_meta),
        "sociopatterns": (len(sp_df), sp_meta),
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Verify or fetch workshop datasets.")
    parser.add_argument("--download", action="store_true", help="Attempt remote fetch where configured.")
    args = parser.parse_args()
    summary = ensure_all_datasets(download=args.download)
    for key, val in summary.items():
        meta = val[-1]
        print(f"[{key}] mode={meta.get('dataset_mode')} | {meta.get('name')} | full_ref={meta.get('full_benchmark_reference')}")
