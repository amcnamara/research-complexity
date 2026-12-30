"""Finite checks for sampling.md. Python 3.12+, no external packages."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod, isqrt


def words(m):
    return tuple(product((0, 1), repeat=m))


def basis(rows):
    """Return pivoted rows, for exact rank or membership by adjoining a row."""
    pivots = {}
    for row in rows:
        row = list(map(F, row))
        for i in range(len(row)):
            if row[i]:
                if i not in pivots:
                    pivots[i] = tuple(t / row[i] for t in row)
                    break
                row = [a - row[i] * b for a, b in zip(row, pivots[i])]
    return tuple(pivots[i] for i in sorted(pivots))


def first_face():
    atoms = []
    for s, x, y in product(words(2), (0, 1), (0, 1)):
        i, j = s
        point = (i, j, x, y, i*j, i*x, j*x, i*y, j*y, x*y)
        if (sum(s) - 1)**2 + i*x + j*(1-y) == 0:
            atoms.append(point)
    atoms.sort(key=lambda t: (-t[0], t[2], t[3]))
    assert len(atoms) == 4 and [a[-1] for a in atoms] == [0, 0, 0, 1]
    assert len(basis([(1, *a) for a in atoms])) == 4
    checked = altered = 0
    for weights in product(range(7), repeat=4):
        if sum(weights) != 6:
            continue
        t = [sum(w*a[i] for w, a in zip(weights, atoms)) for i in range(10)]
        assert 6 - t[0] - t[1] + 2*t[4] + t[5] + t[1] - t[8] == 0
        assert t[-1] == t[6] == weights[-1]
        t[-1] += weights[1]
        assert (t[-1] != t[6]) == (weights[1] > 0)
        altered += weights[1] > 0
        checked += 1
    return checked, altered


def cap(count, total, k, m, rank):
    """Raise the tangent bound in (3) for k draws to power 2m."""
    exponent = k * (2*m - m*m + rank)
    assert count**(2*m) * 2**max(0, -exponent) <= total**(2*m) * 2**max(0, exponent)


def small_spans():
    m = 2
    values = [tuple(i*j for i in x for j in y) for x in words(m) for y in words(m)]
    pool = sorted(set(v for v in values if any(v)))
    checked = 0
    for bits in words(len(pool)):
        rows = basis(v for v, take in zip(pool, bits) if take)
        count = sum(len(basis((*rows, v))) == len(rows) for v in values)
        cap(count, len(values), 1, m, len(rows))
        checked += 1
    return checked


def coordinate_spans():
    checked = nontrivial = 0
    for m in (3, 4):
        # Subset sums count all products supported in each coordinate space.
        counts = [0] * (1 << (m*m))
        for x, y in product(words(m), repeat=2):
            mask = sum((u*v) << (a*m+b) for a, u in enumerate(x)
                       for b, v in enumerate(y))
            counts[mask] += 1
        for i in range(m*m):
            for mask in range(len(counts)):
                if mask & (1 << i):
                    counts[mask] += counts[mask ^ (1 << i)]
        for mask, count in enumerate(counts):
            rank = mask.bit_count()
            cap(count, 4**m, 1, m, rank)
            # This integer version uses the integral slice dimension.
            assert count <= 2**(1+m+isqrt(rank))
            nontrivial += rank < m*(m-2)
            checked += 1
    return checked, nontrivial


def intersections():
    """Merge equal signed coordinate vectors for this test, across both labels.

    This is a test of the sampling lemma on overlapping slots. No assertion
    that merging at different tests gives a common lift.
    """
    m = 2
    pairs = tuple(product(words(m), repeat=2))
    choices = tuple(product(range(2), words(m)))
    tests = joint = shared = subsets = 0
    for test in product(choices, repeat=2):
        needs = []
        probs = []
        for side, q in test:
            family = []
            for pair in pairs:
                x, y = pair
                penalty = sum(u != v for u, v in zip(pair[side], q))
                needed = set()
                for a, b in product(range(m), repeat=2):
                    bit = q[(a, b)[side]]
                    value = x[a]*y[b] - bit*(y[b], x[a])[side]
                    active = ((x[a], y[b])[side] != bit and (y[b], x[a])[side] == 1)
                    sign = 1 - 2*bit
                    assert value == sign * active
                    assert all(2*penalty + direction*value >= 0 for direction in (-1, 1))
                    if active:
                        needed.add((a, b, sign))
                if penalty == 0:
                    assert not needed
                family.append(frozenset(needed))
            needs.append(family)
            probs.append(Counter(i for d in family for i in d))
        hits = Counter(a | b for a, b in product(*needs))
        total = sum(hits.values())
        joint += total
        shared += len(probs[0].keys() & probs[1].keys())
        slots = sorted(probs[0].keys() | probs[1].keys())
        for i in slots:
            appearances = sum(v for d, v in hits.items() if i in d)
            assert total - appearances == prod(len(pairs) - p[i] for p in probs)
        # Rational, nonuniform probabilities test the two exact averaging identities.
        pi = {i: F(1, 2 + j % 3) for j, i in enumerate(slots)}
        covered = moment = F(0)
        for r in range(len(slots) + 1):
            for sample in combinations(slots, r):
                rank = len({(a, b) for a, b, _ in sample})
                count = sum(v for d, v in hits.items() if d.issubset(sample))
                cap(count, total, 2, m, rank)
                mass = prod(pi[i] if i in sample else 1 - pi[i] for i in slots)
                covered += mass * count
                moment += mass * 3**r
                subsets += 1
        assert covered == sum(v * prod(pi[i] for i in d) for d, v in hits.items())
        assert moment == prod(1 + 2*pi[i] for i in slots)
        tests += 1
    return tests, joint, shared, subsets


if __name__ == "__main__":
    print("mixtures, changed mixtures:", first_face())
    print("generating subsets:", small_spans())
    print("coordinate spans, caps below one:", coordinate_spans())
    print("tests, paired draws, shared occurrences, samples:", intersections())
