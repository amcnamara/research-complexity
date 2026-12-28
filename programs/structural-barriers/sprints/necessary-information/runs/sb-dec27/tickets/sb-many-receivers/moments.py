"""Exact small controls for the weighted rank-one estimate and log gains.
No asymptotic conclusion follows from the grid. Uses only the Python library.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod


def s(n, k):
    return prod(1 - F(1 << j, 1 << n) for j in range(k))


def spaces(n, k):
    """Enumerate full-rank column images once each by their reduced bases."""
    for pivots in combinations(range(n), k):
        free = [(i, 1 << j) for i, p in enumerate(pivots)
                for j in range(p+1, n) if j not in pivots]
        basis = [1 << p for p in pivots]
        for bits in range(1 << len(free)):
            if bits:
                i, add = free[(bits & -bits).bit_length()-1]
                basis[i] ^= add
            words = [0]
            for z in basis:
                words.extend([w ^ z for w in words])
            yield words[1:]


def hist(n, k):
    # A bit numbered by subset B records a failure if B misses some word.
    failures = []
    sizes = [0]*(n+1)
    for a in range(1 << n):
        failures.append(sum(1 << b for b in range(1 << n) if not a & b))
        sizes[a.bit_count()] |= 1 << a
    scores = Counter()
    for words in spaces(n, k):
        bad = 0
        for z in words:
            bad |= failures[z]
        counts = tuple((~bad & sizes[m]).bit_count() for m in range(k, n+1))
        missed = Counter(n-z.bit_count() for z in words)
        rank_one = tuple(sum(t*comb(u, m) for u, t in missed.items())
                         for m in range(k, n+1))
        scores[counts, rank_one] += 1
    assert sum(scores.values()) * s(k, k) == (1 << (k*(n-k))) * s(n, k)
    return scores


def log_lower(x):
    # First ten terms of the odd series with an absolute tail bound.
    z = (x-1)/(x+1)
    return (2*sum(z**i / i for i in range(1, 20, 2))
            - 2*abs(z)**21 / (21*(1-z*z)))


def check(n, k):
    data = hist(n, k)
    nu = s(n, k)
    full = []
    for (counts, ranks), t in data.items():
        vals = {}
        one = {}
        for i, m in enumerate(range(k, n+1)):
            vals[m] = F(counts[i], comb(n, m))/s(m, k)
            one[m] = F((1 << m)*ranks[i] - ((1 << k)-1)*comb(n, m),
                       ((1 << m)-1)*comb(n, m))
        full.append((nu*t/sum(data.values()), vals, one))
    for a in range(k, n+1):
        assert sum(p*v[a] for p, v, _ in full) == 1
    min_ratio = 1
    pairs = 0
    for a in range(k, n+1):
        for b in range(a, n+1):
            c = sum(p*v[a]*v[b] for p, v, _ in full) - 1
            actual = sum(p*v[a]*w[b]**2 for p, v, w in full)
            first = ((1 << k)-1)*sum(
                F(comb(b, i)**2, comb(n, i)) for i in range(1, b+1)
            ) / ((1 << b)-1)**2
            assert actual <= first + F(2**a-1, 2**(a-1)-1)*c*c
            gain = sum(p*v[a]*log_lower(v[b]) for p, v, _ in full)
            if gain <= 0:
                raise AssertionError((n, k, a, b, gain))
            min_ratio = min(min_ratio, gain/c)
            pairs += 1
    print(n, k, 'subspaces', sum(data.values()), 'pairs', pairs,
          'lower millionths', int(min_ratio*10**6), flush=True)


if __name__ == '__main__':
    for params in [(5, 2), (6, 3), (7, 4), (8, 4)]:
        check(*params)
