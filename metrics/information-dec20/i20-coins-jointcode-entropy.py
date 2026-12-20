"""Finite checks for the raw entropy reduction. No regularization assumption."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial


def normalization():
    # At alpha=1/2 the input weights before normalization have square D_x E_x.
    # Exponentiate twice (6) with the common input normalizer removed.
    cases = 0
    for row in product(range(-2, 3), repeat=5):
        u, v = row[:3], row[3:]
        a, b = [[F(2)**(-2*p) for p in w] for w in (u, v)]
        d, e = sum(a), sum(b)
        for y, z in product(range(3), range(2)):
            assert d*e*(a[y]/d)*(b[z]/e) == F(2)**(-2*(u[y]+v[z]))
            cases += 1
    return cases


def separate_permutations():
    # Correlated types, not necessarily independent, yield a uniform law on
    # each product of type classes. Test with all alignments of two binary words.
    controls = 0
    for n in range(1, 5):
        perms = tuple(permutations(range(n)))
        patterns = {}
        for w in product(range(2), repeat=n):
            patterns[w] = Counter(tuple(w[i] for i in p) for p in perms)
        for u, v in product(patterns, repeat=2):
            uv = Counter({(x, y): p*q for x, p in patterns[u].items()
                          for y, q in patterns[v].items()})
            assert len(set(uv.values())) == 1
            assert sum(uv.values()) == factorial(n)**2
            assert set(uv) == {(x, y) for x, y in product(patterns, repeat=2)
                               if sum(x) == sum(u) and sum(y) == sum(v)}
            controls += 1
    return controls


def edge_tests():
    # alpha=1/2, b=1/4. Erasure offset: D(3/8||1/2)< 1/16 bits.
    assert F(3, 4)**6 * F(5, 4)**10 < 2
    # Rare offset: if epsilon = 2^-256 and v >= 2^-64, minimal input divergence
    # already exceeds epsilon. D(v||eps) >= v*(log2(v/eps)-2) for v>eps.
    assert F(192-2, 2**64) > F(1, 2**256)
    # b*(w/v)*64 <= 1/2 => w/v <= 1/32. h(1/32)<1/2.
    assert F(1, 4)*F(1, 32)*64 == F(1, 2)
    assert 32*F(32, 31)**31 < 2**16
    cases = 0
    for t, lam in product(range(1, 40), repeat=2):
        if t + lam >= 40:
            continue
        a = F(1, 2)
        b = a*(1-F(t, 40))
        c = a*F(lam, 40)
        weights = (a-b+c, b-c, 1-a-c, c)
        assert min(weights) > 0 and sum(weights) == 1
        assert (a-b)/a == F(t, 40) and c/a == F(lam, 40)
        cases += 1
    return cases


if __name__ == "__main__":
    print("normalization entries", normalization())
    print("independent permutations", separate_permutations())
    print("two strict offset checks and dual triples", edge_tests())
