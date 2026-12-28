"""Small checks of the full gain, pair extension and fixed-partition bounds."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, log, log2


def gain():
    # Both ends of [r,r/a] must be inside the scale range.
    scales = [F(2)**j for j in range(-6, 13)]
    total = 0
    for r in [F(i, 32) for i in range(1, 65)] + [F(10), F(50)]:
        for a in [F(i, 64) for i in range(1, 33)]:
            exact = [l*r/(l+r) - a*l*r/(a*l+r) for l in scales]
            for l, d in zip(scales, exact):
                assert d == r*(1-a)/((1+r/l)*(1+a*l/r))
                assert 0 <= d <= min(l, r, r*r/(a*l))
                if r <= l <= r/a:
                    assert d >= r/8
            assert sum(r <= l <= r/a for l in scales) >= int(log2(1/a))
            assert r*log(1/a)/16 <= sum(exact) <= 9*r*log(1/a)
            total += 1
    return total


def extend():
    count = 0
    for n in (4, 6, 8):
        cuts = list(map(set, combinations(range(n), n//2)))
        groups = range(4)
        for size in (1, 2):
            for chosen in combinations(groups, size):
                for i, s, v in product(groups, range(n), range(n)):
                    hits = sum(s in b and v not in b and i in chosen for b in cuts)
                    assert F(hits, comb(n-2, n//2-1)) == (i in chosen and s != v)
                    count += 1
    return count


def clique(blocks, m):
    def edge(block, idx):
        p = 2 * (m*block + idx)
        return p, p+1

    rows = []
    for selection in product(range(m), repeat=blocks):
        cell = set()
        table = {}
        for block, i in enumerate(selection):
            cell.update(edge(block, i))
            for j in range(m):
                x, y = edge(block, j)
                table[x], table[y] = int(j < i), int(j <= i)
        assert len(cell) == 2*blocks
        rows.append((cell, table))
    # One exclusion distinct from both supplier symbols can be fixed globally.
    for (a, u), (b, v) in combinations(rows, 2):
        assert any(x != y and u[x] == u[y] != v[x] == v[y] for x in a for y in b)
        assert not any(u[x] != v[x] for x in a & b)
    return comb(len(rows), 2)


def list_probability():
    # Check the estimate by counting all balanced projections, with g = 8.
    groups = range(12)
    projections = [set(a + b) for a in combinations(range(6), 4)
                   for b in combinations(range(6, 12), 4)]
    count = 0
    for q in range(7):
        for probe in combinations(groups, q):
            sides = [{x for x in probe if x//6 == j} for j in range(2)]
            good = sum(any(len(p & a) >= 3 for a in sides) for p in projections)
            assert F(good, len(projections)) <= 2*comb(q, 3)*F(8, 12)**3
            count += 1
    return count


if __name__ == "__main__":
    print("gain estimates and extension checks", gain(), extend())
    print("pair conflicts, singleton control", sum(clique(b, m)
          for b in range(1, 5) for m in range(2, 5)))
    print("list probability checks", list_probability())
