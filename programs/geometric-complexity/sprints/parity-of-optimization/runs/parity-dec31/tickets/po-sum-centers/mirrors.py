"""Exact replay of the two-coordinate fan, using only fixed slope data."""
from fractions import Fraction as F
from itertools import product
from replay import dot


def plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def negate(x):
    return -x[0], -x[1]


def delta(x, y):
    return plus(x, negate(y))


def determinant(x, y):
    return x[0]*y[1] - x[1]*y[0]


def two_coordinates(price, budget):
    """Follow the two positive slots to the first exposed nonzero row.
    All comparisons afterwards can only add directions to the all-wire sum.
    """
    zero = (0, 0)
    p = ((1, 0), zero)
    q = ((0, 1), zero)

    def gap(x):
        return delta(*x)

    def add(x, y):
        return plus(x[0], y[0]), plus(x[1], y[1])

    def neg(x):
        return x[::-1]

    class Exposed(Exception):
        pass

    def compare(x, y):
        left, right = plus(x[0], y[1]), plus(x[1], y[0])
        d = delta(left, right)
        assert d == delta(gap(x), gap(y)) and d != zero
        score = dot(d, price)
        if score == 0:
            raise Exposed(d)
        return (left if score > 0 else right), plus(x[1], y[1])

    def fold(x):
        return compare(x, neg(x))

    def independent(x, y):
        assert abs(determinant(gap(x), gap(y))) == 1

    try:
        a = fold(p)
        b = fold(q)
        for j in range(budget+1):
            independent(a, b)
            assert 1 <= dot(gap(b), price) <= 2**(budget-j)
            powers = [b]
            for _ in range(1, budget):
                powers.append(add(powers[-1], powers[-1]))
            for k in reversed(range(budget)):
                a = fold(add(a, neg(powers[k])))
                independent(a, b)
                assert 0 <= dot(gap(a), price) <= 2**k * dot(gap(b), price)
            c = neg(compare(neg(a), add(a, neg(b))))  # min(a,b-a)
            independent(c, b)
            compare(c, (zero, zero))
            assert 0 < 2*dot(gap(c), price) <= dot(gap(b), price)
            a, b = b, c
    except Exposed as event:
        (d,) = event.args
        assert d != zero and dot(d, price) == 0
        return d
    raise AssertionError("missing first nonzero exposed row")


def check_lifts():
    n = 4
    coords = range(n)
    unit = [tuple(int(i == j) for i in coords) for j in coords]
    box = list(product((0, 1), (0, -1), (0, -1), (0, -1)))
    cases = 0
    for w in product(range(-2, 3), repeat=n):
        if not any(w):
            continue
        r = max(coords, key=lambda j: abs(w[j]))
        edges = {}
        for i in coords:
            if i == r:
                continue
            a, b = two_coordinates((w[r], w[i]), 1)
            assert b and F(a, b) == -F(w[i], w[r])
            edges[i] = tuple(unit[i][j] + F(a, b)*unit[r][j] for j in coords)
        for h in box:
            # All displacements with fixed coordinate signs, even beyond word columns.
            residual = F(dot(h, w), w[r])
            assert abs(residual) <= n
            target = tuple(residual*unit[r][j] + sum(h[i]*z[j] for i, z in edges.items())
                           for j in coords)
            assert h == target
            for sign in (-1, 1):
                if sign*dot(h, w) >= 0:
                    assert -sign*residual*w[r] <= 0
                    for i in edges:
                        assert (-sign*h[i]) * (sign if i == 0 else -sign) <= 0
                    cases += 1
    print("624 nonzero 4-coordinate prices, jointly oriented unit moves:", cases)


def main():
    for budget in (0, 1, 3, 6):
        m = 2**budget
        for z in product(range(-m, m+1), repeat=2):
            two_coordinates(z, budget)
        print("bits", budget, "signed pairs", (2*m+1)**2)
    check_lifts()


if __name__ == "__main__":
    main()
