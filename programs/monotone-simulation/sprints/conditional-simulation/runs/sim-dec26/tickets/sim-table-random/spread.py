"""Exact finite checks for (3)-(6), with arbitrary positive mass ties."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

count = Counter()


def subsets(n):
    return [frozenset(x) for j in range(n+1) for x in combinations(range(n), j)]


def monotone_failures():
    # Enumerate all upward closed families through four labels.
    for n in range(1, 5):
        sets = subsets(n)
        pairs = [(i, j) for i, a in enumerate(sets) for j, b in enumerate(sets)
                 if b < a and len(b) == len(a)-1]
        for bits in range(1, 1 << len(sets)):
            if any(bits >> j & 1 and not bits >> i & 1 for i, j in pairs):
                continue
            bad = [a for i, a in enumerate(sets) if bits >> i & 1]
            count["families"] += 1
            for q, k in [(Q(1, 4), 2), (Q(1, 6), 3), (Q(2, 9), 4)]:
                a = {s: sum((q**len(e)*(1-q)**(n-len(e)) for e in bad if s <= e), Q(0))
                     for s in sets}
                scores = {s: a[s] * k**len(s) for s in sets}
                for i in sets:
                    if scores[i] < max(scores.values()):
                        continue
                    assert a[i] > 0
                    for h in range(1, n+2):
                        if a[frozenset()] > (q*k)**h:
                            assert len(i) < h
                            count["short"] += 1
                    for j in sets:
                        if not (j & i):
                            assert a[i | j] * k**len(j) <= a[i]
                            count["cylinders"] += 1


def fragments():
    # A uniform subprobability over labelled samples with multiplicities.
    for n in range(1, 4):
        sets = subsets(n)
        for weights in product(range(3), repeat=len(sets)):
            total = sum(weights)
            if not total:
                continue
            supp = [a for a, w in zip(sets, weights) if w]
            if not max(map(len, supp)):
                continue
            R = max(map(len, supp))
            k = 2
            scale = max(k**len(j)*sum(w for a, w in zip(sets, weights) if j <= a)
                        for j in sets)
            # Probability 2/3 for the exposure, scaled integer numerator.
            lost = 0
            for w in sets:
                new = Counter()
                for x, weight in zip(sets, weights):
                    if not weight:
                        continue
                    choices = [y-w for y in supp if y-w <= x]
                    f = min(choices, key=len)
                    z = w | f
                    # Use every possible decoder tie.
                    for y in supp:
                        if y <= z:
                            assert f <= y and f == y-w and z-f == w
                            count["decodings"] += 1
                    assert f <= x and any(y <= w | f for y in supp)
                    if len(f)*2 > R:
                        lost += weight * 2**len(w)
                    else:
                        new[f] += weight
                for j in sets:
                    assert sum(weight for f, weight in new.items() if j <= f)*k**len(j) <= scale
                    count["thinnings"] += 1
            # Exact first expression of (5) for k=2 and b=2/3.
            bound = sum(comb(R, j)*Q(1, 2*k)**j for j in range(R//2+1, R+1))
            assert Q(lost, scale * 3**n) <= bound
            count["losses"] += 1


def levels():
    for r in range(1, 1025):
        L = r.bit_length()
        x = r
        loss = Q(0)
        for _ in range(L):
            loss += 2*Q(1, 4**x)
            x //= 2
        assert x == 0 and loss < Q(2, 3)
        for u in range(2, 7):
            n = 4*(L+u)
            assert sum(comb(n, j) for j in range(L))*2**u <= 2**n
            assert 2**(L+u) * 3**n <= 4**n
            count["retries"] += 1
    # Sharp order of the rare-event correction with one critical set.
    for b in range(2, 20):
        p = Q(1, b)
        for m in range(1, 25):
            q = Q(1, 100*m)
            assert 1-(1-q)**m >= m*q/2
            assert (1-p)**m > 0
            count["rare"] += 1


monotone_failures()
fragments()
levels()
print(dict(count))
