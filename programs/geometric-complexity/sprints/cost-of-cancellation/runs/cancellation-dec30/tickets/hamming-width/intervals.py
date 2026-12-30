"""Test compatible partial words and geodesics, including skipped states.

make() gives a full instance. The two five-bit cases use only the
necessary edge counts, with no claim about simultaneous signed maps.
"""

from fractions import Fraction as F
from itertools import permutations, product
from math import comb

from mixing import make


def partial(strict):
    n, used, q = 5, 3, 12
    cube = range(1 << n)
    unit = 4*n*q
    rows = []

    def cut(values, cost, copies):
        assert cost % copies == 0
        for v in (0, 1):
            rows.extend([([int(x == v) for x in values],
                          [cost//copies*int(x != v) for x in values])]*copies)

    for i in range(used, n):
        cut([x >> i & 1 for x in cube], unit, q)
    demand = unit//2 if strict else unit
    cut([(x % (1 << used)).bit_count() % 2 for x in cube], demand, q)
    for i in reversed(range(1, used)):
        cost = demand + (q if strict else 0)
        state = [((x % (1 << i)).bit_count() % 2, x >> i & 1) for x in cube]
        for s, t in product((0, 1), repeat=2):
            f = [int((a, b) == (s, t)) for a, b in state]
            g = [cost*((a != s)+(b != t))-demand*(a ^ b ^ s ^ t) for a, b in state]
            rows.append((f, g))
        if strict:
            cut([x >> i & 1 for x in cube], unit-cost, 1)
        demand = cost
    if strict:
        cut([x & 1 for x in cube], unit-demand, 1)
    return n, q, rows, unit


def check(n, q, rows, unit):
    cube = range(1 << n)
    r = len(rows)
    pay = {}
    out, inc = [0]*len(cube), [0]*len(cube)
    skipped = 0
    for a, b in product(cube, repeat=2):
        col = [f[a]*g[b] for f, g in rows]
        pay[a, b] = col
        assert min(col) >= 0 and sum(col) == unit*(a ^ b).bit_count()
        if (a ^ b).bit_count() == 1:
            assert sum(x > 0 for x in col) >= q
    for a, z, b in product(cube, repeat=3):
        if (a ^ z) & (z ^ b):
            continue
        for j, (x, y, w) in enumerate(zip(pay[a, z], pay[z, b], pay[a, b])):
            if w > x+y:
                out[a] |= 1 << j
                inc[b] |= 1 << j
                skipped += x == y == 0
    assert all(not (x & y) for x, y in zip(out, inc))
    violations = sum(bool(any(z >> j & 1 for z in out)) for j in range(r))
    counts = [(x | y).bit_count() for x, y in zip(out, inc)]
    radius = min(n, r//(2*q))
    assert sum(F(1, 1 << h) for h in counts) <= sum(comb(n, i) for i in range(radius+1))
    paths = 0
    for a, b in product(cube, repeat=2):
        if (out[a] & inc[b]) or (out[b] & inc[a]) or a == b:
            continue
        bits = [1 << j for j in range(n) if (a ^ b) >> j & 1]
        assert len(bits) <= radius
        for order in permutations(bits):
            taken = set()
            for start, end in ((a, b), (b, a)):
                x = start
                for bit in order:
                    for j, u in enumerate(pay[x, x ^ bit]):
                        if u:
                            assert j not in taken and pay[start, end][j] == u
                            taken.add(j)
                    x ^= bit
                assert x == end
            assert len(taken) >= 2*q*len(bits)
            paths += 1
    print(f"n={n} q={q} r={r} violations={violations} marks={min(counts)}..{max(counts)} "
          f"skipped={skipped} compatible directed paths={paths}")
    return skipped, paths


if __name__ == "__main__":
    for strict in (False, True):
        skipped, paths = check(*partial(strict))
        assert paths and (skipped == 0) == strict
    _, rows, unit = make(2, 2, 2, 2, F(9, 10))
    assert check(4, 2, [(f, g) for _, f, g, _, _ in rows], unit)[0] == 0
