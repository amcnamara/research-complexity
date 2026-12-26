"""Reproduce the scoped CHECK from the checkout, with assertions enabled.

Use Python 3.10+, Lean 4.19.0, and a built project with the Mathlib pin
below. Set MATHLIB_PROJECT to change the default project, ../math.
"""
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PARENT = "36e454eadc45980861efc7439745d05f1ac1a491:programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-advantage/"
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"
SOURCES = {
    "universal.md": "83e4996989d3bcee0e2a39d9de336306f9382023fe693a910841d5537f2e84f7",
    "calibration.md": "5ef81c2390e7dbe9bfbe9ef39fb24078bdd9cd7f3fd656731e6b8c018d1b11ea",
    "Grid.lean": "2464881c4cb5ea55283ea421cec71ae4e143d22333fbb0342aa6152eb4887c8a",
}


def replay(temp):
    for name, expected in SOURCES.items():
        data = sp.check_output(["git", "show", PARENT+name])
        assert sha256(data).hexdigest() == expected, name
        if name.endswith(".lean"):
            (temp/name).write_bytes(data)
    print("parent statements and grid checks match", flush=True)
    for script in ("gates.py", "controls.py"):
        sp.run([sys.executable, "-B", str(HERE/script)], check=True)

    env = os.environ.copy()
    env["PATH"] = str(Path.home()/".elan/bin")+os.pathsep+env["PATH"]
    env.pop("LEAN_PATH", None)
    project = Path(env.get("MATHLIB_PROJECT", "../math")).resolve()

    def out(*cmd):
        return sp.check_output(cmd, cwd=project, env=env, text=True).strip()

    lib = ".lake/packages/mathlib"
    assert out("git", "-C", lib, "rev-parse", "HEAD") == MATHLIB
    assert not out("git", "-C", lib, "status", "--porcelain", "--untracked-files=no")
    paths = out("lake", "env", "printenv", "LEAN_PATH").split(os.pathsep)
    env["LEAN_PATH"] = os.pathsep.join(p for p in paths if p and
                                      (project/p).resolve() != project/".lake/build/lib/lean")
    version = out("lean", "--version")
    assert "version 4.19.0," in version
    print(version, flush=True)
    reports = 0
    for directory, name, count in ((HERE, "Tape", 7), (HERE, "Grid", 6),
                                    (HERE, "Copies", 4), (HERE, "Direct", 4),
                                    (HERE, "Mean", 8),
                                    (temp, "Grid", 4)):
        output = out("lean", "--trust=0", "-DwarningAsError=true", "-j", "3",
                     "--root="+str(directory), str(directory/(name+".lean")))
        print("parent" if directory == temp else "review", name, output, sep="\n", flush=True)
        assert output.count("depends on axioms:") + output.count("does not depend on any axioms") == count
        for axioms in re.findall(r"depends on axioms: \[([^\]]*)\]", output):
            assert set(axioms.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"}
        assert "sorry" not in output
        reports += count
    print("checked axiom reports", reports)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    with TemporaryDirectory() as directory:
        replay(Path(directory))
