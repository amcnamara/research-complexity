"""Small exact replays for the label-by-label restriction in BankRows."""
from itertools import combinations, product
from math import comb
from random import Random


def atoms(p=3, length=3):
    # On the standard conditional product lift the four slots for a pair
    # are the masses of states 00, 01, 10, 11 in that label.
    words = list(product(range(2), repeat=length))
    edges = list(combinations(range(length), 2))
    columns = {(j, x): {(j, a, b, x[a], x[b]) for a, b in edges}
               for j in range(p) for x in words}
    count = 0
    for q in product(words, repeat=p):
        deleted = set()
        active = set().union(*columns.values()) - set().union(
            *(columns[j, x] for j, x in enumerate(q)))
        for j, y in enumerate(q):
            assert active.isdisjoint(deleted)
            for x in words:
                col = columns[j, x] & active
                for a, b in edges:
                    # The coefficients for all labels are set by q alone.
                    v = sum(u*v - q[k][a]*q[k][b]
                            for k, c, d, u, v in col if (c, d) == (a, b))
                    assert v == x[a]*x[b] - y[a]*y[b]
                    count += 1
            deleted |= columns[j, y]
        assert len(deleted) == p*len(edges)
    print("pair differences", count)


def degrees():
    # Exhaust the subsets of the three-bit cube, viewed as Boolean functions.
    words = list(product(range(2), repeat=3))
    count = 0
    for mask in range(1, 256):
        values = [(mask >> i) & 1 for i in range(8)]
        for bit in (1, 2, 4):
            for i in range(8):
                if i & bit:
                    values[i] -= values[i ^ bit]
        r = max(sum(x) for x, v in zip(words, values) if v)
        assert mask.bit_count() * (2**r) >= 8
        count += 1
    print("degrees", count)


def branches():
    # Synthetic masks can overlap arbitrarily. Keep only paths for which
    # the low-cost alphabet fails to shatter d coordinates at each prefix.
    rng = Random(180002)
    words = list(range(8))
    p, length, d = 7, 3, 2
    v = sum(comb(length, j) for j in range(d))
    trials = kept = 0
    for b, t in [(5, 2), (7, 3), (8, 3), (9, 4)]:
        bound = sum(comb(p, j) * 8**j * v**(p-j)
                    for j in range(min(p, b//(t+1))+1))
        assert bound < 8**p
        for _ in range(60):
            def mask(x):
                width = rng.randrange(t+1, b+1) if x >= 3 else int(x == 2)
                return sum(1 << i for i in rng.sample(range(b), width))
            table = [[mask(x) for x in words] for _ in range(p)]
            def visit(j, used, paid):
                assert paid*(t+1) <= used.bit_count() <= b
                if j == p:
                    return 1
                cost = [(u & ~used).bit_count() for u in table[j]]
                cheap = [x for x in words if cost[x] <= t]
                if any(len({x & m for x in cheap}) == 4 for m in [3, 5, 6]):
                    return 0
                assert len(cheap) <= v
                return sum(visit(j+1, used | u, paid + (cost[x] > t))
                           for x, u in enumerate(table[j]))
            paths = visit(0, 0, 0)
            assert paths <= bound
            trials += 1
            kept += paths
    assert kept
    print("trees", trials, "retained paths", kept)


def padding(p=3, length=3):
    words = list(product(range(2), repeat=length))
    masks = [set() for _ in range(p*length)]
    tests = 0
    for q in product(words, repeat=p):
        for d in range(length):
            e = (d+1) % length
            for omitted in range(p):
                supported = set()
                for j, x in product(range(p), words):
                    # Explicit McCormick and XOR computations at the vertex.
                    v = 0
                    for a in range(p):
                        t = int(a == j)
                        u = t*x[d]
                        z = t*q[a][d]
                        m = abs(u-z)
                        assert max(0, t+q[a][d]-1) == z == min(t, q[a][d])
                        assert m == min(u+z, 2-u-z)
                        assert max(0, m+x[e]-1) == m*x[e] == min(m, x[e])
                        if a != omitted:
                            v += m*x[e]
                    assert v == int(j != omitted and x[d] != q[j][d] and x[e])
                    if v:
                        supported.add((j, x))
                    tests += 1
                assert len(supported)*4 == (p-1)*len(words)
                masks[d*p+omitted].add(frozenset(supported))
    assert all(len(m) == 2**(p-1) for m in masks)
    print("padding", tests, "patterns per row", len(masks[0]))


if __name__ == "__main__":
    atoms()
    degrees()
    branches()
    padding()
