"""Independent checks for the reverse bound. Exact integer or rational arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from random import Random

G = range(8)
P = [tuple(i for i in G if (a & i).bit_count() % 2 == b)
     for a in range(1, 8) for b in range(2)]
stats = Counter()


def central(n):
    return comb(n, n//2)


def counts():
    for m in range(251):
        for v in (0, 1):
            total = sum(comb(m, k)*central(k)*central(m-k) for k in range(v, m+1, 2))
            # Ordered central subsets for even k, adjacent sizes for odd k.
            assert total == comb(m, (m-v)//2)*comb(m, (m+v)//2) if m >= v else total == 0
            assert total <= central(m)**2
            stats["mask counts"] += 1
        assert (1 << (2*m)) <= 2*(m+1)*central(m)**2


def price(weights):
    """One atom per cell. The signed test is affine between atom weights."""
    total = sum(weights)
    return max([F()] + [F(2*sum(min(weights[i], t) for i in h if i != z)
                           - total - 2*weights[z], t)
                        for t in set(weights) if t for h in P for z in h])


def balance():
    # At a fixed cap the charge removed by trimming can exceed the clipped loss.
    g = (10, 1, 1, 0, 0, 0, 0, 0)
    trimmed = (2, *g[1:])
    assert price(g) == F(6, 5) and price(trimmed) == 2
    for supp in combinations(G, 4):  # extreme quarter-balanced vectors
        for h in P:
            for z in h:
                e = [2*sum(i ^ j in h for i in supp)-4-4*int(z ^ j in supp) for j in G]
                assert all(x + y <= 0 for x, y in combinations(e, 2))
                stats["opposed score vectors"] += 1
    # Every integer vector of total ten, one atom per cell. Check the renewed
    # test with the original quarter cost after trimming the dominant atom.
    for cuts in combinations(range(1, 18), 7):
        row = [j-i-1 for i, j in zip((0, *cuts), (*cuts, 18), strict=True)]
        assert sum(row) == 10
        if max(row) <= 5:
            continue
        j = row.index(max(row))
        # For a given number of ignored cells discard the largest masses.
        order = sorted(row, reverse=True)
        u = min(F(sum(order[k:]), 4-k) for k in range(4))
        quarter = max(F(x-u, x) for x in row if x)
        row[j] = 10 - row[j]
        assert price(row) <= 2*quarter
        stats["dominant rechecks"] += 1


def laws(sizes, rng):
    n = sum(sizes)
    blocks = [((1 << size)-1) << sum(sizes[:i]) for i, size in enumerate(sizes)]
    words = range(1 << n)
    cells = [sum(((x & b).bit_count() % 2) << j for j, b in enumerate(blocks)) for x in words]
    terms = [1 << i for i in range(n)]
    terms += [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
    # Arbitrary interactions, a count score with ties, and maximizing limits.
    coefs = [rng.choice((-4, -1, 2, 7)) for _ in terms]
    dense = [sum(v for m, v in zip(terms, coefs, strict=True) if x & m == m) for x in words]
    split = [-3*((x & blocks[0]).bit_count() - (x & (blocks[1] | blocks[2])).bit_count())**2
             for x in words]
    for score in (dense, split):
        small, large = min(score), max(score)
        yield blocks, cells, [1 << (v-small) for v in score]
        yield blocks, cells, [int(v == large) for v in score]


def paired(sizes, blocks, cells, f, t):
    words = range(len(f))
    full, clip = [0]*8, [0]*8
    for i, w in zip(cells, f, strict=True):
        full[i] += w
        clip[i] += min(w, t)
    charged = [[0]*8 for _ in G]
    hit = [[0]*8 for _ in G]
    for mask, v in enumerate(cells):
        paired_weights = [w*f[x ^ mask] for x, w in enumerate(f)]
        for i, w in zip(cells, paired_weights, strict=True):
            charged[v][i] += w
            hit[v][i] += min(w, t*t)
        if not v:
            continue
        for j in range(3):
            if not (v >> j & 1):
                continue
            # Condition on the exact signs of one changed block. Each of
            # the four unordered pairs then means a specific two-bit label.
            pivot = blocks[j]
            budget = t*t
            for k, block in enumerate(blocks):
                if k != j:
                    budget *= central((mask & block).bit_count())*central((~mask & block).bit_count())
            totals, gains = Counter(), Counter()
            for x, w in enumerate(paired_weights):
                key = x & pivot
                i = cells[x]
                totals[key] += w
                gains[key, min(i, i ^ v)] += w + min(w, t*t)
            assert len(totals) == 1 << sizes[j]
            assert len(gains) == len(totals)*(1 << sum(r > 0 for k, r in enumerate(sizes) if k != j))
            assert all(val - totals[key] <= budget for (key, _), val in gains.items())
            stats["restricted tests"] += len(gains)
            stats["changed block choices"] += 1

    for v, i in product(G, repeat=2):
        assert charged[v][i] == full[i]*full[i ^ v]
        assert hit[v][i] >= clip[i]*clip[i ^ v]
    b2 = prod(central(n)**2 for n in sizes)
    for v in G[1:]:
        for j in range(3):
            if not v >> j & 1:
                continue
            n = sizes[j]
            for i in G:
                if i >= i ^ v:
                    continue
                y = 2*clip[i]*clip[i ^ v] - sum(charged[v][k] for k in G if k not in (i, i ^ v))
                if n:
                    assert y*central(n)**2 <= t*t*(1 << (2*n-1))*b2
                else:
                    assert y == 0
                stats["oriented pair sums"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    counts()
    balance()
    rng = Random(317)
    for lengths in ((0, 0, 0), (1, 0, 4), (2, 3, 0), (1, 2, 3), (3, 3, 2), (3, 3, 3)):
        for blocks, cells, f in laws(lengths, rng):
            for t in sorted({1, max(f)//2 + 1}):
                paired(lengths, blocks, cells, f, t)
                stats["systems and caps"] += 1
    print(dict(stats))
