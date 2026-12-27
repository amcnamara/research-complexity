"""Check the input-specific charge with exact counts on adaptive toy trees."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path"))
from encoding import relabel


def reference(u):
    """Vertex pairs (0,1), (2,3), ..., with the last vertex fixed for odd u."""
    p = tuple(i ^ 1 if (i ^ 1) < u else i for i in range(u))
    return [int(x < relabel(u, x, p)) for x in range(1 << (u*u))]


def orbits(u):
    unseen = set(range(1 << (u*u)))
    while unseen:
        x = min(unseen)
        group = {relabel(u, x, p) for p in permutations(range(u))}
        unseen -= group
        yield sorted(group)


def test_source():
    for u in (2, 3, 4):
        f = reference(u)
        groups = list(orbits(u))
        b = Q(1, 1 << (u*u//2))
        assert 1-2*Q(sum(f), len(f)) == b
        S = Q(0)
        for group in groups:
            excess = sum(1-2*f[x] for x in group)
            assert excess >= 0 and len(group) <= factorial(u)
            S += Q(excess**2, len(group)*len(f))
        assert 0 <= S <= b
        print(f"u={u}, {len(groups)} orbits, S0={S}, fixed fraction {b}")


def run(f, rank):
    """A shared query, a branch by answer, then a rare long adaptive transcript."""
    seen = []

    def read(i):
        seen.append(i)
        return f[i]

    first = read(1)
    if rank % 7 and read((rank+first) % 16):
        return first, seen
    y = read(8 if first else 6)
    if not rank % 31:
        for j in range(87):
            y ^= read((j+3*y+5*first) % 16)
            if j > 12 and not first and not y:
                break
    return y ^ first, seen


def test_all():
    base = reference(2)
    ranks = range(97)
    paths = [run(base, r) for r in ranks]
    prices = [sum(trace.count(i) for _, trace in paths) for i in range(16)]
    reads = sum(prices)
    assert reads == sum(len(trace) for _, trace in paths)
    assert max(len(t) for _, t in paths) > 12
    bias = sum(1-2*b for b, _ in paths)
    # Any answer change needs a first changed query on the original transcript.
    both = 0
    for f in product((0, 1), repeat=16):
        out = [run(f, r)[0] for r in ranks]
        for (b, trace), y in zip(paths, out):
            assert b == y or any(base[i] != f[i] for i in trace)
        other = sum(1-2*y for y in out)
        price = sum(c for i, c in enumerate(prices) if base[i] != f[i])
        assert abs(abs(bias)-abs(other)) <= abs(bias-other) <= 2*price
        both += int(bias*other < 0)
    assert both > 0
    print(f"65536 tables, {both} sign reversals, baseline cost {reads}/97")


def prefixes():
    """Charge the cheaper side in every orbit and verify every greedy prefix."""
    for u in (2, 3, 4):
        f = reference(u)
        n = len(f)
        prices = [((x*71+13) % 101)**2 if x % 7 else n*n for x in range(n)]
        groups = []
        for O in orbits(u):
            v = sum(f[x] for x in O)
            gain = Q(4*v*(len(O)-v), len(O)*n)
            charge = min(sum(prices[x] for x in O if f[x] == b) for b in (0, 1))
            if gain:
                groups.append((charge/gain, charge, gain))
        L = sum(g for _, _, g in groups)
        total = sum(prices)
        c = s = 0
        for _, charge, gain in sorted(groups):
            c += charge
            s += gain
            assert 2*c*L <= s*total and gain <= Q(factorial(u), n)
        assert s == L
        print(f"u={u}, {len(groups)} greedy prefixes")


if __name__ == "__main__":
    test_source()
    prefixes()
    test_all()
