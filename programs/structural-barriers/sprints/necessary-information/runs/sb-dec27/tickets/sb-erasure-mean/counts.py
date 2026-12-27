"""Exact test of reception-count fibers, with an independent erasure-law replay."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, prod


def span(rows):
    space = {0}
    for v in rows:
        space |= {u ^ v for u in space}
    return len(space).bit_length()-1


@cache
def rank_law(n, k):
    # Probabilities of ranks after n iid vectors in dimension k.
    z = [F(1)]+[F(0)]*k
    for _ in range(n):
        for i in range(k-1, -1, -1):
            jump = z[i]*(1-F(1, 2**(k-i)))
            z[i] -= jump
            z[i+1] += jump
    return tuple(z)


def redraw(k, m, u):
    return sum(weight*prod(rank_law(b-u, k-i)[k-i] for b in m)
               for i, weight in enumerate(rank_law(u, k)) if weight)


@cache
def spanning_hist(n, k):
    # Number of spanning b-subsets for each b on the same random matrix.
    # Collapse row permutations. Each distinct ordering keeps its probability.
    hist = Counter()
    for rows in combinations_with_replacement(range(2**k), n):
        if span(rows) < k:
            continue
        values = tuple(sum(span(S) == k for S in combinations(rows, b))
                       if b >= k else 0 for b in range(n+1))
        hist[values] += factorial(n)//prod(factorial(v) for v in Counter(rows).values())
    assert sum(hist.values()) == 2**(k*n)*rank_law(n, k)[k]
    return hist


def marked(n, k, m, a):
    # All receivers must get the first a rows. Extra common rows allowed.
    # Sum successful assignments, averaging only over coding rows.
    total = F(0)
    for r, weight in enumerate(rank_law(a, k)):
        if weight and min(m)-a >= k-r:
            hist = spanning_hist(n-a, k-r)
            good = sum(count * prod(v[b-a] for b in m) for v, count in hist.items())
            total += weight * F(good, 2**((n-a)*(k-r)))
    return total


@cache
def fibers(n, k, m):
    # Invert the count of marked common rows twice, for success and for all masks.
    assert k <= min(m)
    amax = min(m)
    good = [marked(n, k, m, a) for a in range(amax+1)]
    all_masks = [prod(comb(n-a, b-a) for b in m) for a in range(amax+1)]
    out = {}
    for u in range(amax+1):
        def invert(values):
            return comb(n, u)*sum((-1)**(a-u)*comb(n-u, a-u)*values[a]
                                 for a in range(u, amax+1))
        mass, count = invert(good), invert(all_masks)
        assert 0 <= mass <= count
        if count:
            out[u] = count, mass/count, redraw(k, m, u)
    assert sum(c for c, _, _ in out.values()) == all_masks[0]
    assert sum(c*t for c, t, _ in out.values()) == good[0]
    return out


def mean(n, k, probs):
    real, fresh = F(0), F(0)
    for m in product(range(k, n+1), repeat=len(probs)):
        scale = prod(p**b * (1-p)**(n-b) for p, b in zip(probs, m, strict=True))
        if not scale:
            continue
        for count, t, r in fibers(n, k, tuple(sorted(m))).values():
            real += scale*count*t
            fresh += scale*count*r
    return real, fresh


def direct(n, k, probs):
    # No quotient or marked-mask inversion for the actual probability.
    scores = [[p**b * (1-p)**(n-b) for b in range(n+1)] for p in probs]
    acc = F(0)
    for rows in product(range(2**k), repeat=n):
        hist = [sum(span(S) == k for S in combinations(rows, b)) for b in range(n+1)]
        acc += prod(sum(v*w for v, w in zip(hist, s, strict=True)) for s in scores)
    return acc / 2**(k*n)


if __name__ == "__main__":
    print("six receivers of two rows, N=4, K=2, by common count", fibers(4, 2, (2,)*6))
    for ps in [(F(1, 2),)*6, (F(1, 4), F(1, 2), F(3, 4)),
               (F(1, 3), F(1, 2), F(2, 3), F(4, 5), F(1), F(2, 7)),
               (F(0), F(1), F(1)), (F(1),)*3]:
        T, R = mean(4, 2, ps)
        assert T == direct(4, 2, ps) and T >= R
        print("N=4 K=2", tuple(map(str, ps)), "shared", T, "redraw", R, "gap", T-R)
    totals = Counter()
    for n in range(1, 7):
        for k in range(1, min(n, 3)+1):
            for l in range(3, 7):
                for m in combinations_with_replacement(range(k, n+1), l):
                    for u, (count, T, R) in fibers(n, k, m).items():
                        if T < R:
                            raise AssertionError((n, k, m, u, count, T, R))
                        totals["equal" if T == R else "strict"] += 1
    print("feasible sorted count fibers", totals)
