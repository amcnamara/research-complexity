"""Exact checks for a defective chain, tags, and rare visible states."""

from fractions import Fraction as F
from itertools import permutations, product


def times(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def check_defect():
    idx = range(3)
    u, v = (1, -1, 0), (1, 1, -2)
    nil = [[F(i*j, 24) for j in v] for i in u]
    assert nil[0][0] and times(nil, nil) == [[0]*3]*3
    base = [[F(1, 6) + F(i == j, 2) + nil[i][j] for j in idx] for i in idx]
    assert all(min(row) > 0 and sum(row) == 1 for row in base)
    assert all(sum(col) == 1 for col in zip(*base))
    mass = F(1, 3)
    tags = [1 - F(1, 2**90), F(1, 2**90), F(0)]
    power = base
    checks = 0
    for g in range(100):
        k = g+1
        for i, j in product(idx, repeat=2):
            assert power[i][j] == mass + F(1, 2**k) * (
                (i == j) - mass + 2*k*nil[i][j])
            for a, b in product(tags, repeat=2):
                joint = mass*a*power[i][j]*b
                ref = mass**2*a*b
                assert joint <= 3*ref
                assert abs(joint - ref) <= 3*6**2 * F(3, 4)**g * 3*ref
                checks += 1
        assert 2**k * (3*power[0][0]-1) == 2 + F(k, 4)
        power = times(power, base)
    # Start from a relative half-ball, then condition on state i.
    for initial in permutations((mass/2, mass, 3*mass/2)):
        for i, j in product(idx, repeat=2):
            assert initial[i]*base[i][j] <= 9*initial[i]*mass
            assert base[i][j] <= 3*mass
    return checks


def check_rare():
    checks = 0
    for bits in (2, 15, 90, 256):
        t = F(1, 2**bits)
        row = (t, 1-t)
        base = [[(F(i == j) + row[j])/2 for j in range(2)] for i in range(2)]
        power = base
        for g in range(60):
            rare_ratio = power[0][0]/t - 1
            assert rare_ratio == (1/t-1)/2**(g+1)
            assert rare_ratio <= 3*6*F(3, 4)**g/t
            checks += 1
            power = times(power, base)
    return checks


if __name__ == "__main__":
    print("defective tagged pairs", check_defect())
    print("rare-state ratios", check_rare())
