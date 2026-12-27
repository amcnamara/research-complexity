"""Small exact tests of the independent tuple review. Run with python3 -B."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def rectangles():
    # Each selection can be extended to a supplier by repeating a marked
    # tuple of singletons. Price all reader-side subsets, mixing columns.
    n, k, s = 4, 3, 2
    choices = [sum(1 << p for p in c) for c in combinations(range(n), s)]
    supports = [sum(a << (j * n) for j, a in enumerate(x))
                for x in product(choices, repeat=k)]
    largest = F(0)
    for block in range(1 << (k * n)):
        d = block.bit_count()
        contain = sum((a & block) == block for a in supports)
        assert F(contain, len(supports)) <= F(s, n) ** d
        largest = max(largest, F(d * contain, k * s * len(supports)))
    assert largest == F(1, n * k)
    print("Rectangle sides:", 1 << (k * n), "largest mass", largest)


def grids():
    # Three columns with two slots and binary contents. Enumerate every
    # event in the ambient cube, with two auxiliary row samples.
    k, s, b, draws = 3, 2, 2, 2
    cube = tuple(product(range(b), repeat=k))
    locations = tuple(product(range(s), repeat=k))
    arrays = tuple(product(range(b), repeat=k * s))
    patterns = tuple(product(range(len(locations)), repeat=draws))
    values = [[cube.index(tuple(x[j * s + p] for j, p in enumerate(v)))
               for v in locations] for x in arrays]
    repeats = []
    h = k * draws
    for a in patterns:
        used = {(j, p) for d in a for j, p in enumerate(locations[d])}
        repeats.append(h - len(used))
    for d in range(h + 1):
        assert sum(r >= d for r in repeats) <= comb(h, d) * draws**d * s**(h-d)
    tests = 0
    for event in range(1 << len(cube)):
        e = event.bit_count()
        win = [[(event >> a) & 1 for a in row] for row in values]
        success = [sum(row) for row in win]
        counts = []
        for a, r in zip(patterns, repeats):
            good = sum(all(row[j] for j in a) for row in win)
            assert good <= e**draws * b**(k*s - h + r)
            counts.append(good)
        assert sum(counts) == sum(v**draws for v in success)
        for cap in range(k + 1):
            bad = sum(r > cap for r in repeats)
            mass = sum(v for v, r in zip(counts, repeats) if r <= cap)
            high = len(patterns) * e**draws * b**(k*s - h + cap)
            assert mass <= high
            for threshold in range(len(locations) + 1):
                dense = sum(v >= threshold for v in success)
                assert dense * max(0, threshold**draws - bad) <= mass
                tests += 1
    print("Grid events:", 1 << len(cube), "threshold checks:", tests,
          "repeat histogram:", dict(sorted(Counter(repeats).items())))


def repeat_patterns():
    # Three draws allow a symbol to occur more than twice in a column.
    k, s, l = 2, 3, 3
    h = k * l
    hist = Counter()
    for a in product(range(s), repeat=h):
        first = {}
        for d, row in enumerate(zip(a[::2], a[1::2])):
            for j, value in enumerate(row):
                first.setdefault((j, value), d)
        hist[h - len(first)] += 1
    for d in range(1, h + 1):
        count = sum(v for r, v in hist.items() if r >= d)
        assert count <= comb(h, d) * l**d * s**(h-d)
    print("Three draws:", dict(sorted(hist.items())))

def insertions():
    # Active universe of six, b=3, another six reserved for padding.
    # Two columns, two slots apiece. Each list has size one and depends
    # on BOTH observed components. Require two simultaneous hits here.
    active = set(range(6))
    cols = (0, 1)
    sets = tuple(map(frozenset, combinations(active, 3)))
    out = {z: sorted(active - z) for z in sets}

    def scores(g, target):
        picks = [sorted(g[j])[(sum(g[1-j]) + sum(g[j]) + j) % 4] for j in cols]
        other = [sorted(g[j])[(sum(g[1-j]) + sum(g[j]) + j + 2) % 4] for j in cols]
        return (int(tuple(picks) == target), int(tuple(other) == target))

    def observe(z, i):
        return tuple(z[j] | {i[j]} for j in cols)

    # Enumerate the reverse experiment: draw the backgrounds first.
    by_array = {}
    for z in product(sets, repeat=2):
        for w in product(*(product(out[a], repeat=2) for a in z)):
            by_array.setdefault(w, []).append(z)
    weight = len(sets)**2 * 3**4
    assert sum(map(len, by_array.values())) == weight
    assert len(by_array) == 6**4
    ambient = oracle = empirical = original = 0
    for w, backgrounds in by_array.items():
        supp = tuple(set(col) for col in w)
        padded = [a | set(range(6, 6 + 2 - len(a))) for a in supp]
        count = len(backgrounds)
        assert all(len(a) == 2 for a in padded)
        assert count == prod(comb(6 - len(a), 3) for a in supp)
        # Conditional on this array every compatible background is equally likely.
        null = Counter()
        real = Counter()
        for z in backgrounds:
            for i in product(*w):  # multiplicity of a repeated slot is essential
                g = observe(z, i)
                assert all(g[j] & padded[j] == {i[j]} for j in cols)
                real[scores(g, i)] += 1
            for i in product(*(out[a] for a in z)):
                null[observe(z, i), i] += 1
        assert sum(null.values()) == count * 9
        assert sum(real.values()) == count * 4
        # Check the full conditional fiber, not just the probability of one hit.
        per_g = Counter()
        a_hits = [0, 0]
        for (g, i), times in null.items():
            assert times == 1
            per_g[g] += times
            for u, v in enumerate(scores(g, i)):
                a_hits[u] += v
        for g, size in per_g.items():
            eligible = tuple((g[j] & supp[j]) or g[j] for j in cols)
            assert size == prod(map(len, eligible))
            assert all(null[g, i] == 1 for i in product(*eligible))
        prob = prod(F(len(a), 3) + (1 - F(len(a), 3)) / 4 for a in supp)
        assert F(max(a_hits), count * 9) <= prob
        ambient += F(max(a_hits), 9)
        # Select the header after two rows, allowing it to depend on both.
        freq = [sum(v[u]*n for v, n in real.items()) for u in cols]
        best = max(freq)
        oracle += F(best, 4)
        tilt = adapted = fresh = 0
        for v, c in real.items():
            for v2, c2 in real.items():
                hits = [v[j] + v2[j] for j in cols]
                u = int(hits[1] > hits[0])
                adapted += hits[u] * c * c2
                fresh += freq[u] * c * c2
                tilt += 2**hits[u] * c * c2
        assert tilt <= sum((count * 4 + f)**2 for f in freq)
        empirical += F(adapted, 32 * count)
        original += F(fresh, 64 * count**2)
    assert empirical > oracle >= original
    print("Background-array pairs:", weight, "distinct arrays:", len(by_array))
    print("Artificial insertions with best header:", ambient / weight)
    print("Adapted / fresh oracle / fresh same header:",
          empirical / weight, oracle / weight, original / weight)


def exponents():
    # Smallest m used in the independent asymptotic proof.
    m = 512
    k = 2**m
    s = k**3 // m
    l = s // 65536
    assert l * 65536 == s and k % 256 == 0
    assert 1 + F(9 - m, 16) <= -F(3*m, 64)
    assert F(10 - 16, 256) == -F(3, 128)
    assert k*l >= 128 and k*l % 256 == 0
    assert F(5*m, 256) - F(m, 32) + F(1, 64) + F(1, k*l) <= -F(m, 128)
    assert F(1, 2**26) - F(1, 65536 * 128) <= -F(1, 2**24)
    assert k**3 >= 2**24 and k >= 4096
    assert F(1,16) + F(128, 2**26) + F(256,4096) < F(1,5)
    print("Exponent checks passed from m=512")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    rectangles()
    grids()
    repeat_patterns()
    insertions()
    exponents()
