"""Check the authorized pin, its three Lean imports and the HOST fingerprint.

Run at repository root. With --scratch, use an already built HOST cache.
All replay outputs are confined to a temporary directory.
"""
import argparse
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess as sp
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
TICKETS = ROOT.parent.relative_to(Path(sp.check_output(
    ["git", "rev-parse", "--show-toplevel"], text=True).strip()))
PIN = "0552027316f3ac3e913b41a2ffeab9e3912947dd"
HOST = "bf6b132256758aaf731d17ec3d3ff73bc102461d"
STOCK = "9534a85d2038bda605f03e82ecfe7a342c7d805b"
FILES = {
    "Budget.lean": "5a5cf01c25198f83951ca2e66468dedf837ee6932996c04268c4e2673b7ebb8c",
    "Clip.lean": "b6f4656e2828d54176019932076fd98720639529bdcef583f5e66d6485802ffe",
    "Universal.lean": "52ea7d39ab9c8de2003bed3dac9d213936582645b25d2586436f7e25f7c896b2",
    "check_palette.py": "7f934ac44975f7e38091c72f8a3ab9b339d427041c9ec29886cc88b0987bea2e",
    "check_source.py": "842bb9610d8c901d8464a107d7e9ac4167b285792b760cb74169a0480ca858f9",
    "host.md": "0c4688817f6fae50e55a396ab1a46b03a7acc5cff9bd3f335a52013bd4bd1a63",
    "palette.py": "09ab7d717ac7d89be2fd879b63fca66554943cb8a48e3d81a88dd0e84bb5da79",
    "result.md": "dad153d9caa5b846bb51aae6d18084a7478284fe10eee8e72626f0b4a0fd18a8",
    "schedule.md": "af4cee5b8ae5fa32138125479cef418ec4ff1b696701c7b3bceb154f9003b6dd",
    "source.py": "a49806b63e3024301cce327127e26d274b73f69ce1c301f034ca928e18dc31a0",
    "neg-host-schedule.json": "0404e722c654b209cb65e814c6c694b33ca68c761e4cb91eb588c1e49e6b2f10"
}


def get(commit, directory, name):
    path = TICKETS / directory / name
    return sp.check_output(["git", "show", f"{commit}:{path}"])


def extract(work):
    for name, digest in FILES.items():
        if name.endswith(".json"):
            data = sp.check_output(["git", "show", f"{PIN}:{TICKETS.parent}/results/{name}"])
        else:
            data = get(PIN, "neg-host-schedule", name)
        if sha256(data).hexdigest() != digest:
            raise ValueError(name)
        (work / name).write_bytes(data)
    print(len(FILES), "parent digests verified", flush=True)


def lean(work, scratch):
    # Use the HOST fingerprint routine only. No toolchain or dependency installs.
    root = scratch / "frontier"
    source = get(HOST, "neg-host", "replay.py")
    verifier = work / "fingerprint.py"
    verifier.write_bytes(source)
    spec = importlib.util.spec_from_file_location("fingerprint", verifier)
    checks = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checks)
    manifest = (root / "lake-manifest.json").read_bytes()
    if sha256(manifest).hexdigest() != checks.MANIFEST:
        raise ValueError("Lake manifest")
    for pkg in json.loads(manifest)["packages"]:
        path = root / ".lake/packages" / pkg["name"]
        if sp.check_output(["git", "rev-parse", "HEAD"], cwd=path, text=True).strip() != pkg["rev"]:
            raise ValueError(path)
        sp.run(["git", "diff", "--quiet", "HEAD", "--"], cwd=path, check=True)
    checks.imports(root)
    print("HOST manifest, dependencies and Frontier source fingerprint passed", flush=True)
    for name in ("Slots", "AndTransfer", "Stock"):
        rev, folder = (STOCK, "neg-host-induced") if name == "Stock" else (HOST, "neg-host")
        (work / f"{name}.lean").write_bytes(get(rev, folder, f"{name}.lean"))
    env = dict(os.environ, ELAN_HOME=str(scratch / "elan"), LAKE_CACHE_DIR=str(scratch / "lakecache"),
               MATHLIB_CACHE_DIR=str(scratch / "mathcache"), LEAN_NUM_THREADS="3")
    opts = dict(cwd=root, env=env, text=True)
    version = sp.check_output(["lean", "--version"], **opts)
    print(version.strip(), flush=True)
    if "4.38.0-rc2" not in version:
        raise ValueError("wrong Lean")
    paths = sp.check_output(["lake", "env", "printenv", "LEAN_PATH"], **opts).strip()
    env["LEAN_PATH"] = str(work) + os.pathsep + paths
    reported = set()
    for name in ("Universal", "Clip", "Slots", "AndTransfer", "Stock", "Budget"):
        command = ["lean", "-R", str(work), "--trust=0", "-o", str(work / f"{name}.olean"),
                   str(work / f"{name}.lean")]
        result = sp.run(command, **opts, stdout=sp.PIPE, stderr=sp.STDOUT)
        print(result.stdout.strip(), flush=True)
        result.check_returncode()
        for decl, axioms in re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", result.stdout):
            if set(axioms.split(", ")) - {"propext", "Classical.choice", "Quot.sound"}:
                raise ValueError((decl, axioms))
            reported.add(decl.split(".")[-1])
    if not {"universal_split", "selected", "address", "source_price", "target_price"} <= reported:
        raise ValueError(reported)


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--scratch", type=Path)
    options = args.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder).resolve()
        extract(work)
        for script in ("check_palette.py", "check_source.py"):
            sp.run([sys.executable, "-B", str(work / script)], check=True, cwd=work)
        if options.scratch:
            lean(work, options.scratch.resolve())
