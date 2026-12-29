"""Replay the Lean dependencies from their published Git revisions, then this directory."""
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
PREVIOUS = "26c4206ee9e6e3f2ef9e775d62817c18f2145c06"
COMM = "2ae9842a531e56af553fc5d07ea7a5e00553e07f"
SOURCES = {
    "Adaptive": (PREVIOUS, "bit-semantic-depth"),
    "Graph": (PREVIOUS, "bit-semantic-depth"),
    "Clock": (COMM, "bit-private-wiring"),
}
CURRENT = ("Score", "Cut", "Adversary", "Rows", "Edges", "Local", "Transcript", "Padding")


def main():
    lean = Path.home() / ".elan/bin/lean"
    workspace = ROOT / "lean"
    packages = (ROOT.parent / "math/.lake/packages").glob("*/.lake/build/lib/lean")
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        env = dict(os.environ, LEAN_PATH=os.pathsep.join([tmp, *map(str, packages)]))
        subprocess.run([lean, "--version"], cwd=workspace, env=env, check=True)
        for name in (*SOURCES, *CURRENT):
            root = HERE
            if name in SOURCES:
                rev, sibling = SOURCES[name]
                path = (HERE.parent / sibling / f"{name}.lean").relative_to(ROOT)
                root = out
                (out / path.name).write_bytes(subprocess.check_output(
                    ["git", "show", f"{rev}:{path}"], cwd=ROOT))
            print(name, flush=True)
            result = subprocess.run([
                lean, "-j", "2", "--trust=0", "-DwarningAsError=true", f"--root={root}",
                "-o", out / f"{name}.olean", root / f"{name}.lean",
            ], cwd=workspace, env=env, check=True, stdout=subprocess.PIPE, text=True)
            print(result.stdout, end="", flush=True)
            if "sorryAx" in result.stdout:
                raise ValueError("Unexpected axioms")


if __name__ == "__main__":
    main()
