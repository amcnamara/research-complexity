"""Replay the random tie decomposition with independent, nonuniform mask laws."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import prod
from counts import rank_law, redraw, span


def bitset(positions):
    return sum(1 << i for i in positions)


def bernoulli(n, p):
    return {m: p**m.bit_count()*(1-p)**(n-m.bit_count()) for m in range(1<<n)
            if p**m.bit_count()*(1-p)**(n-m.bit_count())}


def verify(n, k, laws):
    assert all(sum(law.values())==1 for law in laws)
    masks = sorted(set().union(*laws))
    def values(xs, mask):
        return tuple(x for j, x in enumerate(xs) if mask>>j & 1)

    @cache
    def matrix_good(xs):
        return {m: int(span(values(xs, m))==k) for m in masks}

    @cache
    def by_center(a):
        # Count successes at every fixed center, then average each leaf separately.
        total = defaultdict(lambda: {m: 0 for m in masks})
        for xs in product(range(1<<k), repeat=n):
            if not matrix_good(xs)[a]:
                continue
            h = total[values(xs, a)]
            for m, val in matrix_good(xs).items():
                h[m] += val
        return [{m: F(val, 2**(k*(n-a.bit_count()))) for m, val in counts.items()}
                for counts in total.values()]

    real = sum(prod(sum(prob*matrix_good(xs)[m] for m, prob in law.items()) for law in laws)
               for xs in product(range(1<<k), repeat=n))/2**(k*n)
    intermediate = F(0)
    full = (1<<n)-1
    for i, law in enumerate(laws):
        for a, p in law.items():
            for score in by_center(a):
                poly = [F(1)]
                for j, other in enumerate(laws):
                    if j == i:
                        continue
                    higher = sum(w*score[m] for m, w in other.items()
                                 if m.bit_count() > a.bit_count())
                    tied = sum(w*score[m] for m, w in other.items()
                               if m.bit_count() == a.bit_count())
                    poly = [higher*x+tied*y for x, y in zip(poly+[0], [0]+poly, strict=True)]
                intermediate += p*sum(x/(j+1) for j,x in enumerate(poly))/2**(k*a.bit_count())
    fresh = F(0)
    for ms in product(*laws):
        sizes = tuple(m.bit_count() for m in ms)
        if min(sizes)<k:
            continue
        u = full
        for m in ms:
            u &= m
        fresh += prod(law[m] for law,m in zip(laws, ms, strict=True))*redraw(k,sizes,u.bit_count())
    assert real >= intermediate >= fresh
    print("T, S, R", real, intermediate, fresh)
    return real, intermediate, fresh


if __name__ == "__main__":
    n, k = 4, 2
    pairs = [bitset(s) for s in combinations(range(n), 2)]
    first = {m: F(j, 21) for j,m in enumerate(pairs,1)}
    second = {m: F(j, 21) for j,m in enumerate(reversed(pairs),1)}
    verify(n, k, [first]*3+[second]*3)
    p = [F(1, 3), F(2, 3), F(1, 3), F(1)]
    T, S, R = verify(n, k, [bernoulli(n, x) for x in p])
    pattern = prod(x**(n-1)*(1-x) if j<2 else x**n for j,x in enumerate(p))
    assert S-R >= pattern*rank_law(n-2,k)[k-1]*(1-F(3,4)**(len(p)-2))/4 > 0
    verify(3, 2, [bernoulli(3, F(2, 5))]*4)
