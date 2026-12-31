"""Replay the public evidence through the last mathematical report.

Use python3 -B, the repository's Lean 4.19.0 setup and a checkout containing
the pinned Git objects. No board, scheduler or private files are inputs.
"""
from collections import Counter
from contextlib import redirect_stdout
from graphlib import TopologicalSorter
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


SNAPSHOT = "d5354f69af0cd9c8a6d3c03c676e4cc71fefafff"
BASE = Path(__file__).resolve().parents[1]
ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], cwd=BASE, text=True).strip())
RUN = BASE.relative_to(ROOT)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def inventory():
    paths = git("ls-tree", "-r", "--name-only", SNAPSHOT, "--", str(RUN)).decode()
    files = {}
    for line in paths.splitlines():
        name = Path(line).relative_to(RUN)
        if name.parts[0] not in {"results", "tickets", "reports"}:
            continue
        data = git("show", f"{SNAPSHOT}:{line}")
        if data != (BASE / name).read_bytes():
            raise ValueError(f"Changed since the snapshot: {name}")
        files[name] = data

    listed = []
    reviews = {}
    for path, data in files.items():
        if path.parts[0] != "results":
            continue
        record = json.loads(data)
        assert record["run"] == RUN.name and record["id"] == path.stem
        listed.extend(Path(p).relative_to(RUN) for p in record["evidence"])
        if "review" in record:
            review = record["review"]
            pin = review["pin"]
            assert review["freeze"]["at"] <= pin["at"]
            for source, digest in pin["files"].items():
                frozen = git("show", pin["revision"] + ":" + source)
                assert sha256(frozen).hexdigest() == digest
                assert frozen == git("show", SNAPSHOT + ":" + source)
                assert frozen == (ROOT / source).read_bytes()
            reviews[path.stem] = len(pin["files"])
    assert reviews == {"slq-check": 1, "slq-check-query": 8, "slq-check-address": 5}
    assert Counter(listed) == Counter(p for p in files if p.parts[0] == "tickets")
    assert len(listed) == 200 and sum(p.parts[0] == "results" for p in files) == 19
    print("19 results, 200 evidence files, 14 review hashes matched", flush=True)
    return files


def prove(files):
    # Preserve the module names of the seven ticket inputs to the joint proof.
    # Other tickets can use the same filename in different directories.
    import replay_query as build
    import replay_lift as lift
    aliases = {Path(path): name for name, _, path in build.INPUTS + lift.EXTRA}
    aliases[Path("tickets/slq-information/Local.lean")] = "SlqLocal"
    modules = {}
    graph = TopologicalSorter()
    requests = 0
    for path, source in files.items():
        if path.suffix != ".lean":
            continue
        name = aliases.get(path, path.stem if path.parts[0] == "reports"
                           else f"Standalone{len(modules)}")
        assert name not in modules
        modules[name] = str(path)
        deps = re.findall(r"^import (Slq\w+)", source.decode(), re.M)
        graph.add(name, *deps)
        requests += source.count(b"#print axioms")
    assert len(modules) == 82 and requests == 269
    build.INPUTS = [(m, SNAPSHOT, modules[m]) for m in graph.static_order()]
    build.LOCAL = []
    build.EXPECTED |= {
        "SlqQuery.refutation", "SlqSigned.sameCost", "SlqSigned.transfer",
        "SlqNative.positive", "SlqNative.transfer", "SlqStep.sharp",
        "SlqStep.ceiling", "SlqLinear.asymptotic", "SlqSharp.sharp",
    }
    log = StringIO()
    try:
        with TemporaryDirectory() as tmp, redirect_stdout(log):
            build.compile_sources(Path(tmp).resolve())
    finally:
        print(log.getvalue(), end="", flush=True)
    names = re.findall(r"^'([^']+)' depends on axioms:", log.getvalue(), re.M)
    assert len(set(names)) == len(names) == requests


def controls(files):
    tests = sorted(p for p in files if p.suffix == ".py"
                   and not p.name.startswith("replay_"))
    assert len(tests) == 43
    for path in tests:
        print(path, flush=True)
        subprocess.run([sys.executable, "-E", "-B", BASE / path], cwd=ROOT, check=True)
    print(f"All {len(tests)} Python controls passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions for this replay")
    sources = inventory()
    prove(sources)
    controls(sources)
