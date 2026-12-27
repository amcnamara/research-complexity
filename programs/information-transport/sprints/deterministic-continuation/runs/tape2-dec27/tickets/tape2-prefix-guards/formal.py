"""Check the two-selector argument with SOURCE's pinned shared-circuit model."""
from pathlib import Path
import os
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").is_file())
PIN = "c84c83f65b2f928ee26f1b5ff192483c34b193fa"
PARENT = (HERE.parent / "tape2-source" / "Loss.lean").relative_to(ROOT)


def main():
    lean = Path.home() / ".elan" / "bin" / "lean"
    with tempfile.TemporaryDirectory() as scratch:
        folder = Path(scratch)
        source = folder / "Loss.lean"
        source.write_bytes(subprocess.check_output(
            ["git", "show", f"{PIN}:{PARENT.as_posix()}"], cwd=ROOT
        ))
        for args in (
            ["--version"],
            [f"--root={folder}", "-o", folder / "Loss.olean", source],
            [f"--root={HERE}", HERE / "Guard.lean"],
        ):
            subprocess.run(
                [lean, "--trust=0", "-j2", "-DwarningAsError=true", *args],
                cwd=ROOT / "lean", env=dict(os.environ, LEAN_PATH=scratch), check=True,
            )


if __name__ == "__main__":
    main()
