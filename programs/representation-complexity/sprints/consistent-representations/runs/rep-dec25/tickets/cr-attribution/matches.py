"""Small controls for the attribution of the mixed weighted bound."""
from itertools import combinations, product
from fractions import Fraction as F


def charge(a, b, D):
    return sum(x*y for i, x in enumerate(a) for j, y in enumerate(b)
               if i ^ j not in D)


def check():
    # Test every possible fixed ignored set at p=8 on this seven-point set.
    full = range(8)
    I = set(range(7))
    a = [int(i in I) for i in full]
    assert [min(charge(a, a, {0, *tail})
                for tail in combinations(range(1, 8), size-1))
            for size in range(4, 8)] == [24, 18, 12, 6]
    D = set(range(7))
    assert {i ^ j for i, j in product(I, repeat=2)} - D == {7}
    assert charge(a, a, D) == 6

    # With a separate ignored set on each row the claimed upper bound fails.
    I = set(range(5))
    moving = {i: {i ^ j for j in I} for i in I}
    assert all(0 in d and len(d) == 5 for d in moving.values())
    assert sum(i ^ j not in moving[i] for i in I for j in I) == 0
    assert len(I) > 4

    # Fractional weights in F_2^4, spanning beyond the first eight positions.
    I = [0, 1, 2, 3, 4, 8, 11]
    v, a, b = ([F(0)]*16 for _ in range(3))
    for j, i in enumerate(I):
        v[i] = F(10-j, 10)
        a[i] = F(2+j, 3)
        b[i] = v[i] / a[i]
    assert sum(v) > 4
    u = sorted(v, reverse=True)
    copies = [sum(u[i]*u[i ^ z] for i in range(8)) for z in range(8)]
    assert min(copies) >= 2*sum(v)-8
    for D in ({0, 1, 3, 8}, {0, 1, 2, 3, 8, 9}, set(range(7))):
        ell = 8-len(D)
        assert charge(a, b, D) >= charge(v, v, D) >= charge(u, u, range(len(D)))
        assert charge(u, u, range(len(D))) >= ell*(2*sum(v)-8)

    cell = [F(3**(6-x.bit_count()), 4**6) for x in range(64)]
    assert sum(cell) == 1 and min(cell) > 0
    assert max(cell) - F(1, 8) - F(1, 100) == F(4401, 102400)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
    print("fixed, moving, fractional and full-support controls passed")
