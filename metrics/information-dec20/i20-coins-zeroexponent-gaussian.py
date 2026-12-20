"""Exact weight TV, pair interaction variance and the replica second moment."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, cos, erf, log, sin, sqrt


def distance(m, r):
    # Both binomial sums represented on denominator 2**n.
    n = 2*m+r
    b = 1
    paired = [0]*(n+1)
    for j in range(m+1):
        for s in range(r+1):
            paired[2*j+s] += b*comb(r, s) << m
        b = b*(m-j)//(j+1)
    b = 1
    diff = 0
    for k in range(n+1):
        diff += abs(paired[k]-b)
        b = b*(n-k)//(k+1)
    assert sum(paired) == 1 << n
    return F(diff, 2 << n)


def variance():
    signs = list(product((-1, 1), repeat=2))
    total = 0
    for a, b, r, s in product(range(9), range(9), (-1, 1), (-1, 1)):
        def row(t, u):
            return {(x, y): F(t if x == 1 else 8-t, 8) if x*y == u else F(0)
                    for x, y in signs}
        p, q = row(a, r), row(b, s)
        def f(x, z):
            return x[0]*z[0]+x[1]*z[1]
        mean = sum(p[x]*q[z]*f(x, z) for x, z in product(signs, repeat=2))
        h = {(x, z): f(x, z)+mean-sum(p[u]*f(u, z)+q[u]*f(x, u) for u in signs)
             for x, z in product(signs, repeat=2)}
        v = sum(p[x]*q[z]*h[x, z]**2/2 for x, z in h)
        assert v == (1+r*s)**2*F(a*(8-a)*b*(8-b), 512)
        if a == b == 4 and r == s:
            assert v == 2
        total += 1
    return total


def replica(n, t):
    # The hidden description preserves a prefix, then the parity of
    # the remaining inputs. The variance identity is checked two ways.
    words = list(product((-1, 1), repeat=n))
    freq = Counter()
    d = {x: (x[:int(sqrt(n))], sum(x[int(sqrt(n)):]) % 4) for x in words}
    freq.update(d.values())
    angle = t/sqrt(n)
    second = 0
    for z in words:
        averages = Counter()
        for x in words:
            a = angle*sum(u*v for u, v in zip(x, z))
            averages[d[x]] += complex(cos(a), sin(a))/freq[d[x]]
        second += sum(freq[key]*abs(y)**2 for key, y in averages.items())/len(words)**2
    via_pairs = sum(cos(2*angle)**sum(u != v for u, v in zip(x, y))/freq[d[x]]
                    for x, y in product(words, repeat=2) if d[x] == d[y])/len(words)
    assert abs(second-via_pairs) < 1e-10


if __name__ == "__main__":
    print("Pair variance laws:", variance())
    for n, t in product(range(2, 9), (0.1, 0.8, 2.0)):
        replica(n, t)
    print("Replica comparisons:", 21)
    limit = erf(sqrt(log(2)))-erf(sqrt(log(2)/2))
    print("Gaussian limit:", limit)
    for m in (10, 100, 1000, 5000):
        ds = [float(distance(m, r)) for r in (1, 2)]
        assert all(abs(t-limit) < 1/m for t in ds)
        print("Pairs, TV with one and two leftovers:", m, *ds)
