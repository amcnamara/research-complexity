"""Check pinned helpers and compile locally in a temporary directory."""
import os
from pathlib import Path
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").is_file())
PINS = {
    HERE.parent / "lb-residual-thresholds" / "Colors.lean":
        "66e5a839b37631e1df797e034d21fffae1f71cb0",
    HERE.parent / "lb-residual-weighted" / "Ranks.lean":
        "82255e09f501b98cb4c4dfdb3afc3d96d7fcb624",
}


def replay():
    for file, pin in PINS.items():
        source = subprocess.check_output(
            ["git", "show", f"{pin}:{file.relative_to(ROOT)}"], cwd=ROOT)
        if file.read_bytes() != source:
            raise ValueError(f"{file.name} differs from its cited revision")
    lean = [str(Path.home() / ".elan/bin/lean")]
    cwd = ROOT / "lean"
    subprocess.run(lean + ["--version"], cwd=cwd, check=True)
    with tempfile.TemporaryDirectory() as path:
        for file in (*PINS, HERE / "Peel.lean", HERE / "Common.lean", HERE / "Mass.lean"):
            cmd = lean + ["--trust=0", "-t0", "-DwarningAsError=true",
                          f"--root={file.parent}", "-o", f"{path}/{file.stem}.olean", str(file)]
            subprocess.run(cmd, cwd=cwd, env=dict(os.environ, LEAN_PATH=path), check=True)


if __name__ == "__main__":
    replay()
