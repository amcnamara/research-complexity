"""Small exact checks of weight-constrained local coding. No MCSP decisions."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, prod
from random import Random

stats = Counter()


def feasible(pattern, h):
    free, ones = pattern.count(-1), pattern.count(1)
    return comb(free, h-ones) if ones <= h <= free+ones else 0


def cost(pattern, h):
    return Fraction(comb(len(pattern), h), feasible(pattern, h))


def bulk(pattern, h, w):
    # The first division may have many blocks. A small DP here computes the
    # product maximum, purely to test the existence bound on that division.
    best = {0: (1, ())}
    for i in range(0, len(pattern), w):
        block = pattern[i:i+w]
        nxt = {}
        for j in range(len(block)+1):
            n = feasible(block, j)
            if not n:
                continue
            for k, (size, hist) in best.items():
                nxt[k+j] = max(nxt.get(k+j, (0, ())), (size*n, hist+(j,)))
        best = nxt
    size, weights = best[h]
    assert size*(w+1)**len(weights) >= feasible(pattern, h)
    assert sum(weights) == h
    return weights


def split(pattern, h, w, cap):
    """Use a frequent prefix weight at every cut of the current interval."""
    while pattern:
        n = len(pattern)
        total = feasible(pattern, h)
        assert n <= w
        # Choose a path of admissible prefix weights. A prefix's future
        # choices depend only on its weight and on the remaining pattern.
        path = {0: ()}
        for i in range(n):
            ok = {}
            for j, hist in path.items():
                for bit in ((0, 1) if pattern[i] == -1 else (pattern[i],)):
                    k = j+bit
                    ways = feasible(pattern[:i+1], k)*feasible(pattern[i+1:], h-k)
                    if ways*(n+1)**2 >= total:
                        ok[k] = hist+(k,)
            path = ok
        chosen = path[h]
        prices = [cost(pattern[:i], chosen[i-1]) for i in range(1, n+1)]
        assert all(b <= w*a for a, b in zip(prices, prices[1:]))
        j = max(i for i in range(1, n+1) if prices[i-1] <= cap)
        k = chosen[j-1]
        if j < n:
            assert prices[j-1]*w > cap
            assert cost(pattern[j:], h-k)*cap <= cost(pattern, h)*w*(w+1)**2
            stats['nonfinal'] += 1
        yield pattern[:j], k
        pattern, h = pattern[j:], h-k


@lru_cache(None)
def dictionary(n, h, cap):
    # A finite comparison only. Here take a greedy cover of all eligible
    # restrictions in a single tiny slice, rather than sampling.
    test = {p for p in product((-1, 0, 1), repeat=n)
            if cap*feasible(p, h) >= comb(n, h)}
    words = [z for z in product((0,1), repeat=n) if sum(z) == h]
    hits = [{p for p in test if extends(z, p)} for z in words]
    chosen = []
    while test:
        j = max(range(len(words)), key=lambda i: len(test & hits[i]))
        assert len(hits[j] & test)*cap >= len(test)
        test -= hits[j]
        chosen.append(words[j])
    assert len(chosen) <= 2*(n+1)*cap
    stats['dictionaries'] += 1
    return chosen


def extends(word, pattern):
    return all(x == -1 or y == x for x, y in zip(pattern, word))


def check(pattern, h, w, cap, exact):
    weights = bulk(pattern, h, w)
    pieces = []
    for i, k in enumerate(weights):
        block = pattern[i*w:(i+1)*w]
        pieces.extend(split(block, k, w, cap))
    count = len(pieces)-len(weights)
    assert sum(k for p, k in pieces) == h
    assert prod(comb(len(p), k) for p, k in pieces) <= comb(len(pattern), h)
    assert all(cost(p, k) <= cap for p, k in pieces)
    assert Fraction(cap, w*(w+1)**2)**count <= cost(pattern, h)*(w+1)**len(weights)
    if exact:
        x = tuple(bit for p, k in pieces for bit in next(
            z for z in dictionary(len(p), k, cap) if extends(z, p)))
        assert len(x) == len(pattern) and sum(x) == h and extends(x, pattern)
    stats['rows'] += 1


def main():
    for n in range(1, 8):
        for p in product((-1, 0, 1), repeat=n):
            for h in range(p.count(1), n-p.count(0)+1):
                check(p, h, min(n, 5), 2, True)
    rng = Random(442)
    for _ in range(80):
        source = [rng.randrange(2) for _ in range(256)]
        p = tuple(b if rng.randrange(4) else -1 for b in source)
        check(p, sum(source), 64, 1 << 24, False)
    print(dict(sorted(stats.items())))


if __name__ == '__main__':
    main()
