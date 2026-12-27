"""Check the joint Lean proof against the assigned immutable sources."""

from os import environ
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean/lean-toolchain").is_file())
PINNED = {
    "PinnedSpace": ("4e7190926f5841639eacff992f2045ea54719a8f",
                    "logic-oracle-space/Space.lean"),
    "PinnedCounts": ("48158782d0045ccccb29f9754dafe1107c9b8ec3",
                     "logic-oracle-exact/Counts.lean"),
}
LEAN = [str(Path.home() / ".elan/bin/lean"), "-DwarningAsError=true"]


def main():
    with TemporaryDirectory(prefix="joint-lean-") as directory:
        scratch = Path(directory)
        for module, (revision, filename) in PINNED.items():
            sibling = HERE.parent.relative_to(ROOT) / filename
            target = scratch / (module + ".lean")
            target.write_bytes(check_output(
                ["git", "show", f"{revision}:{sibling}"], cwd=ROOT))
            run([*LEAN, f"--root={scratch}", "-o", target.with_suffix(".olean"), target],
                cwd=ROOT / "lean", check=True)
        for source in ("Joint.lean", "Census.lean"):
            run([*LEAN, HERE / source], env={**environ, "LEAN_PATH": directory},
                cwd=ROOT / "lean", check=True)


if __name__ == "__main__":
    main()
