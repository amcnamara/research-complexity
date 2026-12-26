"""Finite arithmetic controls for the price of count profiles."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb

from profiles import rows


def rank(vectors):
    echelon = {}
    for v in vectors:
        z = list(map(Fraction, v))
        for i in sorted(echelon):
            if z[i]:
                z = [x-z[i]*y for x, y in zip(z, echelon[i])]
        if any(z):
            i = next(i for i, x in enumerate(z) if x)
            echelon[i] = [x/z[i] for x in z]
    return len(echelon)


def sample():
    stats = Counter()
    m, q = 11, 5
    source = rows(m, q)
    for d in (1, 2, 3):
        small = [sorted(source[i:i+q], key=int.bit_count)[:-d]
                 for i in range(0, q*q, q)]
        maximum = max(s.bit_count() for row in small for s in row)
        deleted = max(m-sum(s.bit_count() for s in row) for row in small)
        assert d*maximum <= deleted
        indicators = [tuple(int(bool(s & (1 << j))) for j in range(m))
                      for row in small for s in row]
        assert all(sum(row) <= maximum for row in indicators)
        freq = Counter()
        for i, j in combinations(range(m), 2):
            freq[i, j] = sum(v[i]*v[j] for v in indicators)
        assert max(freq.values()) <= 1
        values = {}
        for choice in product(range(q), repeat=d):
            cells = [s for i in choice for s in small[i]]
            vec = [(tuple(int(bool(s & (1 << j))) for s in cells)) for j in range(m)]
            matrix = [[sum(a*b for a, b in zip(x, y)) for y in vec] for x in vec]
            off = sum(v*v for i, row in enumerate(matrix) for j, v in enumerate(row) if j != i)
            values[choice] = off
            stats["samples"] += 1
        # Use ordered pairs in the second moment.
        exact = 2*sum(d*z*q + d*(d-1)*z*z for z in freq.values())
        assert sum(values.values())*q*q == q**d*exact
        pick = min(values, key=values.get)
        cells = [s for i in pick for s in small[i]]
        for inds in combinations(range(m), 8):
            vec = [tuple(int(bool(s & (1 << j))) for s in cells) for j in inds]
            r = rank(vec)
            trace = sum(sum(v) for v in vec)
            energy = sum(sum(a*b for a, b in zip(x, y))**2 for x in vec for y in vec)
            assert trace >= d*(len(inds)-deleted)
            assert energy <= len(inds)*d*d + values[pick]
            assert trace*trace <= r*energy
            stats["retained"] += 1
    return stats


def atoms():
    # N independent batches of two binary columns in dimension two.
    # Changing to zero-one coefficients shifts and scales a sign sum, so subset sums have the same atoms.
    stats = Counter()
    batches = list(combinations([(1, 0), (0, 1), (1, 1)], 2))
    for n in (2, 4, 6):
        for choice in product(batches, repeat=n):
            counts = Counter({(0, 0): 1})
            layer = Counter({(0, 0, 0): 1})
            for pair in choice:
                assert rank(pair) == 2
                for x, y in pair:
                    counts += Counter({(a+x, b+y): n0 for (a, b), n0 in counts.items()})
                    layer += Counter({(a+x, b+y, k+1): n0
                                      for (a, b, k), n0 in layer.items()})
            bound = comb(n, n//2)**2
            assert max(counts.values()) <= bound
            assert sum(counts.values()) == 2**(2*n)
            peak = max(c for (_, _, k), c in layer.items() if k == n)
            assert peak * 2**(2*n) <= (2*n+1)*bound*comb(2*n, n)
            stats["atoms"] += 1
            stats["sharp"] += int(max(counts.values()) == bound)
    return stats


if __name__ == "__main__":
    print(sample(), atoms())
