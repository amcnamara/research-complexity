"""Finite checks of promise-prefix lookup and the two-rank dictionary."""
from itertools import combinations_with_replacement, product
from math import comb
from random import Random
from gates import Net


def forecast(tree, k, c):
    live = [1]
    signs = []
    for i in range(k):
        level = tree[i]
        assert len(level) == len(live)
        neg = [c.put("~", v) for v in level]
        live = [v for f, p, z in zip(live, level, neg)
                for v in (c.put("&", f, z), c.put("&", f, p))]
        signs.append(c.fold("|", live[::2]))
    return signs


def check_prefix():
    rng = Random(12699)
    cases = changes = 0
    for k in range(1, 9):
        c = Net(9)
        # Each node may ask a new positive test. A literal, two-term
        # conjunction or disjunction suffices for this replay.
        tree = [[c.put(rng.choice(["&", "|"]), rng.randrange(2, 11),
                       rng.randrange(2, 11)) for _ in range(1 << i)]
                for i in range(k)]
        old = c.binary()
        signs = forecast(tree, k, c)
        assert len(c.negs) == (1 << k)-1 and not any(c.direct())
        assert c.binary() - old == 3*len(c.negs)-k
        vals = c.evaluate(range(512))
        for x in range(512):
            u = 0
            for i in range(k):
                p = vals[tree[i][u]] >> x & 1
                # No bit at any inactive node is required by the induction.
                changes += sum(1 for j in range(len(tree[i])) if j != u)
                assert vals[signs[i]] >> x & 1 == 1-p
                u = 2*u+p
                cases += 1
    print("Prefix-bit checks and irrelevant node answers:", cases, changes)


def grid():
    # Coordinates 0,...,n-1. Decreasing boundary t assigns y >= t[x].
    counts = patterns = 0
    for n in range(2, 9):
        for h in range(1, min(n, 4)+1):
            side = (n+h-1)//h
            dictionary = {}
            for f in combinations_with_replacement(range(n+1), n):
                t = f[::-1]
                start = []
                for i, y in enumerate(t):
                    if y < n and (not i or y < t[i-1]):
                        start.append((i, y))
                tiles = {}
                for x, y in start:
                    tiles.setdefault((x//h, y//h), []).append((x, y))
                assert len(tiles) <= 2*side-1
                val = 0
                for tile, corners in tiles.items():
                    key = (tile, tuple(corners))
                    if key not in dictionary:
                        dictionary[key] = sum(1 << (x*n+y)
                                              for x, y in product(range(n), repeat=2)
                                              if any(x >= a and y >= b for a, b in corners))
                    val |= dictionary[key]
                assert val == sum(((1 << n) - (1 << y)) << (i*n) for i, y in enumerate(t))
                counts += 1
            assert len(dictionary) <= side*side*comb(2*h, h)
            patterns += len(dictionary)
    print("Staircases by tile size, nonempty dictionary entries:", counts, patterns)


def affine(points, d):
    # Affine dimension by the span of augmented generators.
    span = {0}
    for x in points:
        y = x | 1 << d
        span.update({u ^ y for u in span})
    return max(0, len(span).bit_length() - 2)


def pair(a, b):
    # Bit zero is the shared edge at each vertex.
    return affine({(x >> 1) + 8*(y >> 1) for x in a for y in b if (x ^ y) % 2 == 0}, 6)


def reversal():
    full = list(range(16))
    restricted = list(range(0, 16, 2))
    options = (full, restricted, [0], [1], [3, 4, 5, 6], [], [0, 2, 4])
    n = good = 0
    for a, b, c, d in product(options, repeat=4):
        sa, sb = affine(a, 4)+affine(b, 4), affine(c, 4)+affine(d, 4)
        ma, mb = pair(a, b), pair(c, d)
        s, r, t, u = sa+sb, ma+mb, ma+sb, sa+mb
        assert s+r == t+u
        if s == 15 and r == 12:
            assert (u >= 14) == (t <= 13)
            good += 1
        n += 1
    def ranks(a, c):
        sa, sb = affine(a, 4)+4, affine(c, 4)+4
        ma, mb = pair(a, full), pair(c, full)
        return sa+sb, ma+mb, ma+sb, sa+mb
    assert ranks(full, restricted) == (15, 12, 13, 14)
    assert ranks(restricted, full) == (15, 12, 14, 13)
    print("Four-block inputs, fixed-prefix inputs, two rank witnesses:",
          n, good, ranks(full, restricted), ranks(restricted, full))


if __name__ == "__main__":
    check_prefix()
    grid()
    reversal()
