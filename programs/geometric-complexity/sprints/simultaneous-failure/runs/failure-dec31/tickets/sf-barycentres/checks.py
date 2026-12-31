"""Small exact tests for the mixture arguments. No optimization routines."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def tiny_rank(matrix):
    """Minor test only for at most three rows and three columns."""
    nr, nc = len(matrix), len(matrix[0])
    assert max(nr, nc) <= 3
    if nr == nc == 3:
        (a, b, c), (d, e, f), (g, h, i) = matrix
        if a * (e*i - h*f) - b * (d*i - g*f) + c * (d*h - g*e):
            return 3
    for u, v in combinations(matrix, 2):
        for j, k in combinations(range(nc), 2):
            if u[j] * v[k] != v[j] * u[k]:
                return 2
    return int(any(any(row) for row in matrix))


def net_change():
    # Three nested column sets with right endpoints in common.
    # Later matching entries of the final table are zero. Its difference
    # from the original is arbitrary below the diagonal.
    cases = raw_fails = 0
    for z in product((-1, 0, 1), repeat=9):
        change = [z[3*i:3*i+3] for i in range(3)]
        increments = 0
        raw = 0
        for h in range(3):
            matching = [row[h:] for row in change[:h+1]]
            previous = tiny_rank(matching[:-1]) if h else 0
            increments += tiny_rank(matching) - previous
            raw += int(any(matching[-1]))
        r = tiny_rank(change)
        assert 0 <= increments <= r
        raw_fails += raw > r
        cases += 1
    assert raw_fails > 0
    return cases, raw_fails


def group_readings():
    # Old changes u,v. The remaining hidden coordinate w has opposite
    # signs in each pair of fresh rows. Each pair kills w but can have
    # either sign on the hidden change relative to the common table.
    cases = 0
    for u, v in product(product((-1, 0, 1), repeat=3), repeat=2):
        signed = [u, v, tuple(-x-y for x, y in zip(u, v))]
        assert tiny_rank(signed) == tiny_rank([u, v])
        for w in (-2, 0, 2):
            for column in range(3):
                actual = []
                for j in range(3):
                    base = 5 + (j == column)
                    actual.extend([base + signed[j][column] + w, 5 - w])
                assert min(actual) >= 0
                assert sum(actual) == 31
                assert all(actual[2*j] + actual[2*j+1] ==
                           10 + (j == column) + signed[j][column]
                           for j in range(3))
                cases += 1
    return cases


def extend(p, q, r):
    return p, q, r, p + q - r


def interpolation():
    # These three evaluation coordinates have determinant one. The fourth
    # evaluation has all three coefficients of absolute value one.
    b, dimension = 2, 3
    steps = 4*b*dimension
    shift = F(1, 4*b)
    cases = unsafe_before_shift = 0
    for pt in product((F(i, 17) for i in range(18)), repeat=dimension):
        f = extend(*pt)
        if min(f) < 0 or max(f) > 1:
            continue
        left = [min(int(x*steps), steps-1) for x in pt]
        theta = [x*steps-a for x, a in zip(pt, left)]
        total = [F(0)] * len(f)
        mass = F(0)
        for bits in product((0, 1), repeat=dimension):
            weight = prod(t if bit else 1-t for t, bit in zip(theta, bits))
            corner = extend(*(F(a+bit, steps) for a, bit in zip(left, bits)))
            assert min(corner) >= -shift
            unsafe_before_shift += int(min(corner) < 0 and weight > 0)
            for j, entry in enumerate(corner):
                total[j] += weight * (entry + shift)
            mass += weight
        assert mass == 1
        assert total == [x+shift for x in f]
        cases += 1
    assert unsafe_before_shift > 0
    return cases, unsafe_before_shift


def complementary_mixtures():
    # Exact double moments over three selectors, three controls, five
    # payload positions including the reference, and one spare bit.
    def display(word):
        return word + tuple(i*j for i, j in combinations(word, 2))

    def twice(base, y):
        z = tuple(1-t for t in y)
        return tuple(x+w for x, w in zip(display(base+y+(0,)), display(base+z+(0,))))

    cases = 0
    common = {}
    for j, x in product(range(3), product((0, 1), repeat=3)):
        base = tuple(int(i == j) for i in range(3)) + x
        reference = twice(base, (0,)*5)
        for b in product((0, 1), repeat=4):
            y = (0,)+b
            d = tuple(z-u for z, u in zip(twice(base, y), reference))
            assert common.setdefault(b, d) == d
            for a in product((0, 1), repeat=4):
                if not any(a):
                    continue
                target = (1-sum(i*h for i, h in zip(a, b)))**2
                for sign in (-1, 1):
                    z = tuple(sign*(1-2*t) for t in y)
                    # Four times the square after expansion to degree two.
                    s = 2-sum(a)
                    square = s*s + 2*s*sum(i*z[0]*t for i, t in zip(a, z[1:]))
                    square += sum(i*h*t*v for i, t in zip(a, z[1:])
                                  for h, v in zip(a, z[1:]))
                    assert square == 4*target
                    cases += 1
    return cases


if __name__ == "__main__":
    print("nested matrices, failures of raw addition", *net_change())
    print("grouped readings", group_readings())
    print("payments, positive-weight negative corners", *interpolation())
    print("complementary word prices", complementary_mixtures())
