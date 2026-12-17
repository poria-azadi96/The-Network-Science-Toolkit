"""Shared projector-friendly Matplotlib styling and classroom output export utilities."""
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
        "axes.titlesize": 12.0,
        "axes.titleweight": "bold",
        "axes.labelsize": 10.5,
        "axes.grid": True,
        "grid.color": PALETTE["lightgray"],
        "grid.linestyle": "-",
        "grid.linewidth": 0.6,
        "grid.alpha": 0.7,
        "text.color": PALETTE["charcoal"],
        "xtick.color": PALETTE["charcoal"],
        "ytick.color": PALETTE["charcoal"],
        "xtick.labelsize": 9.2,
        "ytick.labelsize": 9.2,
        "legend.fontsize": 9.0,
        "legend.frameon": False,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 130,
        "savefig.dpi": 220,
        "mathtext.fontset": "stixsans",
    })


def get_module_output_dir(module_num: int, repo_root: Path) -> Path:
    """Create and return outputs/module_XX/ directory under repository root."""
    out_dir = repo_root / "outputs" / f"module_{module_num:02d}"
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def save_figure(fig: plt.Figure, out_dir: Path, filename: str) -> None:
    """Save a Matplotlib figure at 220 DPI with pure white background and tight bounding box."""
    out_path = out_dir / filename
    fig.savefig(out_path, dpi=220, bbox_inches="tight", facecolor=PALETTE["bg"])


def save_module_summary(out_dir: Path, metrics_df: pd.DataFrame, report_md: str) -> None:
    """Export per-module classroom summary metrics CSV and Markdown report."""
    (out_dir / "summary_metrics.csv").write_text(metrics_df.to_csv(index=False), encoding="utf-8")
    (out_dir / "summary_report.md").write_text(report_md.strip() + "\n", encoding="utf-8")


def save_study_guide(
    out_dir: Path,
    metrics_df: pd.DataFrame,
    report_md: str,
    guide_md: str,
) -> None:
    """Export summary CSV, executive summary report, and student STUDY_GUIDE.md."""
    save_module_summary(out_dir, metrics_df, report_md)
    (out_dir / "STUDY_GUIDE.md").write_text(guide_md.strip() + "\n", encoding="utf-8")


def save_toy_and_audit(
    out_dir: Path,
    toy_md: str,
    audit_checks: list[dict[str, str]],
) -> None:
    """Export standalone Toy Lab / Sandbox walkthrough markdown and executable audit CSV."""
    (out_dir / "toy_lab_results.md").write_text(toy_md.strip() + "\n", encoding="utf-8")
    audit_df = pd.DataFrame(audit_checks)
    (out_dir / "audit_card.csv").write_text(audit_df.to_csv(index=False), encoding="utf-8")
