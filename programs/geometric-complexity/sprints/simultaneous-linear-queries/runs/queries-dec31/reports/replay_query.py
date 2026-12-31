"""Rebuild the query theorem from source, including the immutable inputs.

Run with python3 -B from a checkout containing the recorded Git objects,
Lean 4.19.0 and the same built Mathlib dependencies as the repository.
"""
import os
from pathlib import Path
import re
from subprocess import PIPE, check_output, run
from tempfile import TemporaryDirectory


REPORTS = Path(__file__).resolve().parent
ROOT = Path(check_output(["git", "rev-parse", "--show-toplevel"],
                         cwd=REPORTS, text=True).strip())
RUN = REPORTS.parent.relative_to(ROOT)
BASE = "3c37c6027079c26f98b873eb820c34210e9ec46d"
ADDRESS = "52d3832efddadcbab801a26b948cb0cea38712a3"
REVIEW = "abd149c26812e2b05651285c69e6307c2260ebcd"
ASSEMBLY = "b8bca3020934a17561ba9287f2a2fecfe3d11648"
INPUTS = [
    ("SlqFixed", BASE, "tickets/slq-construct/FixedCounts.lean"),
    ("SlqTables", BASE, "tickets/slq-construct/Tables.lean"),
    ("SlqAddress", ADDRESS, "tickets/slq-address/Address.lean"),
    ("SlqBudget", REVIEW, "tickets/slq-check-address/Budget.lean"),
    ("SlqAssembly", ASSEMBLY, "reports/SlqAssembly.lean"),
]
LOCAL = ["SlqSpanning", "SlqComplete", "SlqQuery"]
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
EXPECTED = {"SlqSpanning.chooseRows", "SlqComplete.data", "SlqComplete.full",
            "SlqQuery.model", "SlqQuery.indexed", "SlqQuery.attained",
            "SlqQuery.optimalPolicy", "SlqQuery.rate", "SlqQuery.below",
            "SlqQuery.refutation"}


def compile_sources(work):
    lean = Path.home() / ".elan/bin/lean"
    cwd = ROOT / "lean"
    packages = ROOT.parent / "math/.lake/packages"
    deps = sorted(path for path in packages.glob("*/.lake/build/lib/lean") if path.is_dir())
    if not deps:
        raise RuntimeError("Expected the repository's built Mathlib dependencies")
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, [work, *deps])))
    version = check_output([lean, "--version"], cwd=cwd, env=env, text=True).strip()
    print(version, flush=True)
    if "version 4.19.0," not in version:
        raise RuntimeError("Use the pinned Lean 4.19.0 build")
    for module, sha, path in INPUTS:
        source = check_output(["git", "show", f"{sha}:{RUN}/{path}"], cwd=ROOT)
        (work / (module + ".lean")).write_bytes(source)
    for module in LOCAL:
        name = module + ".lean"
        (work / name).write_bytes((REPORTS / name).read_bytes())
    checked = set()
    for module in [item[0] for item in INPUTS] + LOCAL:
        process = run([lean, f"--root={work}", "-j2", "--trust=0", "-DwarningAsError=true",
                       "-o", work / (module + ".olean"), work / (module + ".lean")],
                      cwd=cwd, env=env, text=True, stdout=PIPE)
        print(process.stdout, end="", flush=True)
        process.check_returncode()
        for name, axioms in re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",
                                       process.stdout):
            unexpected = set(axioms.split(", ")) - ALLOWED
            if unexpected:
                raise RuntimeError(f"Unexpected dependencies for {name} {unexpected}")
            checked.add(name)
    if not EXPECTED <= checked:
        raise RuntimeError(f"Missing theorem reports {EXPECTED - checked}")
    print(f"Checked {len(checked)} distinct axiom reports from {len(INPUTS)+len(LOCAL)} modules")


if __name__ == "__main__":
    scratch = ROOT / ".tasks"
    scratch.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=scratch, prefix="slq-lean-") as directory:
        compile_sources(Path(directory))
