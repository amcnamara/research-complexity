"""Exact checks for a finite-seed overlap exponent."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, log2


def race(a, b, common, m):
    # Ties do not occur. The relative order of the clocks is uniform.
    alice = {(u, j) for u in range(a) for j in range(m)}
    bob = {(u, 0) for u in range(a-common, a-common+b)}
    universe = alice | bob
    win = (a-1, 0)
    relevant = agreed = 0
    for order in permutations(universe):
        if next(k for k in order if k in alice) == win:
            relevant += 1
            agreed += (order[0] == win)
    assert F(agreed, relevant) == F(m*a, m*a+b-common)
    return 1


def split():
    count = 0
    for d, r, s, c in product(range(-7, 8), range(8), range(8), range(8)):
        a = r-min(r, max(d, 0))
        g = max(d-(r-a), 0)
        assert g == max(d-r, 0) and 0 <= a <= r
        assert c+g-(s+a) == c+max(d, 0)-r-s
        for b in range(r+1):
            h = max(d-(r-b), 0)
            assert h >= g and h-b >= g-a
        count += 1
    return count


def clipped(hist, t, n):
    # Exact convolution of n independent tables.
    law = Counter({F(0): F(1)})
    for _ in range(n):
        fresh = Counter()
        for x, y in product(law, hist):
            fresh[x+y/n] += law[x]*hist[y]
        law = fresh
    assert sum(law.values()) == 1
    mu = sum(x*hist[x] for x in hist)
    second = sum(x*x*law[x] for x in law)
    cap = max(hist)
    assert second <= mu*(mu+cap/n)
    actual = sum(min(x, t)*law[x] for x in law)
    assert actual >= mu*t/(t+mu+cap/n)
    return actual


def rare(n):
    # X,Z fair independent, U=(X,Z), Y constant. Both budgets zero.
    a = comb(n//2, n//4)**2
    b = comb(n, n//2)*a
    mu = F(1, b)
    t = F(1, 2**n)
    if n == 4:
        words = list(product(range(2), repeat=n))
        joint = [(x, z) for x, z in product(words, repeat=2)
                 if len(set(zip(x, z))) == 4]
        assert len(joint) == b
        x = (0, 0, 1, 1)
        assert sum(u == x for u, z in joint) == a
        assert sum(u == x and z == (0, 1, 0, 1) for u, z in joint) == 1
    for N in (1, 2, 4, 8):
        value = clipped({F(0): 1-mu, F(1): mu}, t, N)
        assert value == t*(1-(1-mu)**N)
    overlap = a*t*mu
    return (log2(overlap.denominator)-log2(overlap.numerator))/n


def singular():
    # Deterministic identity target. A(1|1)=1/2, A(1|0)=0.
    for i in range(25):
        p = F(i, 24)
        pairs = {(0, 0): 1-p, (1, 0): p/2, (1, 1): p/2}
        keep = {a: v for a, v in pairs.items()
                if v and (a[1] or a[0] == int(p/2 > 1-p))}
        beta = sum(keep.values())
        assert beta == max(1-p/2, p)
        assert len({y for x, y in keep}) == len(keep)
        # q/P is constant on the retained set, so G = -log beta.
        assert all(v/beta/pairs[a] == 1/beta for a, v in keep.items())


if __name__ == "__main__":
    total = sum(race(a, b, c, m)
                for a, b, m in product(range(1, 5), range(1, 5), range(1, 4))
                for c in range(1, min(a, b)+1) if m*a+b-c <= 8)
    print("Enumerated races, budget splits:", total, split())
    hist = {F(0): F(3, 7), F(1, 7): F(3, 7), F(2, 5): F(1, 7)}
    for n, k in product(range(1, 9), range(10)):
        clipped(hist, F(1, 2**k), n)
    singular()
    print("Three-point mixtures: 80. Singular priors: 25.")
    for n in (4, 16, 64, 256, 1024):
        print("n, retained exponent for redundant U:", n, rare(n))
