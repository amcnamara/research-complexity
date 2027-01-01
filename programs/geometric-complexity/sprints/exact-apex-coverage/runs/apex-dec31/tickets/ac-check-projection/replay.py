"""Replay the frozen evidence and the separate review, without a branch switch."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
RUN = HERE.parents[1].relative_to(ROOT)
REV = "c934d1e0d30bc7d91e5072061d61d592fdf33ef9"
PARENT = "ac-escape-pruned-rank"


def main():
    result = RUN / "results" / f"{PARENT}.json"
    files = [result] + [RUN / "tickets" / PARENT / name for name in
                        ("Alignment.lean", "Contacts.lean", "checks.md", "fixtures.py",
                         "incidence.md", "pruned-rank.md")]
    data = {p.name: subprocess.check_output(
        ["git", "show", f"{REV}:{p.as_posix()}"], cwd=ROOT) for p in files}
    assert set(json.loads(data[result.name])["evidence"]) == {p.as_posix() for p in files[1:]}
    digests = {p.as_posix(): hashlib.sha256(data[p.name]).hexdigest() for p in files}
    handback = ROOT / RUN / "results" / f"{HERE.name}.json"
    if handback.exists():
        pin = json.loads(handback.read_bytes())["review"]["pin"]
        assert pin["revision"] == REV and pin["files"] == digests
        print("Matched the complete seven-file review pin.", flush=True)
    else:
        print(json.dumps(digests, indent=2), flush=True)

    subprocess.run([sys.executable, "-B", "-"], input=data["fixtures.py"], check=True)
    subprocess.run([sys.executable, "-B", HERE / "stress.py"], check=True)

    packages = ROOT.parent / "math/.lake/packages"
    libs = sorted(packages.glob("*/.lake/build/lib/lean"))
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, libs)))
    cmd = [Path.home() / ".elan/bin/lean", "-j2", "--trust=0", "-DwarningAsError=true", "--stdin"]
    for name in ("Alignment.lean", "Contacts.lean", "SmallSupport.lean", "ProbeRank.lean"):
        source = data[name] if name in data else (HERE / name).read_bytes()
        print(name, flush=True)
        subprocess.run(cmd, cwd=ROOT / "lean", env=env, input=source, check=True)


if __name__ == "__main__":
    main()
