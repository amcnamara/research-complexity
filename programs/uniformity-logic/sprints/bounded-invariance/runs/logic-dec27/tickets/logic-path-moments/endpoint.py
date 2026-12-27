"""Exact leaf checks on a small adaptive tree. This tree tests the bound only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-adaptive"))
from coupling import orbits, reference

pairs = [g for g in orbits(2) if len(g) == 2]
base = reference(2)
assert len(pairs) == 6 and factorial(7) % 63 == 0
ranks = range(63)  # Repeat each code 80 times in a size-two traversal.
tables = tuple(product((0, 1), repeat=len(pairs)))


def run(bits, r):
    """Read the lower matrix of a selected orbit. Include repeated probes."""
    seen = []
    i, v = 0, 0
    for step in range(1, 38):
        seen.append(i)
        v ^= (1-bits[i]) * base[pairs[i][0]]
        if r == 0 and v and step == 1:
            length = 37
        elif step == 1:
            length = 1 + (r+v) % 8
        if step == 2 and r % 5 == 1 and not v:
            break
        if step == length:
            break
        if step % 3:
            i = 1+(r+2*step+3*v+i) % 5
    return 1-2*v, seen


def remainder(a, b, x):
    return sum((-1)**i*comb(b, i)*x**(i+a) for i in range(b+1) if i+a > 2)


def test(t):
    supports = [set().union(*(run(f, r)[1][:t] for f in tables)) for r in ranks]
    frozen = set.intersection(*supports)
    assert frozen == {0} and all(len(s) <= 2**t for s in supports)
    active = [f for f in tables if f[0] == 0]
    overlap = sum(bool((a & b)-frozen) for a in supports for b in supports)
    assert overlap < len(ranks)**2
    q2 = max(Q(sum(len(run(f, r)[1])**2 for r in ranks), len(ranks)) for f in tables)
    leaves, means = {}, {}
    for f in active:
        total = short = paid = long = 0
        for r in ranks:
            v, trace = run(f, r)
            n = len(trace)
            paid += n*n
            total += v
            if n > t:
                long += 1
                continue
            short += v
            key = (r, tuple((i, f[i]) for i in sorted(set(trace)-frozen)))
            assert leaves.setdefault(key, (n, v)) == (n, v)
        assert abs(total-short)*t*t <= long*t*t <= paid <= len(ranks)*q2
        means[f] = Q(short, len(ranks))
    assert any(len(run((0,)*6, r)[1]) > t for r in ranks)
    groups = Counter()
    for (_, fixed), (n, v) in leaves.items():
        a = sum(z for _, z in fixed)
        groups[n, v, a, len(fixed)-a] += 1

    for node in (0, 1, 4, 16):
        x = Q(node, 32*t)
        weights = {f: x**sum(f)*(1-x)**(5-sum(f)) for f in active}
        direct = sum(w*means[f] for f, w in weights.items())
        variance = sum(w*(means[f]-direct)**2 for f, w in weights.items())
        assert variance <= Q(overlap, len(ranks)**2)
        exact = tail = Q(0)
        mass = Counter()
        for (n, v, a, b), count in groups.items():
            m = 1 << (n-1).bit_length()
            y = Q(1, 2*m)
            wt = Q(count, len(ranks))
            ry = y**a*(1-y)**b
            mass[m] += wt*ry
            err = remainder(a, b, x)
            assert abs(err) <= 4*(x/y)**3*ry
            tail += wt*abs(err)
            exact += wt*v*x**a*(1-x)**b
        assert exact == direct and tail <= 32*q2/t**2
        assert all(m*m*w <= 4*q2 for m, w in mass.items())
    print(f"t={t}  max E[T^2]={q2}  leaves={len(leaves)}  overlap={overlap}/3969")


if __name__ == "__main__":
    for t in (2, 4, 8, 16, 32):
        test(t)
    for k in range(3):
        assert -45*0**k + 64 - 20*4**k + 16**k == 0
    assert min(abs(64*a - 40*b + 4*c) for a, b, c in product((-1, 1), repeat=3)) == 20
    print("Quadratic cancellation and all 8 sign choices verified")
