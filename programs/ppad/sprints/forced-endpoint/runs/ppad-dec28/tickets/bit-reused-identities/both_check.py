"""Check updating two sides through a full child at each end."""
from itertools import product
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def check():
    # Coordinate 0 is a retained leaf input, 1 its full output,
    # 2 a parent using that output across the edge, 3 unread.
    bits = list(product(range(2), repeat=4))
    trials = compatible = changed = 0
    for u, v, a, b, e, f in product(bits, bits, range(2), range(2), range(2), range(2)):
        def successor(x):
            return (v[0], x[0] ^ a, x[1] ^ e, x[2])

        def predecessor(y):
            return (u[0], y[0] ^ b, y[1] ^ f, y[2])

        u1 = (u[0], predecessor(v)[1], u[2], u[3])
        v1 = (v[0], successor(u)[1], v[2], v[3])
        u2, v2 = predecessor(v1), successor(u1)
        trials += 1
        if u2[2] == u[2] and v2[2] == v[2]:
            compatible += 1
            assert successor(u2) == v2 and predecessor(v2) == u2
            changed += u2[1] != u[1] and v2[1] != v[1]
    print("both directions", trials, "compatible", compatible, "both children changed", changed)
    assert changed > 0


def compile_both():
    here = Path(__file__).resolve().parent
    prior = here.parent / "bit-leading-length"
    project = next(p / "lean" for p in here.parents if (p / "lean/lean-toolchain").is_file())
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    prefix = subprocess.check_output([lean, "--print-prefix"], cwd=project, text=True)
    binary = Path(prefix.strip()) / "bin/lean"
    subprocess.run([binary, "--version"], check=True)
    with tempfile.TemporaryDirectory() as obj:
        for folder, name in [(prior, "Erase"), (here, "Both")]:
            subprocess.run([binary, "-o", Path(obj) / (name + ".olean"), name + ".lean"],
                           env=dict(os.environ, LEAN_PATH=obj), cwd=folder, check=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    check()
    compile_both()
