"""Finite checks for hidden spin marginal width. Python 3.13, standard library."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from random import Random


def compare_hidden():
    # Direct sum vs. elimination of the last hidden bit with all incident factors.
    rng = Random(321024)
    count = interactions = 0
    n, h = 4, 3
    vertices = range(n+h)
    hidden_pairs = list(combinations(range(n, n+h), 2))
    for mask in range(1 << len(hidden_pairs)):
        edges = [e for e in combinations(vertices, 2)
                 if e[0] < n or mask >> hidden_pairs.index(e) & 1]
        factors = {(u,): rng.randint(2, 11) for u in vertices}
        factors.update({e: rng.randint(2, 11) for e in edges})
        p = 1 + n + h + comb(n, 2) + n*h + mask.bit_count()
        assert len(factors) + 1 == p
        for x in product(range(2), repeat=n):
            direct = sum(prod(c for e, c in factors.items()
                              if all((x+y)[i] for i in e))
                         for y in product(range(2), repeat=h))
            reduced = 0
            for z in product(range(2), repeat=h-1):
                unpinned = x + z
                val = prod(c for e, c in factors.items()
                           if max(e) < n+h-1 and all(unpinned[i] for i in e))
                t = prod(c for e, c in factors.items() if max(e) == n+h-1
                         and all(unpinned[i] for i in e[:-1]))
                reduced += val*(1+t)
            assert reduced == direct
            count += 1
            interactions += bool(mask)
    return count, interactions


def check_ratio():
    # All variable likelihood tails and all three-sample events for two words.
    count = lower = upper = 0
    for f, r in product(product([1, 3, 7, 19], repeat=2), repeat=2):
        z = [sum(a*b**j for a, b in zip(f, r)) for j in range(3)]
        p = [F(a, z[0]) for a in f]
        q = [F(a*b, z[1]) for a, b in zip(f, r)]
        c = F(z[0]*z[2], z[1]**2)
        assert c == sum(v*v/u for u, v in zip(p, q))
        low = sum(u for u, v in zip(p, q) if 8*v < u)
        high = sum(u for u, v in zip(p, q) if v > 8*u)
        lower += low > 0
        upper += high > 0
        tv = abs(p[0]-q[0])
        assert 7*low <= 8*tv and 7*high <= tv
        pp, qq = [[prod(w[i] for i in seq)
                   for seq in product(range(2), repeat=3)] for w in (p, q)]
        for mask in range(256):
            u, v = [sum(w[i] for i in range(8) if mask >> i & 1)
                    for w in (pp, qq)]
            assert v*v <= u*c**3
            count += 1
    assert lower and upper
    return count, lower, upper


def check_walsh():
    rng = Random(87463)
    checks = high = 0
    for n in range(4, 10):
        triples = [k for k in range(2**n) if k.bit_count() == 3]
        for _ in range(6):
            support = [0] + rng.sample(range(1, 2**n), 2*n)
            weights = [(s, t, rng.randint(-9, 9)) for s, t in combinations(support, 2)]
            def chi(s, x):
                return (-1)**((x & s).bit_count())
            values = [sum(a*chi(s, x)*chi(t, x) for s, t, a in weights)
                      for x in range(2**n)]
            high += any((s ^ t).bit_count() > 3 and a for s, t, a in weights)
            for k in triples:
                direct = sum(chi(k, x)*v for x, v in enumerate(values))
                assert direct == 2**n * sum(a for s, t, a in weights if s ^ t == k)
                checks += 1
    return checks, high


def contractions():
    # Arbitrary weights depend on the whole tensor. Each fixed record retains
    # only its contractions even if scores are squared before normalization.
    rng = Random(894334)
    bits = list(product([-1, 1], repeat=2))
    g = {idx: rng.randint(-7, 7) for idx in product(range(2), repeat=4)}
    count = 0
    laws = []
    for s, t in product(bits, repeat=2):
        c = {(i, j): sum(g[i, j, p, q] * s[p] * t[q]
                         for p, q in product(range(2), repeat=2))
             for i, j in product(range(2), repeat=2)}
        weights = []
        for x, y in product(bits, repeat=2):
            direct = sum(v*(x[i]*s[p])*(y[j]*t[q]) for (i, j, p, q), v in g.items())
            reduced = sum(v*x[i]*y[j] for (i, j), v in c.items())
            assert direct == reduced
            weights.append(1 + reduced**2)
            count += 1
        laws.append([F(w, sum(weights)) for w in weights])
    from math import sqrt
    raw = [abs(t) for t in g.values()]
    mix = [F(t, sum(raw)) for t in raw]
    law = [sum(w*q for w, q in zip(mix, col)) for col in zip(*laws)]
    assert sum(law) == 1
    affinity = lambda a, b: sum(sqrt(u*v) for u, v in zip(a, b))
    for p in laws:
        assert affinity(p, law) <= sum(sqrt(w)*affinity(p, q)
                                        for w, q in zip(mix, laws)) + 1e-12
    return count


if __name__ == "__main__":
    print("hidden sums and sums with hidden edges", *compare_hidden())
    print("three-draw events and tail examples", *check_ratio())
    print("Walsh coefficients and cases with high input terms", *check_walsh())
    print("fixed record contractions", contractions())
