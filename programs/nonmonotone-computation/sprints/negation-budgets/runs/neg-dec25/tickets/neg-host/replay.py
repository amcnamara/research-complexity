"""Run with Python 3.12+, Git, curl and elan on PATH. Pass a scratch directory."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tarfile

PIN = "377e003c2f0a2316cacab66131eab604dc40ad76"
MANIFEST = "a649063e2b16b1def409bc6ba879b455cbf6312c29f8539ac26d3864930b0d55"
SOURCES = "9ea0981fce7627b42f0c507aba1f182dfa56510539f21f9be8801a945c3964a0"
TARGET = "CslibFrontier.Computability.Circuit.Boolean.HalfCliqueMatching"
HERE = Path(__file__).resolve().parent
EXPECTED = {
    "Blocks": {"exists_hard_graph", "degreeThree_lower_bound", "clique_negations",
               "halfClique_negations", "paired", "common_blueprint"},
    "Slots": {"round_trip", "slot_cost", "randomized_slot_cost"},
    "AndTransfer": {"dual_pack", "bound_of_and", "bound_in_band"},
}


def run(*args, cwd=None, capture=False):
    return subprocess.run(args, cwd=cwd, text=True, check=True,
                          stdout=subprocess.PIPE if capture else None).stdout


def prepare(base):
    root = base / "frontier"
    if not root.exists():
        url = f"https://codeload.github.com/cslib-community/cslib-frontier/tar.gz/{PIN}"
        archive = base / "src.tar.gz"
        run("curl", "-fsSL", "--retry", "2", url, "-o", archive)
        with tarfile.open(archive) as src:
            src.extractall(base, filter="data")
        (base / f"cslib-frontier-{PIN}").rename(root)
    manifest = (root / "lake-manifest.json").read_bytes()
    if hashlib.sha256(manifest).hexdigest() != MANIFEST:
        raise ValueError("unexpected Lake package pins")
    for pkg in json.loads(manifest)["packages"]:
        path = root / ".lake/packages" / pkg["name"]
        if not path.exists():
            path.mkdir(parents=True)
            run("git", "init", "-q", cwd=path)
            run("git", "remote", "add", "origin", pkg["url"], cwd=path)
            run("git", "fetch", "--depth=1", "origin", pkg["rev"], cwd=path)
            run("git", "checkout", "-q", "--detach", pkg["rev"], cwd=path)
        if run("git", "rev-parse", "HEAD", cwd=path, capture=True).strip() != pkg["rev"]:
            raise ValueError(f"wrong revision in {path}")
        run("git", "diff", "--quiet", "HEAD", "--", cwd=path)
    return root


def imports(root):
    # Scan only to fingerprint inputs and limit the mathlib download. Lake builds the target.
    todo, seen = [TARGET], set()
    while todo:
        mod = todo.pop()
        if mod in seen:
            continue
        seen.add(mod)
        if mod.startswith(("Cslib.", "CslibFrontier.")):
            base = root / ".lake/packages/cslib" if mod.startswith("Cslib.") else root
            src = (base / (mod.replace(".", "/") + ".lean")).read_text()
            todo.extend(re.findall(
                r"^(?:public |private |meta |all )*import (?:all )?([A-Za-z0-9_.]+)", src, re.M))
    digest = hashlib.sha256()
    for mod in sorted(seen):
        if mod.startswith("CslibFrontier."):
            data = (root / (mod.replace(".", "/") + ".lean")).read_bytes()
            digest.update(mod.encode() + b"\0" + hashlib.sha256(data).digest())
    if digest.hexdigest() != SOURCES:
        raise ValueError("unexpected Frontier source fingerprint")
    return sorted(m for m in seen if m.startswith(("Mathlib", "Batteries", "Aesop")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("--warm", action="store_true", help="skip the mathlib cache download")
    args = parser.parse_args()
    base = args.scratch.resolve()
    base.mkdir(parents=True, exist_ok=True)
    root = prepare(base)
    modules = imports(root)
    os.environ.update(ELAN_HOME=str(base / "elan"), LAKE_CACHE_DIR=str(base / "lakecache"),
                      MATHLIB_CACHE_DIR=str(base / "mathcache"), LEAN_NUM_THREADS="3")
    toolchain = (root / "lean-toolchain").read_text().strip()
    if toolchain != "leanprover/lean4:v4.38.0-rc2":
        raise ValueError(toolchain)
    run("elan", "toolchain", "install", toolchain, cwd=root)
    run("lean", "--version", cwd=root)
    if not args.warm:
        run("lake", "exe", "cache", "get", *modules, cwd=root)
    run("lake", "build", TARGET, cwd=root)
    for name, expected in EXPECTED.items():
        log = run("lake", "env", "lean", HERE / (name + ".lean"), cwd=root, capture=True)
        print(log, flush=True)
        found = set()
        for theorem, axioms in re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log):
            found.add(theorem.split(".")[-1])
            if set(axioms.split(", ")) - {"propext", "Classical.choice", "Quot.sound"}:
                raise ValueError((theorem, axioms))
        if found != expected:
            raise ValueError((name, found, expected))


if __name__ == "__main__":
    main()
