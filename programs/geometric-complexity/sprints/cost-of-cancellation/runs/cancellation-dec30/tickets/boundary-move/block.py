"""Small-group and arithmetic checks for the universal local piece."""

from collections import Counter
from itertools import combinations
from math import gcd, lcm

from check import A, ID, S, conjugate, inv, mul, order, power


def lens_orders():
    assert lcm(*order.values()) == 60
    for m in (3, 4):
        chern = sum(i*j for i, j in combinations(range(m), 2))
        assert gcd(chern, m) == 1
    # All positive multiples of 60 in one full period modulo 3600.
    cases = Counter()
    for q in range(60, 3601, 60):
        def image(j):
            assert q % j == 0
            d = q // gcd(q, (q // j)**2)
            assert d == j // gcd(j, q // j)
            return d
        assert (image(3) == image(4) == 1) == (q % 720 == 0)
        assert (image(60) == 1) == (q % 3600 == 0)
        if q % 720 == 0:
            assert image(60) == (1 if q == 3600 else 5)
            assert gcd(37**2 - 1, image(60)) == 1
            assert (image(5) == 1) == (q == 3600)
            cases[image(60)] += 1
    assert cases == {5: 4, 1: 1}
    print("orders modulo 3600", sorted(cases.items()))


def extensions():
    # Enumerate the boundary images of all candidate homomorphisms
    # C12 x S5 -> S5 via the possible S5-factor maps.
    z = next(g for g in S if order[g] == 5)
    subgroup = {power(z, j) for j in range(5)}
    assert {conjugate(g, z) for g in A} & subgroup == {z, inv(z)}
    assert power(z, 37) in {conjugate(g, z) for g in S} and 37 % 12 == 1
    involutions = [t for t in S if mul(t, t) == ID]
    assert len(involutions) == 26
    maps = [tuple(ID if g in A else t for g in S) for t in involutions]
    maps.extend(tuple(conjugate(t, g) for g in S) for t in S)
    assert len(set(maps)) == 146
    counts = Counter()
    for values in maps:
        b = values[S.index(z)]
        generators = [values[i] for i, g in enumerate(S) if g not in A and order[g] == 2]
        for a in S:
            if 12 % order[a] or any(mul(g, a) != mul(a, g) for g in generators):
                continue
            h = mul(a, b)
            assert power(h, 25) == a and power(h, 36) == b
            counts[h] += 1
    assert counts.keys() == set(S)
    for s in S:
        if order[s] == 5:
            assert counts[s] == 5
        else:
            assert counts[s] == sum(mul(t, s) == mul(s, t) for t in involutions)
    assert counts[ID] == max(counts.values()) == 26
    print("extensions per action, number of actions", sorted(Counter(counts.values()).items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable Python assertions")
    lens_orders()
    extensions()
