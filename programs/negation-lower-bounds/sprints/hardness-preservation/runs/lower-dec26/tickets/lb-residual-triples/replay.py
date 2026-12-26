"""Check the pinned helper and compile the proofs in a temporary directory."""
import os
from pathlib import Path
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").is_file())
COLORS = HERE.parent / "lb-residual-thresholds" / "Colors.lean"
PIN = "66e5a839b37631e1df797e034d21fffae1f71cb0"


def replay():
    source = subprocess.check_output(
        ["git", "show", f"{PIN}:{COLORS.relative_to(ROOT)}"], cwd=ROOT)
    if COLORS.read_bytes() != source:
        raise ValueError("Colors.lean differs from the cited revision")
    lean = [str(Path.home() / ".elan/bin/lean")]
    cwd = ROOT / "lean"
    subprocess.run(lean + ["--version"], cwd=cwd, check=True)
    with tempfile.TemporaryDirectory() as path:
        for file in (COLORS, HERE / "Cores.lean", HERE / "Join.lean", HERE / "Link.lean"):
            cmd = lean + ["--trust=0", "-t0", "-DwarningAsError=true",
                          f"--root={file.parent}", "-o", f"{path}/{file.stem}.olean", str(file)]
            subprocess.run(cmd, cwd=cwd, env=dict(os.environ, LEAN_PATH=path), check=True)


if __name__ == "__main__":
    replay()
