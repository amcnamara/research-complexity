"""Run from a Git checkout, specifying a prepared Lean 4.19.0 Lake project."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

PIN = "6d380690e222827e22bc510e9cd7ab659f780fb9"
PARENT = "programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs"
DIGESTS = {
    "Avoid.lean": "1dd8d5fe95ad38e7cfe8b4274a8ed36ceba8cd684e7c06273388452d65c4f98b",
    "Hole.lean": "2685860375857275156411325252ffa8edab81fe6973f5fb129ccf699bb64050",
    "sharp.md": "aa1c27391ebaf0484d3120eda5d8820ad309f3e613bc316275bf9b62943706b9",
    "subgraphs.md": "856caaa5acf6a73f5a6667c9fae4d61ddd60fcf67815e5469dc485b9b03686fc"
}
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Lake project with the pinned Mathlib")
    project = parser.parse_args().project.resolve()
    here = Path(__file__).resolve().parent
    lake = shutil.which("lake") or str(Path.home() / ".elan/bin/lake")
    manifest = json.loads((project / "lake-manifest.json").read_text())
    if not any(p["name"] == "mathlib" and p.get("rev") == MATHLIB for p in manifest["packages"]):
        raise ValueError("Expected Mathlib revision " + MATHLIB)
    lean = Path(sp.check_output([lake, "env", "which", "lean"], cwd=project, text=True).strip())
    version = sp.check_output([lean, "--version"], cwd=project, text=True).strip()
    if "version 4.19.0," not in version:
        raise ValueError(version)
    print(version, flush=True)
    search = sp.check_output([lake, "env", "printenv", "LEAN_PATH"], cwd=project, text=True).strip()
    flags = [lean, "--trust=0", "-DwarningAsError=true"]
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for filename, digest in DIGESTS.items():
            raw = sp.check_output(["git", "show", f"{PIN}:{PARENT}/{filename}"], cwd=here)
            if sha256(raw).hexdigest() != digest:
                raise ValueError("Unexpected digest for " + filename)
            (root / filename).write_bytes(raw)
        print(len(DIGESTS), "pin digests verified", flush=True)
        env = dict(os.environ, LEAN_PATH=tmp + os.pathsep + search)
        for args in (["-R", root, "-o", root / "Hole.olean", root / "Hole.lean"],
                     [root / "Avoid.lean"], [here / "SharpCompletion.lean"], [here / "Reveal.lean"]):
            sp.run([*flags, *args], cwd=project, env=env, check=True)
    sp.run([sys.executable, "-B", here / "controls.py"], check=True)


if __name__ == "__main__":
    main()
