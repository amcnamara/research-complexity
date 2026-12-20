"""Exact small-slice checks and integer stress tests of the pair kernel."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, perm


@cache
def phi(n, a, t, k):
    # Expand the product. For r factors use the draw inside A.
    v = 0
    for r in range(max(0, k-a+t), min(k, t)+1):
        v += ((-1)**(k-r) * comb(k, r) * perm(t, r) * perm(a-t, k-r)
              * perm(a-r, k-r) * perm(n-a-k+r, r))
    return F(v, perm(a, k)*perm(n-a, k))


def slice_words(n, a):
    return [sum(1 << i for i in s) for s in combinations(range(n), a)]


def orthogonal():
    checks = 0
    for n in range(2, 19):
        for a in range(1, n):
            law = {t: F(comb(a, t)*comb(n-a, a-t), comb(n, a))
                   for t in range(max(0, 2*a-n), a+1)}
            for k in range(min(a, n-a)+1):
                assert phi(n, a, a, k) == 1
                dim = comb(n, k) - (comb(n, k-1) if k else 0)
                for z in range(k+1):
                    inner = sum(p * phi(n, a, t, k) * phi(n, a, t, z)
                                for t, p in law.items())
                    assert inner == F(z == k, dim)
                    checks += 1
    return checks


def posterior_tests():
    checks = 0
    for n in range(2, 9):
        for a in range(1, n):
            words = slice_words(n, a)
            # Positive fractional posterior, deterministic cells, rare singleton
            for weights in ([1+x % 4 for x in words], [x % 2 for x in words],
                            [int(x == words[0]) for x in words]):
                posterior = {x: F(w, sum(weights)) for x, w in zip(words, weights) if w}
                overlap = Counter()
                for x, p in posterior.items():
                    for y, q in posterior.items():
                        overlap[(x & y).bit_count()] += p*q
                energy = [sum(p*phi(n, a, t, k) for t, p in overlap.items())
                          for k in range(1, min(a, n-a)+1)]
                assert min(energy) >= 0
                for b in range(n+1):
                    ds = slice_words(n, b)
                    g = [(-1)**((y & 5).bit_count()) for y in ds]
                    mean = F(sum(g), len(ds))
                    signed, marginal = Counter(), Counter()
                    for x, p in posterior.items():
                        for y, response in zip(ds, g):
                            signed[(x & y).bit_count()] += p*(response-mean)/len(ds)
                    for y in ds:
                        marginal[(words[0] & y).bit_count()] += F(1, len(ds))
                    l2 = sum(signed[t]**2 / w for t, w in marginal.items())
                    assert 0 <= l2 <= max(energy)
                    checks += 1
    return checks


def stress():
    checks = 0
    for n in (128, 257, 512, 2048):
        for a in ((n+3)//4, n//2, 3*n//4):
            for t in {max(0, 2*a-n), a*a//n, a*a//n+1, a}:
                delta = F(t, a) - F(a-t, n-a)
                assert phi(n, a, t, 1) == delta
                for k in {2, n//8, n//8+1, min(a, n-a)}:
                    value = abs(phi(n, a, t, k))
                    if k <= n//8:
                        assert value <= delta**2 + F(8, n)
                    elif abs(delta) <= F(1, 8):
                        assert value <= F(15, 16)**((n+63)//64)
                    assert value <= 64*delta**2 + F(1024, n)
                    checks += 1
    return checks


if __name__ == "__main__":
    print("orthogonality:", orthogonal())
    print("projection controls:", posterior_tests())
    print("small and large pair levels:", stress())
