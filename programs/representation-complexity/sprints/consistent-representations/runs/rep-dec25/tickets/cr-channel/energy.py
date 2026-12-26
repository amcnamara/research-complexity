"""Finite controls for least-squares.md. No recovery algorithm is run."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb, exp, log, log1p, prod


def binomial(s, theta):
    return [comb(s, i)*theta**i*(1-theta)**(s-i) for i in range(s+1)]


def disagreement():
    theta = Q(3, 5)
    p1, p2 = (binomial(s, theta)[1] for s in (1, 2))
    e1, e2 = ((1-theta*s)**2 for s in (1, 2))
    assert p1 > p2 and e1 > e2
    print("One observed count, occupancies 1 and 2. Likelihood:", p1, p2,
          "squared loss:", e1, e2)


def conditional_tests():
    # All pairs of two-row occupancies for k=4. Each pair is realizable
    # by disjoint four-site supports and an appropriate binary design.
    k = 4
    configurations = list(product(range(k+1), repeat=2))
    cases = 0
    for theta in (Q(1, 40), Q(1, 2), Q(3, 5), Q(3, 4), Q(39, 40)):
        p = 1-theta
        v = 1+k*p/theta
        laws = [binomial(s, theta) for s in range(k+1)]
        for i, law in enumerate(laws):
            noise = [y/theta-i for y in range(i+1)]
            assert sum(x*z*z for x, z in zip(law, noise)) == i*p/theta
            fourth = sum(x*z**4 for x, z in zip(law, noise))
            assert fourth <= 3*(v-1)**2 + (v-1)/theta**2
        for a in configurations:
            outcomes = []
            for y in product(*(range(s+1) for s in a)):
                prob = prod(laws[s][j] for s, j in zip(a, y))
                z = tuple(j/theta-s for s, j in zip(a, y))
                outcomes.append((prob, z, sum(t*t for t in z)))
            for b in configurations:
                D = tuple(j-i for i, j in zip(a, b))
                q = sum(t*t for t in D)
                # Use the full four exchanges including undistinguished sites.
                chance = Q(0)
                for prob, z, energy in outcomes:
                    if 2*sum(x*t for x, t in zip(z, D)) >= q:
                        assert q <= 4*energy
                        chance += prob
                rate = theta/(8*k*p+Q(4, 3)*k)
                assert rate >= 1/(11*max(v, k))
                assert float(chance) <= exp(-float(rate*q))+1e-13
                cases += 1
    print("Conditional two-row comparisons:", cases)


def partitions(total, low=1):
    if not total:
        yield ()
    for a in range(low, total+1):
        for tail in partitions(total-a, a):
            yield (a,) + tail


def signed_rows():
    # Every pair of integer partitions of t describes one signed difference
    # up to permutation and zero coordinates. Use convolutions for fair masks.
    count = 0
    for t in range(1, 11):
        for a, b in combinations_with_replacement(list(partitions(t)), 2):
            w = a+tuple(-x for x in b)
            s = len(w)
            law = Counter({0: 1})
            for x in w:
                law += Counter({j+x: q for j, q in law.items()})
            r = sum(x*x for x in w)
            size = 2**s
            assert sum(law.values()) == size
            assert max(law.values()) <= comb(s, s//2)
            assert s*max(law.values())**2 <= size**2
            assert 4*sum(j*j*q for j, q in law.items()) == size*r
            assert 16*sum(j**4*q for j, q in law.items()) <= 3*size*r*r
            assert 12*sum(q for j, q in law.items() if j*j*8 >= r) >= size
            count += 1
    print("Signed fair-mask laws:", count)


def regimes():
    # Dimensionless costs only. In the last three cases plug p into the
    # displayed formula in v2. This does not extrapolate its proof.
    k = 10**6
    for name, p in [("fixed", 0.25), ("rare misses", 1/k),
                    ("rare detection", 1-1/k), ("almost noiseless", 1/k**3)]:
        theta = 1-p
        v = 1+k*p/theta
        L = log1p(k/v)
        cp = theta**2 * log(p/theta)/(2*p-1)
        print(f"{name}: L={L:.6g}, log(1+2Cp)={log1p(2*cp):.6g}")


if __name__ == "__main__":
    disagreement()
    conditional_tests()
    signed_rows()
    regimes()
