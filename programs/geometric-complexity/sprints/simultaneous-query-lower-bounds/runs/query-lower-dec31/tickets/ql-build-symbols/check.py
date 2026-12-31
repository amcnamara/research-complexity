"""Exact finite controls for conditioning.md. Only the Python standard library."""

from fractions import Fraction as F
from itertools import product
from math import prod


def avg(values):
    values = tuple(values)
    return F(sum(values), len(values))


def test_minimizers():
    # Three input bits. Weighted, discontinuous, mutually dependent partitions.
    cube = tuple(range(8))
    slots = (
        (0, 0, 0, 1, 1, 1, 2, 2),
        (0, 1, 2, 0, 2, 1, 1, 2),
        (0, 1, 0, 1, 1, 0, 1, 2),
        (1, 1, 1, 2, 0, 0, 1, 1),
    )
    letters = tuple(range(3))
    table = {}
    for h, addr in enumerate(slots):
        for a in letters:
            table[h, a] = tuple(
                0 if addr[x] != a else (-1)**(x + x//3) * (1 + (x*x + h*x) % 5)
                for x in cube)
    lo = {i: min(abs(v) for v in row if v) for i, row in table.items()}
    subsets = [tuple(x for x in cube if (mask >> x) & 1) for mask in range(1, 256)]
    energies = {Y: {i: avg(row[x]**2 for x in Y) for i, row in table.items()}
                for Y in subsets}
    sizes, comparisons = [], 0
    for price in (1, 7, 24, 32, 45, 60, 72, 96, 128, 256):
        # Use unnormalized f. The maximum cancels in B M.
        coeff = {i: F(8 * (len(table) + price + 1), lo[i]**2) for i in table}
        def potential(Y):
            return F(len(cube), len(Y))**price * prod(
                1 + coeff[i] * value for i, value in energies[Y].items())
        costs = {Y: potential(Y) for Y in subsets}
        Y = min(costs, key=costs.get)
        sizes.append(len(Y))
        M = {i: val for i, val in energies[Y].items() if val}
        assert all(coeff[i]*val >= 1 for i, val in M.items())
        for g, addr in enumerate(slots):
            groups = {b: tuple(x for x in Y if addr[x] == b) for b in letters}
            avg_ratio, entropy_cost = F(1), F(1)
            for b, group in groups.items():
                if not group:
                    continue
                count = len(group)
                p = F(count, len(Y))
                ratio = F(1)
                for i, m in M.items():
                    t = coeff[i] * m
                    r = p * energies[group][i] / m
                    s = (p + t*r)/(1+t)
                    assert 0 <= r <= 2*s
                    # Rational stronger form of (3) using 2 s <= 4 p + 2 (s-p)^2/s.
                    assert r <= 4*p + 2*(s-p)**2/s
                    assert s/p == (1 + coeff[i]*energies[group][i])/(1+t)
                    ratio *= s/p
                    k = g, b
                    if i[0] == g or k not in M:
                        continue
                    inner = avg(table[i][x]*table[k][x] for x in Y)
                    reverse = avg(table[k][x]**2 * bool(table[i][x]) for x in Y)/M[k]
                    assert inner**2/(m*M[k]) <= r*reverse
                    comparisons += 1
                assert ratio / p**price == costs[group] / costs[Y] >= 1
                avg_ratio *= ratio**count
                entropy_cost *= (1/p)**(price*count)
            assert avg_ratio * entropy_cost >= 1
    assert len(set(sizes)) >= 3
    print("255 subsets per price, minimizer sizes", sizes, "overlaps", comparisons)


def walsh(a, b):
    return (-1)**((a & b).bit_count())


def test_nonaffine():
    # Each address contains three input bits and their common nonlinear correction.
    # One side in the standard basis and one in a dense Walsh basis.
    u, m = 16, 6
    corr = (1 << 180) + 1
    cube = tuple(range(1 << m))
    def address(z, side):
        gate = int(bool(z & 1) and bool(z & 8))
        return ((z >> (3 * side)) & 7) + 8 * gate
    def coeff(side, a, i, s):
        bit = i - side*3
        direct = walsh(a, 1 << bit) if 0 <= bit < 3 else 0
        return direct + (-1)**side * (a >> 3) * (1 + i + s) * corr
    def form(side, h, a, i, s):
        weight = walsh(h, s) if side else u * int(h == s)
        return weight * coeff(side, a, i, s)
    labels = {(side, h, a) for side, h, a in product(range(2), range(u), range(u))}
    checks = 0
    for z in cube:
        selected = {(side, h, address(z, side)) for side, h in product(range(2), range(u))}
        assert len(selected) == 2*u and selected <= labels
        for i, s in product(range(m), range(u)):
            rows = [(side, h, form(side, h, a, i, s)) for side, h, a in selected]
            for out in range(u):
                answer = sum(value * (walsh(h, out) if side else int(h == out))
                             for side, h, value in rows)
                assert answer == u * int(out == s) * walsh(z, 1 << i)
                checks += 1
    for side in range(2):
        assert len({address(z, side) for z in cube}) == 12
        assert address(0, side) ^ address(1, side) ^ address(8, side) ^ address(9, side) == 8
    print("nonlinear example, labels", len(labels), "read", 2*u, "scalar checks", checks)


def test_exception():
    # A full-span perturbation of a block despite unchanged answers and calls.
    m = 10
    for a in range(1 << m):
        original = sum(walsh(z, a) * int(z % 4 == 0) for z in range(1 << m))
        assert original == ((1 << (m-2)) if a < 4 else 0)
        assert original - 1 != 0
    print("one exceptional address, support sizes", 4, 1 << m)


if __name__ == "__main__":
    test_minimizers()
    test_nonaffine()
    test_exception()
