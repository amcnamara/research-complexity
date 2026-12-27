"""Exact finite comparisons for crossed.md. Address zero is bit zero."""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path
import runpy

# The sprint control enumerates *sets* of simultaneously available functions,
# retaining shared ancestors. A repeated function never needs another gate.
tables = lru_cache(None)(
    runpy.run_path(str(Path(__file__).resolve().parents[4] / "control.py"))["tables"]
)


def repeat(f, width, h):
    return sum(f << (i * width) for i in range((1 << h) - 1))


def overrides(d, cost):
    """Packed (before, after) functions from a single optional wire override."""
    width = 1 << d
    ones = (1 << width) - 1
    mask = (1 << (2 * width)) - 1
    wires = frozenset(f | (f << width) for f in tables(d, 0))
    states = {(wires, False)}
    outputs = set()
    for layer in range(cost + 1):
        # Fork one existing wire, keeping *both* its normal and raised copies.
        forked = {(ws | {w | (ones << width)}, True)
                  for ws, used in states if not used for w in ws}
        states |= forked
        nxt = set()
        for ws, used in states:
            outputs.update(ws)
            if layer == cost:
                continue
            more = {mask ^ w for w in ws}
            for a, b in combinations_with_replacement(ws, 2):
                more.update((a & b, a | b))
            nxt.update((ws | {v}, used) for v in more - ws)
        states = nxt
    return {(p & ones, p >> width) for p in outputs}


def exhaustive(d, h, cost):
    width = 1 << d
    fs = tables(d, cost) - (tables(d, cost - 1) if cost else set())
    fs = fs - {0, (1 << width) - 1}
    yes = tables(d + h, cost + h)
    predicted = overrides(d, cost)
    count = good = 0
    for f in fs:
        prefix = repeat(f, width, h)
        for g in range(1 << width):
            actual = (prefix | (g << ((1 << (d + h)) - width))) in yes
            assert actual == ((f, g) in predicted), (d, h, cost, f, g)
            count += 1
            good += actual
    return count, good


def matrix(h, k, d, c):
    n = h + 1 + 2*k + d
    width = 1 << (n - h)
    start = (1 << n) - width
    yes = tables(n, c + k + h)
    cores = tables(d, c) - (tables(d, c-1) if c else set())
    cores = cores - {0, (1 << (1 << d)) - 1}
    def col(t):
        return sum(1 << i for i in range(width) if (i >> d) & t == t)
    guards = {t: col(t) for t in range(1 << (2*k))}
    rows = []
    for bits in product((0, 1), repeat=k):
        a = sum(1 << (2*i + bit) for i, bit in enumerate(bits))
        for core in cores:
            repeated = core | (repeat(core, 1 << d, 2*k+1) << (1 << d))
            rows.append((a, guards[a] & repeated))
    assert len(set(f for _, f in rows)) == len(rows) > 1
    for a, f in rows:
        p = repeat(f, width, h)
        for t, q in guards.items():
            assert ((p | (q << start)) in yes) == (t & a == t)
        for _, g in rows:
            assert ((p | (g << start)) in yes) == (g == f)
        # Every different accepted suffix must be independent of the dummy.
        half = width // 2
        mask = (1 << start) - 1
        for word in yes:
            if word & mask == p:
                tail = word >> start
                assert tail >> half == tail & ((1 << half) - 1)
    return len(rows), len(guards), len(yes)


def test():
    count = good = 0
    for d, h, cmax in [(2, 1, 3), (2, 2, 2), (3, 1, 3), (3, 2, 1)]:
        for c in range(cmax + 1):
            total, passed = exhaustive(d, h, c)
            count += total
            good += passed
    print("Full suffix tests, YES:", count, good)
    for pars in [(1, 1, 2, 1), (2, 1, 2, 0), (1, 2, 2, 0)]:
        print("h,k,d,c:", pars, "rows, guard columns, YES catalogue:", matrix(*pars))


def parameters(n, s):
    """Use ceiling logs for the conservative finite group width and count."""
    h, k = n - n//2, n//32
    d = n - h - 2*k - 1
    c = s - h - k
    ell = c.bit_length() - 1
    r = (ell*ell - 1).bit_length()
    w = 1 << r
    p = ell - 4*(ell-1).bit_length()
    assert p > 0
    b = (w+p-1)//p
    t = c//(b+4)
    a = (t-1).bit_length()
    m, j = t*w, a+r+4
    assert t*(b+3) + 2*w + 2*a+r + b*(1 << p) + 1 <= c
    assert d >= 3*j+3
    wires = j + c + 2
    assert (1 << j) > wires.bit_length() + c*(3*wires*wires).bit_length()
    return m, d-(3*j+3)


def budgets():
    for n in (4096, 8192, 16384, 32768):
        for s in (256*n*(n-1).bit_length(), n*n, 1 << (n//8)):
            m, spare = parameters(n, s)
            print("n, floor log S, floor log m, unused variables:",
                  n, s.bit_length()-1, m.bit_length()-1, spare)


if __name__ == "__main__":
    test()
    budgets()
