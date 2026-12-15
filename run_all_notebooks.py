"""Programmatically execute all 8 research notebooks and regenerate classroom outputs."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> None:
    repo_root = Path(__file__).resolve().parent
    nb_dir = repo_root / "notebooks"
    notebooks = sorted(nb_dir.glob("Module_*.ipynb"))
    if not notebooks:
        raise FileNotFoundError(f"No notebooks found in {nb_dir}")

    for nb in notebooks:
        print(f"Executing {nb.name} ...")
        cmd = [
            sys.executable,
            "-m",
            "nbconvert",
            "--to",
            "notebook",
            "--execute",
            str(nb),
            "--inplace",
            "--ExecutePreprocessor.timeout=120",
        ]
        subprocess.run(cmd, cwd=str(repo_root), check=True)
        print(f"  [OK] {nb.name}")

    print("All 8 notebooks executed and outputs/ regenerated cleanly.")


if __name__ == "__main__":
    main()
