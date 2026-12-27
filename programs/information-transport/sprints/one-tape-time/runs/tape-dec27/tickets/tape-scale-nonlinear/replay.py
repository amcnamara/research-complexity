"""Exact finite checks of the nonlinear transfer, walk and adverse cases.

The small dimensions are for individual identities. They do not plug
into the asymptotic gate budgets or simulate the complete tape model.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod


def sign(bits):
    return 1 - 2 * (bits.bit_count() % 2)


def bit(x, i):
    return (x >> i) & 1


def grid_test():
    # Work in integer units. Compare square roots by squaring twice.
    cases = 0
    for h, q in product((128, 256, 512), (16, 32, 64)):
        for y in range(-h, h + 1):
            dist = h - abs(y)
            a = dist // q
            da, db = h - abs(y + a), h - abs(y - a)
            assert min(da, db) >= 0
            scale = Fraction(1)
            if dist >= 2 * q:
                scale -= Fraction(1, 32 * q * q)
            slack = 4 * scale**2 * dist - da - db
            assert slack >= 0 and slack**2 >= 4 * da * db
            cases += 1
    return cases


def tiny_walk():
    # Even parity on four coordinates is exactly three-wise independent.
    # Distribution after all paths and independent rounding, before and
    # after suppressing masks with two or more disagreements.
    h, q, steps = 256, 64, 3
    increments = [x for x in range(16) if sign(x) == 1]
    raw, kept, flips = Counter(), Counter(), Counter()
    for seq in product(increments, repeat=steps):
        y = [0] * 4
        for inc in seq:
            for i in range(4):
                y[i] += (1 - 2 * bit(inc, i)) * ((h - abs(y[i])) // q)
        signs = sum(int(v < 0) << i for i, v in enumerate(y))
        for x in range(16):
            weight = prod(h + (1 - 2 * bit(x, i)) * v for i, v in enumerate(y))
            changes = x ^ signs
            flips[changes] += weight
            raw[x] += weight
            kept[x if changes.bit_count() < 2 else signs] += weight
    total = (len(increments)**steps) * (2*h)**4
    assert sum(raw.values()) == sum(kept.values()) == sum(flips.values()) == total
    one = sum(v for x, v in flips.items() if x & 1)
    for mask in range(1, 15):
        size = mask.bit_count()
        both = sum(v for x, v in flips.items() if x & mask == mask)
        assert both * total**(size-1) == one**size
    bad = sum(v for x, v in flips.items() if x.bit_count() >= 2)
    assert 0 < bad < total and bad * total <= 6 * one**2
    assert sum(abs(kept[x] - raw[x]) for x in range(16)) <= 2 * bad

    monomials = [sum(int(x & mask == mask) << x for x in range(16))
                 for mask in range(16) if mask.bit_count() <= 2]
    polynomials = [0]
    for term in monomials:
        polynomials += [old ^ term for old in polynomials]
    assert len(set(polynomials)) == 2048
    for p in polynomials:
        val = [1 - 2 * bit(p, x) for x in range(16)]
        ideal = sum(raw[x] * val[x] for x in range(16))
        actual = sum(kept[x] * val[x] for x in range(16))
        assert abs(ideal - total * sum(val) // 16) * 8 <= steps * total
        assert abs(ideal - actual) <= 2 * bad
    return kept, total


def atoms(law, total):
    # A biased output on a uniform input. The bound compares two laws.
    def output(x):
        return (x & 3) | ((bit(x, 2) & bit(x, 3)) << 2)

    base = Counter(output(x) for x in range(16))
    assert min(base.values()) == 1 and max(base.values()) == 3
    count = 0
    for translation in range(16):
        delta = Counter()
        for x, weight in law.items():
            delta[output(x ^ translation)] += weight - total // 16
        errors = [sum(sign(m & y) * delta[y] for y in range(8)) for m in range(8)]
        assert errors[0] == 0
        for y in range(8):
            assert 8 * delta[y] == sum(sign(m & y) * errors[m] for m in range(8))
            assert abs(8 * delta[y]) <= 7 * max(map(abs, errors))
            count += 1
    return count


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def collapse():
    # Degree at most two on four positions. The prescribed zero set
    # contains every point of weight at most one.
    terms = [i for i in range(16) if i.bit_count() <= 2]
    rows = [sum(int(x & mask == mask) << j for j, mask in enumerate(terms))
            for x in range(16)]
    for v in range(16):
        assert rank(rows[v ^ i] for i in terms) == len(terms)
    for points in range(1 << 16):
        dim = rank(rows[i] for i in range(16) if bit(points, i))
        assert 16 * dim >= points.bit_count() * len(terms)
    vanishing = [p for p in range(1 << len(terms))
                 if all(sign(p & rows[i]) == 1 for i in (0, 1, 2, 4, 8))]
    classes = Counter(tuple(sign(p & row) for p in vanishing) for row in rows)
    assert max(classes.values()) * len(terms) <= 16 * 6
    bias = {p: sum(sign(p & row) for row in rows) for p in vanishing}
    assert sum(v*v for v in bias.values()) == len(vanishing) * sum(
        k*k for k in classes.values())
    count = 0
    for p, q in product(vanishing, repeat=2):
        costs = bias[p]**2 + bias[q]**2 + bias[p ^ q]**2
        if costs > 3 * sum(k*k for k in classes.values()):
            continue
        dist = Counter((sign(p & row), sign(q & row)) for row in rows)
        assert dist[1, 1] >= 5
        for x, y in product((-1, 1), repeat=2):
            assert (4 * dist[x, y] - 16)**2 <= 3 * costs
        count += int(max(dist.values()) <= 8)
    assert count > 0
    return len(vanishing), len(classes), count


def patch():
    # Two rows, eight coarse columns, one fine bit. Two column bits
    # accompany the row in the key. Check every marked set of size four.
    collisions = clean = 0
    for marked in combinations(range(32), 4):
        counts = Counter(x >> 2 for x in marked)
        special = {x for x in marked if counts[x >> 2] > 1}
        assert len(special) <= sum(z * (z - 1) for z in counts.values())
        fine = {x >> 2: x & 1 for x in marked if x not in special}
        rows = [[], []]
        for x in marked:
            if x not in special:
                rows[x >> 4].append((x >> 1) & 7)
        groups = [[cols[i:i+3] for i in range(0, len(cols), 3)] for cols in rows]
        out = {x for x in range(32)
               if any((x >> 1) & 7 in group for group in groups[x >> 4])
               and fine.get(x >> 2, 0) == x & 1}
        assert out | special == set(marked)
        if special:
            collisions += 1
        else:
            clean += 1
    return clean, collisions


def weighting():
    # Every next error can be placed at one of the light positions.
    # Enumerate all histories allowed by the multiplicative bound.
    b, t, length = 8, 5, 8
    assert b**((t+1)//2) > length * 2**t
    good = 0
    for errors in product(range(length), repeat=t):
        weights = [1] * length
        for i in errors:
            if b * weights[i] > sum(weights):
                break
            weights[i] *= b
        else:
            assert max(Counter(errors).values()) <= t//2
            good += 1
    assert good > 0
    return good


def grouping():
    # The positions of three queries have different positive and zero
    # weights. A row gives total owner multiplicities for one query.
    weights = [(1, 4, 1, 4, 1, 0, 1), (2, 2, 0, 2, 2, 2, 2), (2, 1, 3, 0, 1, 2, 1)]
    colors, q, b = 5, 2, 2
    assert len(weights) * b**(q+1) < colors**q
    owners = len(weights[0])
    count = 0
    for paint in product(range(colors), repeat=owners):
        ok = True
        for row in weights:
            for c in set(paint):
                slots = sorted((w for w, u in zip(row, paint) if u == c), reverse=True)
                if b * sum(slots[q:]) >= sum(row):
                    ok = False
        count += int(ok)
    assert 0 < count < colors**owners
    return count, colors**owners


def intervals():
    # Each of the seven contributing visits writes one or two positions.
    # In the second version there is also a fixed, already written prefix.
    # Test every subset of at most q owners in the changing color.
    s, q = 5, 2
    cases = mixed = tight = 0
    for route in product(range(4), repeat=7):
        v = Counter(route)
        charged = {p for p in v if 2 * q * v[p] > s}
        assert len(charged) * s <= 2 * q * len(route)
        slots = tuple(p for i, p in enumerate(route) for _ in range(1 + i % 2))
        for length in range(q + 1):
            for removed in combinations(v, length):
                active = set(removed) - charged
                mixed += int(bool(active and charged.intersection(removed)))
                for prefix in ((), (-1, -1)):
                    sources = [p if p in active else -1 for p in prefix + slots]
                    changes = sum(a != b for a, b in zip(sources, sources[1:]))
                    assert changes <= 2 * sum(v[p] for p in active) <= s
                    tight += int(changes == s - 1)
                    cases += 1
    assert 0 < mixed and 0 < tight
    return cases, mixed, tight


def powers():
    for j in range(1, 257):
        sigma = Fraction(1, 2*j+2)
        mu = 1 - sigma/2
        q = 4*j+5
        eta = (sigma/2 + Fraction(1, q)) / 2
        delta = (q * eta - 1) / (2 * (q + 1))
        assert 1 + (q+1) * delta < q * eta and eta + mu < 1
        assert (q+1) * sigma <= Fraction(5, 2)
        assert 2 * sigma + Fraction(1, 4) < mu
        assert (mu - sigma) / 2 >= Fraction(5, 16)
        assert mu / (1-mu) == 4*j+3
        assert 2*mu == 2-sigma and (j+2)*sigma + j*sigma == 1
    # Two entropy comparisons in (5) and (16) after clearing powers.
    assert (256**256)**16 < 2**256 * (255**255)**16
    assert 8**8 > 2**4 * 7**7
    return j


if __name__ == "__main__":
    print("grid cases", grid_test())
    print("quadratic output atoms", atoms(*tiny_walk()))
    print("vanishing forms, classes, small-fiber pairs", collapse())
    print("clean and patched sparse tables", patch())
    print("weight histories", weighting())
    print("good colorings and total", grouping())
    print("interval cases, mixed sets and four jumps", intervals())
    print("degrees", powers())
