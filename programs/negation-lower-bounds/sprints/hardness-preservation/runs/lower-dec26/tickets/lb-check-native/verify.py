"""Replay in the repository's pinned Lean toolchain with a temporary module path."""
import os
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
root = next(d for d in here.parents if (d / "lean/lean-toolchain").is_file())
lean = [Path.home() / ".elan/bin/lean", "-t0", "-DwarningAsError=true", f"--root={here}"]


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        env = {**os.environ, "LEAN_PATH": tmp}
        for name in ("Eliminate", "Budget", "Selectors"):
            run(
                [*lean, "-o", Path(tmp) / f"{name}.olean", here / f"{name}.lean"],
                cwd=root / "lean", env=env, check=True,
            )
