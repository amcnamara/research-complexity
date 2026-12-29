"""Check supplied permutation witnesses and literal plats. No braid search."""

from itertools import permutations
from math import lcm
from pathlib import Path
from runpy import run_path

parent = Path(__file__).resolve().parents[1] / "framed-period" / "replay.py"
ops = run_path(str(parent))
mul, inv, power, frame, reverse, trace, pairs = (
    ops[key] for key in ("mul", "inv", "power", "frame", "reverse", "trace", "pairs")
)


def perm(n, *cycles):
    """Read disjoint cycles with one-based letters."""
    r = list(range(n))
    for row in cycles:
        for a, b in zip(row, row[1:] + row[:1]):
            r[a - 1] = b - 1
    return tuple(r)


def cycles(g):
    left = set(g)
    result = []
    while left:
        i = min(left)
        orbit = []
        while i in left:
            left.remove(i)
            orbit.append(i + 1)
            i = g[i]
        result.append(tuple(orbit))
    return result


def shape(g):
    return sorted(map(len, cycles(g)))


def odd_case(r):
    n = max(5, r)
    extra = [(4, 5)] if r == 3 else []
    a = perm(n, *[(i, i+1) for i in range(1, r, 2)], *extra)
    b = perm(n, *[(i, i+1) for i in range(2, r, 2)], *extra)
    if r > 3 and r % 4 == 3:
        a = mul(a, perm(n, (1, 3)))
        b = mul(b, perm(n, (2, 4)))
    h = mul(a, b)
    assert shape(h) == [1] * (n - r) + [r]
    assert h[r - 1] != r - 1 and a[r - 1] == r - 1
    assert all(a[i] != i for i in range(r - 1))
    return a, b


def even_case(d):
    n = d + 2
    a = perm(n, *[(i, i+1) for i in range(1, n, 2)])
    b = perm(n, *[(i, i+1) for i in range(2, n, 2)], (n, 1))
    a, b = mul(a, perm(n, (1, 5))), mul(b, perm(n, (3, 6)))
    h = mul(a, b)
    assert shape(h) == [2, d] and h[1] == 3 and h[3] == 1
    assert frame(a, power(h, d // 2)) != a
    return a, b


def factors(x):
    """Each output gives the active part of one longitude and its 5-factor."""
    edges = [row for row in cycles(x) if len(row) == 2]
    fours = [row for row in cycles(x) if len(row) == 4]
    n = len(x)
    if fours:
        (row,) = fours
        assert len(edges) % 2
        if len(edges) % 4 == 3:
            edges += [edges[0], edges[0]]
        for edge in edges:
            u = perm(n, (row[0], row[1], edge[0]))
            active = perm(n, row, edge)
            yield active, mul(inv(u), active)
    else:
        spare = next(i + 1 for i, j in enumerate(x) if i == j)
        while edges:
            a, b = edges.pop(), edges.pop()
            u = perm(n, (a[0], b[0], spare))
            active = perm(n, a, b)
            yield active, mul(inv(u), active)


def cap(x, vs):
    """Trace the shared lanes in the connected sum of (sigma_1 sigma_2)^5."""
    s = perm(len(x))
    top, middle = [x], []
    for v in vs:
        p = len(top)
        assert top[-1] == frame(x, s)
        top.append(frame(x, mul(v, s)))
        s = mul(power(v, 2), s)
        top.append(frame(x, s))
        middle += [p, p + 1] * 5
    n = len(top)
    comb = [i for j in range(n - 1) for i in range(j + 2, 2 * n - j)]
    result = trace(pairs(*top), comb + middle + reverse(comb))
    assert result[3] == x
    assert mul(x, power(result[3], 15)) == perm(len(x))


def local(a, b):
    assert shape(a) == shape(b) and lcm(*shape(a)) in (2, 4)
    assert (len(a) - len(cycles(a))) % 2 == 0
    h = mul(a, b)
    order = lcm(*shape(h))
    one = perm(len(a))
    vs = []
    total = one
    for part, v in factors(a):
        u = mul(part, inv(v))
        assert power(u, 3) == power(v, 5) == one
        assert all(part[i] == a[i] or v[i] == i == part[i] for i in range(len(a)))
        total = mul(total, part)
        vs.append(v)
    assert total == a and len(vs) <= len(a)
    if len(a) <= 20:
        cap(a, vs + [one] * (len(a) - len(vs)))
    x, y = a, b
    for i in range(1, order + 1):
        x, y = y, frame(x, y)
        x, y = y, frame(x, y)
        assert mul(x, y) == h
        assert (x == a) == (i == order)


def regular():
    double = perm(5, (1, 2), (3, 4))
    ((_, v),) = factors(double)
    u = mul(double, inv(v))
    group = [g for g in permutations(range(5)) if len(cycles(g)) % 2]
    assert len(group) == 60

    def action(g, right=False):
        return tuple(group.index(mul(h, g) if right else mul(g, h)) for h in group)

    x, y = action(double), action(v)
    cap(x, [y])
    reached = {0}
    while True:
        larger = reached | {g[i] for g in (x, y) for i in reached}
        if reached == larger:
            break
        reached = larger
    assert len(reached) == 60
    deck = {action(g, True) for g in group}
    assert len(deck) == len({c[0] for c in deck}) == 60
    assert all(mul(c, g) == mul(g, c) for c in deck for g in (x, y))
    # The cap factors generate the same group as x,y by the meridian formulas.
    assert mul(action(u), y) == x
    print("regular cap: 60 sheets, 60 commuting translations")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    for r in range(3, 130, 2):
        local(*odd_case(r))
    for d in (4, 8, 16, 32, 64, 128):
        local(*even_case(d))
    print("first return in full twists: 64 odd orders and 6 powers of two")
    print("all cap products and 12 entire connected sums through degree 20")
    regular()
