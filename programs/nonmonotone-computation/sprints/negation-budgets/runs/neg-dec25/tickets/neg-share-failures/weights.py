"""Finite arithmetic checks of the randomized conjunction construction."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial, lcm


def probes(n):
    # v is label zero. The other labels are opponents.
    full = factorial(n)
    counts = [0] * (1 << (n-1))
    for order in permutations(range(n)):
        before = sum(1 << (i-1) for i in order[:order.index(0)])
        for losses in range(len(counts)):
            if not before & losses:
                counts[losses] += 1
    for losses, count in enumerate(counts):
        assert count * (1+losses.bit_count()) == full


def single(numerators, denom):
    # Exact numerator for one hit among independent Bernoulli flags.
    none, one = 1, 0
    for p in numerators:
        assert 0 <= p <= denom
        one, none = one*(denom-p) + none*p, none*(denom-p)
    return one


def boards(n):
    pairs = list(combinations(range(n), 2))
    triples = list(combinations(range(n), 3))
    H = sum(F(1, i) for i in range(1, n+1))
    B = 1
    while 2**B < 4*(1+2*H/3):
        B += 1
    scale = lcm(*range(1, n+1))
    D = 3*scale**3
    low, high, success = None, 0, F(1)
    for x in range(1 << len(pairs)):
        # Ascending orientation for a zero bit.
        loss = [set() for _ in range(n)]
        for i, (a, b) in enumerate(pairs):
            if x >> i & 1:
                a, b = b, a
            loss[b].add(a)
        d = [len(s) for s in loss]
        r = [scale//(t+1) for t in d]
        win = d.count(0)
        probs = [D]*win
        for a, b, c in triples:
            if (a in loss[b]) == (b in loss[c]) == (c in loss[a]):
                if a not in loss[b]:
                    a, b = b, a
                # Directed cyclic order a,b,c. Sum over the three rotations.
                probs.append(r[a]*r[b]**2 + r[b]*r[c]**2 + r[c]*r[a]**2)
        weight = 0
        for v in range(n):
            # Recount rotations via two-hop paths from the middle vertex.
            s = sum(len(loss[u]-loss[v])*r[u] for u in loss[v])
            earlier = sum(t < d[v] for t in d)
            assert 2*s >= scale*(d[v]-2*earlier)
            weight += s*r[v]**2
        total = sum(probs)
        assert win*D + weight == total
        assert total*96 >= D and total <= D*(1+2*H/3)
        low = total if low is None else min(low, total)
        high = max(high, total)
        # All rates are charged, even the bad ones.
        k = len(probs)
        numerator = 0
        good = False
        for a in range(1, B+1):
            den = D << a
            only = single(probs, den)
            if total*432 >= den >= total*2:
                assert 864*only >= den**k
                good = True
            numerator += only << ((B-a)*k)
        assert good
        denom = B*(D << B)**k
        assert 864*B*numerator >= denom
        if numerator * success.denominator < denom * success.numerator:
            success = F(numerator, denom)
    print(n, 1 << len(pairs), "unthinned", F(low, D), F(high, D),
          "min success %.8f" % success, "proved bound", F(1, 864*B))


if __name__ == "__main__":
    for size in range(3, 7):
        probes(size)
        boards(size)
