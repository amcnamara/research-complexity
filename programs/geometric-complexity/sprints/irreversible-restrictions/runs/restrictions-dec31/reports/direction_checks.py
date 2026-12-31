"""Exact controls for directions.md. No enumeration of lift optima."""
from fractions import Fraction as F
from itertools import product
from math import comb


def gap(a, b):
    t = (a & b).bit_count()
    return 1 - t + comb(t, 2)


def block_checks():
    pairs = directions = disjoint = 0
    for s in range(1, 8):
        marker = 1 << s
        both = 3 << s
        rows = range(1 << s)
        signs = set()
        mass = 0
        for a0 in rows:
            a = both | a0
            assert gap(a, 0) == 1 and gap(a, marker) == 0
            signs.add(tuple(2 * gap(a, 1 << h) - gap(a, marker)
                            - gap(a, 0) for h in range(s)))
            for h in range(s):
                e = 1 << h
                assert 2 * gap(a, e) - gap(a, marker) - gap(a, 0) == (
                    -1 if a & e else 1)
                directions += 1
            for b in range(1 << (s + 2)):
                t = (a & b).bit_count()
                assert 2 * gap(a, b) == (t-1) * (t-2)
                assert gap(a, b) >= 0 and (gap(a, b) == 0) == (t in (1, 2))
                pairs += 1
            count = sum(a & b == 0 for b in rows)
            assert count == 2 ** (s - a0.bit_count())
            assert F(count, 3**s) * F(3, 2)**s <= 1
            mass += count
        assert len(signs) == len(rows) and mass == 3**s
        disjoint += mass
    return pairs, directions, disjoint


def switches():
    count = 0
    for i, j in product(range(1, 10), range(11)):
        rho, z = F(i, 10), F(j, 10)
        v = z * (1-rho)
        rows = (v, z-v, 1-rho-v, rho+v-z)
        assert min(rows) >= 0
        assert rows[0] + rows[1] == z and rows[2] + rows[3] == 1-z
        assert tuple(t == 0 for t in rows) == (z == 0, z == 0, z == 1, z == 1)
        count += 1
    for i, j, k in product(range(1, 8), range(-8, 9), range(-8, 9)):
        dr, dv, dz = F(i, 11), F(j, 11), F(k, 11)
        rows = (dv, dz-dv, -dr-dv, dr+dv-dz)
        assert rows[0] + rows[2] == -dr and min(rows[0], rows[2]) < 0
        assert rows[0] + rows[1] == dz and rows[2] + rows[3] == -dz
        count += 1
    return count


if __name__ == "__main__":
    print("block entries, segment evaluations, disjoint pairs", block_checks())
    print("switch positions and directions", switches())
