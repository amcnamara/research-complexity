"""Exact finite checks of simplex.md. Run with python3 -B -W error."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod
from random import Random

G = range(8)
S = {0, 1, 2, 4}
A = {0, 3, 5, 6}
BITS = [tuple((i & mask).bit_count() % 2 for i in G) for mask in range(1, 8)]
stats = Counter()


def tv(p, q):
    assert sum(p) == sum(q) == 1
    return sum(abs(x-y) for x, y in zip(p, q, strict=True))/2


def incidence():
    planes = [{i for i in G if bit[i] == u} for bit in BITS for u in (0, 1)]
    assert len({tuple(sorted(p)) for p in planes}) == 14
    assert A in planes and S not in planes
    for support in map(set, combinations(G, 4)):
        if support in planes:
            stats["affine planes"] += 1
            continue
        tests = [p for p in planes if len(p & support) == 1]
        assert len(tests) == 4
        assert all(sum(i in p for p in tests) == (1 if i in support else 3) for i in G)
        assert max(len(p & support) for p in planes) == 3
        target = [Fraction(int(i in support), 4) for i in G]
        mix = [Fraction(sum(i not in p for p in tests), 16) for i in G]
        assert tv(target, mix) == Fraction(1, 4)
        stats["affine simplexes"] += 1
    for u, v in combinations(G, 2):
        d = u ^ v
        pivot = d & -d
        forms = [b | (pivot if b & d else 0) for b in (1, 2, 4) if b != pivot]
        assert {i for i in G if all(BITS[l-1][i ^ u] == 0 for l in forms)} == {u, v}
        stats["two-cell fibers"] += 1


def costs(cells, weights):
    """Return the best nonnegative cap ratio in each half for all seven tests.

    Between successive atom sizes the clipped ratio is affine in 1/t.
    Use integers for the numerators and denominators until the last step.
    """
    groups = [[] for _ in G]
    for i, w in zip(cells, weights, strict=True):
        groups[i].append(w)
    totals = [sum(row) for row in groups]
    breaks = []
    for row in groups:
        row.sort()
        f = []
        low = 0
        for j, t in enumerate(row):
            if t and (not j or row[j-1] != t):
                f.append((t, low+(len(row)-j)*t))
            low += t
        breaks.append(f)
    prices = []
    for bit in BITS:
        sums = [0, 0]
        for i in G:
            sums[bit[i]] += totals[i]
        num, den = [0, 0], [1, 1]
        for i in G:
            u = bit[i]
            miss = sums[u]-totals[i]
            for t, a in breaks[i]:
                if (a-miss)*den[u] > num[u]*t:
                    num[u], den[u] = a-miss, t
            stats["cell cap comparisons"] += len(breaks[i])
        prices.append(tuple(Fraction(num[u], den[u]) for u in (0, 1)))
    return prices


def check_product(left, right, joint):
    for f, g, z in zip(left, right, joint, strict=True):
        for u in (0, 1):
            # Keep the actual prices in each half, before replacing by the max.
            assert z[u] <= f[0]*g[u]+f[1]*g[1 ^ u] <= 2*max(f)*max(g)
            stats["product comparisons"] += 1


def arbitrary_products(rng):
    for i, bit in enumerate(BITS):
        k = bit.index(1)
        f = costs([0, k], [1, 1])
        z = costs([0, k, k, 0], [1]*4)
        assert f[i] == (1, 1) and z[i][0] == 2
        check_product(f, f, z)
        stats["sharp factor-two examples"] += 1
    for _ in range(100):
        a = [rng.choice(G) for _ in range(15)]
        b = [rng.choice(G) for _ in range(12)]
        f = [rng.choice((0, 1, 1, 5, 9, 23)) for _ in a]
        g = [rng.choice((0, 1, 2, 8, 17)) for _ in b]
        joint = costs([x ^ y for x in a for y in b], [x*y for x in f for y in g])
        check_product(costs(a, f), costs(b, g), joint)


def central(sizes):
    return prod(comb(n, n//2) for n in sizes)


def check_law(sizes, masks, scores):
    n = sum(sizes)
    words = range(1 << n)
    cells = [sum(((x & m).bit_count() % 2) << i for i, m in enumerate(masks))
             for x in words]
    offset = min(scores)
    f = [1 << (v-offset) for v in scores]
    base = costs(cells, f)
    upper = [[Fraction(), Fraction()] for _ in BITS]
    identity = 0
    for d in words:
        if cells[d]:
            continue
        e = len(words)-1-d
        pair = [f[x]*f[x ^ d] for x in words]
        assert all(pair[x]*pair[0] == pair[x & d]*pair[x & e] for x in words)
        assert all(cells[x ^ d] == cells[x] == cells[x & d] ^ cells[x & e]
                   for x in words)
        sides, counts = [], []
        for mask in (d, e):
            xs = [x for x in words if x & mask == x]
            sides.append(costs([cells[x] for x in xs], [pair[x] for x in xs]))
            counts.append(central([(mask & m).bit_count() for m in masks]))
        identity += prod(counts)
        z = costs(cells, pair)
        check_product(*sides, z)
        for i in range(len(BITS)):
            for u in (0, 1):
                upper[i][u] += z[i][u]
        stats["even cuts"] += 1
    assert identity == central(sizes)**2
    for i in range(len(BITS)):
        for u in (0, 1):
            assert base[i][u]**2 <= upper[i][u]
            assert base[i][u]**2 <= identity*max(1, n-1)
            stats["squared comparisons"] += 1
    stats["score instances"] += 1


def test_laws(rng):
    # Exponents are integers in base two, so rescaling gives integer weights.
    cases = list(product(range(3), repeat=3))
    cases += [(3, 3, 3), (4, 3, 2), (4, 4, 0), (5, 1, 1), (6, 0, 0), (3, 0, 0)]
    for sizes in cases:
        n = sum(sizes)
        masks = [((1 << s)-1) << sum(sizes[:i]) for i, s in enumerate(sizes)]
        check_law(sizes, masks, [0]*(1 << n))
        central_score = [-9*sum(((x & m).bit_count()-s//2)**2
                                for m, s in zip(masks, sizes, strict=True))
                         for x in range(1 << n)]
        check_law(sizes, masks, central_score)
        cross_count = [-5*((x & (masks[0] | masks[1])).bit_count()
                           - (x & masks[2]).bit_count())**2 for x in range(1 << n)]
        check_law(sizes, masks, cross_count)
        for _ in range(2):
            fields = [rng.randrange(-3, 4) for _ in range(n)]
            edges = [(i, j, rng.choice((-3, -2, -1, 1, 2, 3)))
                     for i, j in combinations(range(n), 2)]
            dense = [sum(v for i, v in enumerate(fields) if (x >> i) & 1)
                     + sum(v for i, j, v in edges if (x >> i) & (x >> j) & 1)
                     for x in range(1 << n)]
            check_law(sizes, masks, dense)


def finite_list(n, support, groups):
    """Exact full-word TV via count tuples with both laws uniform inside."""
    counts = list(product(range(n+1), repeat=3))
    card = [prod(comb(n, j) for j in z) for z in counts]
    cells = [sum((v % 2) << (2-i) for i, v in enumerate(z)) for z in counts]
    target = [Fraction(w*int(c in support), 1 << (3*n-1))
              for w, c in zip(card, cells, strict=True)]
    approx = [Fraction() for _ in counts]
    labels = 0
    for group, observation in groups:
        rows = [observation(*z) for z in counts]
        table = Counter()
        for row, c, w in zip(rows, cells, card, strict=True):
            if c in group:
                table[row] += w
        assert all((row in table) == (c in group)
                   for row, c in zip(rows, cells, strict=True))
        assert sum(table.values()) == len(group) * (1 << (3*n-3))
        for z, size in table.items():
            labels += 1
            # (3n+8)ln 2 gives rational weights and exceeds the required strength.
            masses = []
            for x, weight in zip(rows, card, strict=True):
                dist = sum((a-b)**2 for a, b in zip(x, z, strict=True))
                masses.append(Fraction(weight, 1 << ((3*n+8)*dist)))
            coefficient = Fraction(size, 1 << (3*n-1))/sum(masses)
            approx = [a + coefficient*b for a, b in zip(approx, masses, strict=True)]
    assert tv(target, approx) <= Fraction(1, 200)
    stats["finite lists"] += 1
    stats["finite components"] += labels


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable checks")
    incidence()
    arbitrary_products(Random(416))
    test_laws(Random(7301))
    for n in range(1, 6):
        finite_list(n, S, [({0, 1}, lambda x, y, z: (x, y)),
                           ({2, 4}, lambda x, y, z: (x+y, z))])
        finite_list(n, A, [(A, lambda x, y, z: (x+y+z,))])
    for key in sorted(stats):
        print(f"{key} = {stats[key]}")


if __name__ == "__main__":
    main()
