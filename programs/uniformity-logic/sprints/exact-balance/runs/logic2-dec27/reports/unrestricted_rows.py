"""Finite slice and product-measure controls for the row charge."""
from fractions import Fraction as Q
from math import comb, prod
from pathlib import Path
import runpy

enum = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                          "tickets/l2-prior-panels/exchange.py"))


def derivative():
    checks = 0
    for t in range(1, 5):
        fs = list(enum["monotone"](t))
        for i in range(4, 13):
            p = Q(i, 16)
            mass = [p**h.bit_count() * (1-p)**(t-h.bit_count()) for h in range(1 << t)]
            for f in fs:
                cov = sum(m*y*(x.bit_count()-t*p) for x, (y, m) in enumerate(zip(f, mass)))
                d = sum((f[x | (1 << j)]-f[x])*mass[x]/(1-p)
                        for j in range(t) for x in range(1 << t) if not (x >> j & 1))
                assert p*(1-p)*d == cov
                assert d >= 0 and 4*p*(1-p)*d*d <= t
                checks += 1
    return checks


def exchanges():
    checks = 0
    for n, q in ((32, 16), (64, 16), (64, 32), (128, 32)):
        u, a = 7*n//8, n//(2*q)
        jumps = 0
        for w in range(u//4+a, 3*u//4, 2*a):
            assert n//4 < w + n//16 < 3*n//4
            assert n == 2*q*a
            counts = (u-w-a, a, a, w-a)
            ways = comb(u, w)*comb(w, a)*comb(u-w, a)
            assert ways*prod(c**c for c in counts)*(u+1)**3 >= u**u
            jumps += 1
        assert jumps == 7*q//16
        # All symmetric thresholds telescope on the same restriction.
        for cut in range(n+2):
            steps = sum(int(w+a+n//16 >= cut)-int(w-a+n//16 >= cut)
                        for w in range(u//4+a, 3*u//4, 2*a))
            assert steps in (0, 1)
            checks += 1
    return checks


def crowded():
    # Concentrate reads on one different input per map, plus one shared input.
    n, maps = 1024, 48
    loads = [0]*n
    for j in range(maps):
        for i in range(n):
            for x in {0, j+1, (i+3*j) % n, (i*i+j) % n}:
                loads[x] += 1
    assert max(loads) == maps*n
    fixed = sorted(range(n), key=lambda i: -loads[i])[:n//8]
    remaining = max(loads[i] for i in range(n) if i not in fixed)
    assert remaining*n <= 8*sum(loads)
    return max(loads), remaining


if __name__ == "__main__":
    print("derivatives", derivative(), "thresholds", exchanges(), "maximum reads", crowded())
