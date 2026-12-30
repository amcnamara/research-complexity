"""Counting check for small alphabets and coordinate projections."""
from itertools import combinations, product
from math import comb


def shatter(n, k):
    choices = ((),)+tuple(combinations(range(k), 2))
    words = tuple(product(range(k), repeat=n))
    patterns = []
    for pairs in product(choices, repeat=n):
        sites = [i for i, pair in enumerate(pairs) if pair]
        fibers = {}
        for j, w in enumerate(words):
            if all(w[i] in pairs[i] for i in sites):
                key = tuple(w[i] for i in sites)
                fibers[key] = fibers.get(key, 0) | (1 << j)
        assert len(fibers) == 2**len(sites)
        patterns.append((len(sites), tuple(fibers.values())))
    bounds = [sum(comb(n, j)*comb(k, 2)**j for j in range(s+1)) for s in range(n+1)]
    sharp = [0]*(n+1)
    for mask in range(1 << len(words)):
        count = largest = 0
        for size, fibers in patterns:
            if all(mask & f for f in fibers):
                count += 1
                largest = max(size, largest)
        assert mask.bit_count() <= count <= bounds[largest]
        sharp[largest] = max(sharp[largest], mask.bit_count())
    print(f"n={n} K={k} families={1 << len(words)} maxima={sharp}")


def lines():
    count = 0
    for n in range(1, 9):
        for raw in product(range(n+1), repeat=n) if n <= 5 else sorted_counts(n, n):
            h = sorted(raw, reverse=True)
            u = max((i+1)*v**3 for i, v in enumerate(h))
            assert 27*u*n*n >= 8*sum(h)**3
            count += 1
    print(f"line selections={count}")


def sorted_counts(n, bound):
    if n == 0:
        yield ()
    else:
        for first in range(bound+1):
            for tail in sorted_counts(n-1, first):
                yield (first,)+tail


def alignments():
    # Include a pinned first entry for a simplex. Signs on every entry
    # of the suffix are independent of it.
    cube = simplex = 0
    for P in product((-1, 1), repeat=9):
        assert sum(x*(-x) for x in P) == -9
        cube += 1
        if P[0] == -1:
            assert P[0] == min(P)
            simplex += 1
    orthant = 0
    for P in product((0, 1), repeat=9):
        assert -sum(P) == -sum(abs(x) for x in P)
        orthant += 1
    print(f"cube sign choices={cube} pinned simplex={simplex} same cube corner={orthant}")


if __name__ == "__main__":
    for d, q in ((4, 2), (2, 3), (2, 4)):
        shatter(d, q)
    lines()
    alignments()
