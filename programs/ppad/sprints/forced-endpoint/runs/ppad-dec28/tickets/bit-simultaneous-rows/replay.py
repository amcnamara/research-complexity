"""Check the fixed simultaneous-row lemmas with Lean's bundled CaDiCaL and LRAT checker.

Run with Python 3.10+ from the checkout. All Lean sources and proof traces
for the individual instances travel through pipes. No installation is needed
beyond the checkout's Lean toolchain.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]
LEAN = ROOT / "lean"

sys.path.insert(0, str(HERE.parent / "bit-four-excess"))
from signs import kept


def cases():
    """Check the manifest against the sign table, before looking at any samples."""
    for back in ("V&V", "V&v", "V&u"):
        for start in "UV":
            for direct in "UV":
                for row in sorted(kept(back, start)):
                    if back == "V&v" and row == "u&u":
                        continue  # Both orientations proved by the translated counts.
                    yield back, start, direct, row


def literal(x):
    return f"({x.upper()}, {str(x.isupper()).lower()})"


def statement(key):
    back, start, direct, row = key
    return "⟨" + ", ".join((literal(back[2]), start, direct, literal(row[0]),
                             literal(row[2]), str(row[1] == "|").lower())) + "⟩"


def read_samples():
    points = {}
    for line in (HERE / "samples.txt").read_text().splitlines():
        back, start, direct, row, data = line.split(" ", 4)
        key = back, start, direct, row
        if key in points or not re.fullmatch(r"[OPNSATZFBX0-9;, -]+", data):
            raise ValueError(key)
        points[key] = data
    expected = list(cases())
    if len(expected) != 46 or list(points) != expected:
        raise ValueError("Incomplete or misordered sign cases")
    return points


def lean(source):
    base = (HERE / "Window.lean").read_text()
    code = base + "\nopen Simultaneous.Window Simultaneous.Window.Side\n" + source
    r = subprocess.run(["lean", "-s65536", "--stdin"], cwd=LEAN,
                       input=code, text=True, capture_output=True)
    if r.returncode or "sorry" in r.stdout or "error:" in r.stdout:
        raise RuntimeError((r.stderr + r.stdout)[:1800])
    return r.stdout


def trace(executable, formula):
    r = subprocess.run([executable, "--lrat", "--no-binary", "-q", "-", "-"],
                       input=formula, capture_output=True, text=True)
    if r.returncode != 20 or "s UNSATISFIABLE" not in r.stdout:
        raise RuntimeError((r.stderr + r.stdout)[-600:])
    proof = "".join(t for t in r.stdout.splitlines(keepends=True) if t[:1].isdigit())
    if not re.fullmatch(r"[- 0-9d\n]+", proof):
        raise ValueError("Expected text LRAT")
    return proof


def replay():
    points = read_samples()
    prefix = subprocess.check_output(["lean", "--print-prefix"], cwd=LEAN, text=True)
    cadical = Path(prefix.strip()) / "bin" / "cadical"
    print(subprocess.check_output(["lean", "--version"], cwd=LEAN, text=True).strip())
    print("CaDiCaL", subprocess.check_output([cadical, "--version"], text=True).strip())

    totals = []
    names = list(points)
    step = 8
    for i in range(0, len(names), step):
        batch = names[i:i+step]
        pairs = [(statement(key), json.dumps(points[key])) for key in batch]
        raw = lean("".join(f"#eval printCase {case} {data}\n" for case, data in pairs))
        dimacs = raw.split("p cnf ")[1:]
        if len(dimacs) != len(batch):
            raise ValueError("Wrong formula count")
        theorems = []
        for j, ((case, data), part) in enumerate(zip(pairs, dimacs)):
            proof = trace(cadical, "p cnf " + part.strip() + "\n")
            variables, clauses = map(int, part.splitlines()[0].split())
            totals.append((variables, clauses))
            name = f"excluded{i+j}"
            theorems.append(
                f"theorem {name} : History {case} → False :=\n"
                f"  checked {case} {data} {json.dumps(proof)} (by native_decide)\n"
                f"#print axioms {name}\n"
            )
        out = lean("".join(theorems))
        for j, key in enumerate(batch):
            marker = f"'excluded{i+j}' depends on axioms: "
            axioms = [line for line in out.splitlines() if line.startswith(marker)]
            if len(axioms) != 1:
                raise RuntimeError(out[-1600:])
            print(*key, *totals[i+j], axioms[0], flush=True)
    print("cases", len(totals), "total clauses", sum(n for _, n in totals),
          "largest variable and clause counts", *(max(x) for x in zip(*totals)))


if __name__ == "__main__":
    replay()
