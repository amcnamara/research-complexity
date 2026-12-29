"""Verify synthetic local costs, then compile the finite Lean arguments."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import shutil
import subprocess
import sys


def local():
    # Per weak name count assignment, mixed slots and eligibility.
    # A and I can vary independently of the layout of total slots
    # subject to the local counts. Omit blocks with no eligible child.
    total = extended = right = low = 0
    for w in range(2, 11):
        children = [(t, 0, True) for t in range(2*w+1)]
        children += [(t, t, True) for t in range(w+1)]
        children += [(t, 0, False) for t in range(w+1)]
        children += [(t, t, False) for t in range((w+1)//2+1)]
        for d in (1, 2):
            W = d*w
            for fields in product(children, repeat=d):
                t = sum(f[0] for f in fields)
                b = sum(f[1] for f in fields)
                eligible = all(f[2] for f in fields)
                # For zero assignments use the full-child case if
                # ambiguous. Zero slots are harmless for all bounds.
                ordinary = eligible and b == 0
                if not ordinary and d == 1:
                    assert t <= w
                for local in range((2-d)*w+1):
                    for a in range(t+local+1):
                        inactive = t+local-a
                        e = max(0, a-2*w) if ordinary else 0
                        slack = 2*w+4*W+e-2*t-a-b
                        assert slack >= 0
                        total += 1
                        if ordinary:
                            q = 2*w+e-a
                            r = 2*W-t
                            loss = (2-d)*w-local
                            assert slack == q+2*r
                            assert W+q == inactive+loss+r+e
                            assert inactive <= 2*w+q
                            if a <= w//3:
                                assert 2*W+inactive <= 4*slack+4*(w//3)
                                low += 1
                        else:
                            need = 2*W+inactive-4*slack-b
                            if d == 1:
                                assert slack >= w+inactive
                            if need <= 0:
                                continue
                            assert d == 2 and eligible and b and t > 2*w
                            # In one case the leaf is full and any
                            # active excess is charged by the lemma.
                            assert need <= 3*max(0, a-2*w)
                            extended += 1
                            # In the other case spend one opposite
                            # row of at least w slack.
                            assert need <= 3*w
                            right += need == 3*w
    assert right and low
    print(total, "row counts,", low, "low checks,", extended,
          "needing an extra term,", right, "tight at opposite cost w")
    M = Fraction(20, 11)
    assert 120 == 66*M and 2*M - Fraction(18, 5) == Fraction(2, 55)
    assert 4*M - 6 == Fraction(14, 11)
    print("length", 2*M, "improvement", 2*M-Fraction(18, 5))


def replay():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    here = Path(__file__).resolve().parent
    local()
    for script in ("switch_check.py", "fragment.py"):
        subprocess.run([sys.executable, "-B", script], cwd=here, check=True)
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    project = next(p / "lean" for p in here.parents if (p / "lean/lean-toolchain").is_file())
    for file in ("Selector.lean", "Charge.lean"):
        subprocess.run([lean, here / file], cwd=project, check=True)


if __name__ == "__main__":
    replay()
