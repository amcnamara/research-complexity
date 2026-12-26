"""Exact row/column counts for the adaptive tree in ports.md."""

from collections import Counter
from functools import lru_cache
from itertools import product
from math import prod


def depth_counts(a, b, n, coordinates, ports, decoder=False):
    # Ports are positive DNF on the named coordinates. One zero per
    # term blocks all terms. An accepting term is a one certificate.
    d0 = max(len(terms) for _, terms in ports)
    d1 = max(len(term) for _, terms in ports for term in terms)
    mult = 2*(d0*b + d1*a)
    area = a*b
    prob_den = area**n
    summaries = []
    for i in range(n):
        # Three words on all the observed coordinates of block i,
        # with the number of concrete pivots giving those words.
        c = Counter()
        for y, z in product(range(a), range(b)):
            row = sum(1 << t for t, (j, u, v) in enumerate(coordinates)
                      if i == j and u == y)
            col_free = sum(1 << t for t, (j, u, v) in enumerate(coordinates)
                           if i == j and v != z)
            c[row, col_free, row & col_free] += 1
        summaries.append(c.items())

    def bits(term):
        return sum(1 << j for j in term)

    network = [(w, [bits(term) for term in terms]) for w, terms in ports]

    @lru_cache(None)
    def score(x):
        return sum(w for w, terms in network if any(x & m == m for m in terms))

    counts = Counter()
    states = seen = 0
    full = (1 << n)-1
    for config in product(*summaries):
        trial = [c for c, _ in config]
        copies = prod(t for _, t in config)

        @lru_cache(None)
        def height(rest, fixed):
            nonlocal states
            states += 1
            free = [i for i in range(n) if rest >> i & 1]
            lower_max = fixed | sum(trial[i][0] for i in free)
            upper_min = fixed | sum(trial[i][1] for i in free)
            if score(lower_max) <= score(upper_min):
                return 0
            assert free
            # Try every next block. In both children freeze the whole
            # block at its lower representation on the assigned bit.
            return 1 + min(
                max(height(rest ^ (1 << i), fixed | y)
                    for y in (trial[i][2], trial[i][0]))
                for i in free)

        h = height(full, 0)
        counts[h] += copies
        seen += 1
        height.cache_clear()
    assert sum(counts.values()) == prob_den
    for h in range(n+1):
        adverse = sum(c for j, c in counts.items() if j >= h)
        assert adverse*area**h <= prob_den*mult**h
    if decoder:
        assert counts == {n: prob_den}
    else:
        assert 4*mult <= area
        assert 2*sum((1 << j)*c for j, c in counts.items()) <= 3*prob_den
    print((a, b), "distinct pivot summaries", seen, "tree states", states,
          "depth counts", sorted(counts.items()))


def shapes():
    tests = 0
    for d0, d1 in product(range(1, 257), repeat=2):
        area = 1 << (2048*d0*d1-1).bit_length()
        a = 1 << (32*d0-1).bit_length()
        assert area % a == 0
        b = area//a
        assert a >= 32*d0 and b >= 32*d1
        assert 8*(d0*b + d1*a) <= area
        tests += 1
    print("pairs of certificate bounds", tests)


if __name__ == "__main__":
    points = [(i, 0, 0) for i in range(4)]
    depth_counts(32, 96, 4, points, [(1, [(0, 1, 2, 3)])])
    depth_counts(96, 32, 4, points, [(1, [(0,), (1,), (2,), (3,)])])
    overlap = points[:3] + [(0, 0, 1), (1, 1, 0), (2, 1, 1)]
    depth_counts(48, 48, 3, overlap,
                 [(5, [(0, 1), (2, 3)]), (3, [(4, 5), (0,), (2,)]),
                  (1, [(1, 2, 4), (0, 5)]), (2, [(2,)])])
    # Giving the test the decoders themselves forces every split.
    coordinates = list(product(range(3), range(2), range(3)))
    decoders = [(1, [tuple(range(6*i+3*j, 6*i+3*j+3)) for j in range(2)])
                for i in range(3)]
    depth_counts(2, 3, 3, coordinates, decoders, decoder=True)
    shapes()
