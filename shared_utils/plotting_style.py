"""Shared projector-friendly Matplotlib styling and output export utilities."""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Exact textbook workshop color palette
PALETTE: dict[str, str] = {
    "bg": "#FFFFFF",
    "charcoal": "#111827",
    "cobalt": "#2563EB",
    "teal": "#0F766E",
    "amber": "#D97706",
    "emerald": "#059669",
    "crimson": "#E11D48",
    "lightgray": "#E5E7EB",
}


def apply_workshop_style() -> None:
    """Apply clean, high-contrast textbook styling suitable for classroom projection."""
    plt.rcParams.update({
        "figure.facecolor": PALETTE["bg"],
        "axes.facecolor": PALETTE["bg"],
        "savefig.facecolor": PALETTE["bg"],
        "axes.edgecolor": PALETTE["charcoal"],
        "axes.linewidth": 0.9,
        "axes.labelcolor": PALETTE["charcoal"],
        "axes.titlesize": 12.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 11.0,
        "axes.grid": True,
        "grid.color": PALETTE["lightgray"],
        "grid.linestyle": "-",
        "grid.linewidth": 0.6,
        "grid.alpha": 0.7,
        "text.color": PALETTE["charcoal"],
        "xtick.color": PALETTE["charcoal"],
        "ytick.color": PALETTE["charcoal"],
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "legend.fontsize": 9.5,
        "legend.frameon": False,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 130,
        "savefig.dpi": 300,
        "mathtext.fontset": "stixsans",
    })


def get_module_output_dir(module_num: int, repo_root: Path) -> Path:
    """Create and return outputs/module_XX/ directory under repository root."""
    out_dir = repo_root / "outputs" / f"module_{module_num:02d}"
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def save_figure(fig: plt.Figure, out_dir: Path, filename: str) -> Path:
    """Save a Matplotlib figure at 300 DPI with pure white background and tight bounding box."""
    out_path = out_dir / filename
    fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor=PALETTE["bg"])
    return out_path


def save_module_summary(out_dir: Path, metrics_df: pd.DataFrame, report_md: str) -> tuple[Path, Path]:
    """Export per-module classroom summary metrics CSV and Markdown report."""
    csv_path = out_dir / "summary_metrics.csv"
    md_path = out_dir / "summary_report.md"
    metrics_df.to_csv(csv_path, index=False)
    md_path.write_text(report_md.strip() + "\n", encoding="utf-8")
    return csv_path, md_path
