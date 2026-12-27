"""Replay this ticket's checks with the repository Lean toolchain."""

from itertools import product
import os
from pathlib import Path
import shutil
import subprocess
import sys

from check import answer, scan


HERE = Path(__file__).resolve().parent


def coins():
    # Verify success on each word over the four equally likely guesses
    # and fallback draws. The mismatching branch is allowed a random bit
    # only after checking the entire well-formed word.
    count = 0
    for m in (2, 4, 6):
        for bits in product(range(2), repeat=2*m+1):
            x, y, b = bits[:m], bits[m:2*m], bits[-1]
            word = (1,)*m + (0,) + bits
            want = answer(x, y, b)
            returns = [scan(word, g) if g == b else z
                       for g, z in product(range(2), repeat=2)]
            assert returns.count(want) == 3
            count += 1
    print("words with success exactly 3/4", count, flush=True)


def signed():
    # Both endpoint patterns and internal signs are arbitrary. For each
    # signed row mask the best signed column mask aligns each column
    # with its row sum. Check both the energy and the discrepancy bound.
    seen = 0
    for t in range(4):
        n = 1 << t
        for weights in product((-1, 0, 1), repeat=n):
            cols = [sum(w * (-1)**((u & v).bit_count())
                        for u, w in enumerate(weights)) for v in range(n)]
            assert sum(x*x for x in cols) == n*sum(w*w for w in weights)
            assert sum(map(abs, cols))**2 <= n**3
            seen += 1
    print("signed row masks through three crossing bits", seen, flush=True)


def main():
    for source in ("check.py", "layout.py"):
        subprocess.run([sys.executable, "-EB", HERE/source], cwd=HERE, check=True)
    coins()
    signed()
    root = Path(subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
    lean = Path(os.environ.get("ELAN_HOME", Path.home() / ".elan")) / "bin/lean"
    if not lean.exists():
        lean = shutil.which("lean")
        if not lean:
            raise SystemExit("Install the toolchain named in lean/lean-toolchain.")
    subprocess.run([lean, "--version"], cwd=root / "lean", check=True)
    subprocess.run([lean, "-t", "0", "-DwarningAsError=true", HERE/"Route.lean"],
                   cwd=root / "lean", check=True)
    subprocess.run(["node", "graph/github_math.cjs", *sorted(HERE.glob("*.md"))],
                   cwd=root, check=True)


if __name__ == "__main__":
    main()
