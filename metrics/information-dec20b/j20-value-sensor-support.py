"""Exact support, erasure and posterior checks for four-letter product sensors."""
from fractions import Fraction as F
from itertools import product, permutations
from math import prod


def erasure():
    cases = 0
    for n, m, q in product(range(1, 8), range(1, 5), (F(0), F(1, 4), F(1, 2), F(3, 4))):
        failure = q**m
        bayes = 0
        for seen in product((0, 1), repeat=n):
            mass = prod((1-failure if x else failure) for x in seen)
            bayes += mass * F(1, 4)**(n-sum(seen))
            cases += 1
        assert bayes == (1-3*failure/4)**n
    return cases


def check_support():
    # Uniform on each nonempty column. Multiplying a column by its
    # cardinality does not change real rank.
    perms = [(p, (-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4)))
             for p in permutations(range(4))]
    counts = [0, 0]
    missing = 0
    for columns in permutations(range(1, 16), 4):
        det = sum(sign for p, sign in perms if all(x & (1 << j)
                  for x, j in zip(columns, p)))
        if not det:
            continue
        exclusive = []
        for i, x in enumerate(columns):
            a, b, c = (columns[j] for j in range(4) if j != i)
            private = x & ~(a | b | c)
            exclusive.append(private)
            if private == 0:
                missing += 1
                for y in (1, 2, 4, 8):
                    if x & y:
                        # density of x relative to the uniform mixture of
                        # the three other columns is at most 12
                        assert any(v & y and v.bit_count() <= 4*x.bit_count()
                                   for v in (a, b, c))
        clean = all(exclusive)
        assert clean == all(x.bit_count() == 1 for x in columns)
        counts[int(clean)] += 1
    # Unequal positive exclusive masses with one shared output.
    probs = [F(i, 5) for i in (1, 2, 3, 4)]
    assert all(1-p+p*(1-min(probs)/p) == 1-min(probs) for p in probs)
    return counts, missing


def incomparable():
    rare = set("uvw")
    others = [set(x) for x in ("ua", "vb", "wc")]
    family = [rare]+others
    assert all(a-b for a, b in permutations(family, 2))
    assert not rare-set.union(*others)
    assert all(any(sum(y in b for b in family) == 1 for y in a) for a in others)
    # Under the common mixture all six outputs have probability 1/6.
    cases = 0
    for m in range(1, 7):
        # Upper round sqrt(m) so all values are rational.
        den = next(i for i in range(1, m+1) if i*i >= m)
        delta = F(1, 4*den)
        for hits in range(m+1):
            ll = [((1+j*delta)/6)**hits*((1-j*delta)/6)**(m-hits) for j in range(3)]
            assert 4*ll[0]*ll[2] >= 3*ll[1]**2
            for k in (4, 8, 16):
                posterior = k*ll[1]/(k**4*ll[0]+k*ll[1]+ll[2])
                assert posterior <= F(1, k+1)
                cases += 1
    return cases


if __name__ == "__main__":
    print("erasure patterns", erasure())
    print("4x4 full rank (missing, disjoint), missing columns", check_support())
    print("mixture posterior checks", incomparable())
