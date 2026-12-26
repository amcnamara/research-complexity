"""Recheck the designated parent bytes and only the single-family controls.

Run from the repository root with Python 3 and Lean 4.19.0.
"""
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import runpy
import subprocess as sp
from tempfile import TemporaryDirectory

from controls import monotone_tables

PIN = "c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9"
RUN = "programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25"
HASHES = {
    "Copies.lean": "6fd5a4d43c6bbcf04e0fabd48a293c8d7db9af70a4987443216d958cdb33b541",
    "Groups.lean": "e9d80a93e37742f3964c22d67aa9188d70c4b0f3b11058531ae5fc8f4b74a36b",
    "Span.lean": "00bb1358c0f68d755dfc71cbee0e9254970c1a8c07fc6614f29283785f983a13",
    "check.py": "8404a9abccd85fec24abd24796e89a35481656456ed3ae29a5d3f28673de3952",
    "copies.md": "2d6e8578fe32869e51998db082e1fab694540734556145a0b4ffde6d8bdffe82",
    "family.md": "2627ac6bd2e0458abc37bec59e988062809fb2494426f54129a97ea22d8c6d48",
    "layers.md": "411eff60746a46cbee3bf647ab8c56b881c375c1752b7f2331d5155c224ced4d",
    "result.md": "d8a121786e2784173f7d7e86220b588d355968f766da7ae5f133f9e1a6926726",
    "neg-synth-margin.json": "559975fd9ad5483ee4116f3a510ae9d89d945246f28251913148f095afa86309"
}


def replay():
    with TemporaryDirectory() as tmp:
        for name, digest in HASHES.items():
            folder = "results" if name.endswith(".json") else "tickets/neg-synth-margin"
            data = sp.check_output(["git", "show", f"{PIN}:{RUN}/{folder}/{name}"])
            if sha256(data).hexdigest() != digest:
                raise ValueError(name)
            if name in {"Groups.lean", "check.py"}:
                (Path(tmp) / name).write_bytes(data)
        print("pin digests", len(HASHES), flush=True)
        # check.py contains other controls. Invoke only the assigned groups().
        runpy.run_path(str(Path(tmp) / "check.py"))["groups"]()
        sp.run([str(Path.home() / ".elan/bin/lean"), "+leanprover/lean4:v4.19.0",
                "--trust=0", "-DwarningAsError=true", str(Path(tmp) / "Groups.lean")],
               check=True)


def guard():
    cases = 0
    for m in range(1, 5):
        for f in monotone_tables(m):
            if f & 1:
                continue
            data = (1 << m)-1

            def value(mask):
                z = (mask >> (m+1)) & 1
                return (f >> (mask & data) & 1) or (z and (mask & ((1 << (m+1))-1)) != 0)
            for x in range(1 << m):
                assert value(x) == value(x | (1 << m)) == f >> x & 1
            assert not value(0) and not value(1 << (m+1))
            for i in range(m+1):
                assert value((1 << i) | (1 << (m+1)))
            assert not value(1 << m) and value(3 << m)
            cases += 1
    return cases


def unequal():
    cases = 0
    for widths in ((1, 2, 3), (2, 5, 7), (1, 2, 4, 8), (2, 3, 4, 5, 6)):
        count = 1 + sum(b-1 for b in widths)
        depth = (count-1).bit_length()
        for scores in product(*(range(2*b) for b in widths)):
            even, odd = [], []
            for b, s in zip(widths, scores):
                even.extend(s >= k for k in range(2, 2*b, 2))
                odd.extend(s >= k for k in range(1, 2*b, 2))
            even.sort(reverse=True)
            odd.sort(reverse=True)
            picked = 0
            for d in reversed(range(depth)):
                index = picked + (1 << d)
                if index <= len(even) and even[index-1]:
                    picked = index
            assert picked == sum(s//2 for s in scores)
            assert odd[picked] == any(s & 1 for s in scores)
            cases += 1
    return cases


def counts():
    total = 0
    for b in (1, 2, 8, 64, 512):
        for d in range(1, 33):
            assert sum(comb(b*d-1, i) for i in range(d+1)) <= (4*b)**d
            total += 1
    return total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    replay()
    print("pinned guard, unequal score tuples, rectangular counts", guard(), unequal(), counts())
