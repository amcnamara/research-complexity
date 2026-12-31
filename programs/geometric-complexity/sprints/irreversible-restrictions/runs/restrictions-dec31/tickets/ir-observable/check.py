"""Exact checks on the cut. F is a symbolic bypass with a lower bound."""
from fractions import Fraction as Q
from itertools import product


def pos(x):
    return max(0, x)


def ramp(s, t, j):
    return pos(t - 2 * j * s) - pos(t - (2 * j + 1) * s)


def readings(groups, width, n, b, s, t):
    """Distinct shared and private knots. Each ramp costs two maxima."""
    common = [sum(ramp(s, t, g * n + j + 1) for j in range(n))
              for g in range(groups)]
    return [max(b, Q(common[i // width] + ramp(s, t, groups*n+i+1), n+1))
            for i in range(groups * width)]


def suffix(f, a, b, z):
    cap = pos(a)
    total = sum(min(cap, max(-cap, x)) for x in z)
    return max(f, pos(b - cap) + Q(total, len(z)))


def grid():
    # F ranges over a superset of the true values, including ties.
    count = 0
    for a, b, d, t in product(range(-2, 3), range(-3, 4), range(-2, 3),
                               (0, 2, Q(13, 2), 9, 13, 21, 32, 55)):
        parent = readings(3, 3, 2, b, max(0, -a, d), t)
        child = readings(3, 3, 2, b, pos(-a), t)
        if a > 0:
            assert child == [pos(b)] * len(child)
        for f in range(-3, 5):
            target = max(f, pos(b))
            if f >= d:
                assert suffix(f, a, b, parent) == target
            assert suffix(f, a, b, child) == target
            assert suffix(f, a, b, [pos(b)] * len(child)) == target
            assert suffix(f, a, b, [a, 2*b - a]) == target
            count += 1
    return count


def signed_rows(groups, width, n):
    """Second differences at each private knot, with all cross columns."""
    length = groups * width
    half = Q(1, 2)
    for i in range(length):
        knot = 2 * (groups * n + i + 1)
        z = [3] * length
        z[i] = 0
        # The suffix wins strictly with all other coordinates saturated.
        base = suffix(1, 2, -1, z)
        assert base > 1
        beta = [Q(int(j == i), length) for j in range(length)] + [1]
        for sign in (-1, 1):
            point = z[:]
            point[i] += sign * half
            assert suffix(1, 2, -1, point) - base == sign * half / length

        def row(t):
            # b=-1, a=2, d=1, all pair prices zero, extra singles fixed.
            v = readings(groups, width, n, -1, 1, t)
            features = [-1, 2, 1, t, 0]  # includes the paid positive part
            columns = features + v
            return [v[i] / length] + [x * y for x in columns for y in beta]

        diff = [2 * length * (n+1) * (x - 2*y + z)
                for x, y, z in zip(row(knot-half), row(knot), row(knot+half))]
        assert diff[0] == 1
        assert not any(diff[1:1 + 5 * (length+1)])
        h = diff[1 + 5 * (length+1):]
        for j in range(length):
            col = h[j * (length+1):(j+1) * (length+1)]
            assert col == [int(j == i) * length * x for x in beta]
        # The same private knot survives in the child on the invisible side.
        left, mid, right = (readings(groups, width, n, -1, 1, knot + step)
                            for step in (-half, 0, half))
        assert [2*(n+1)*(x-2*y+z) for x, y, z in zip(left, mid, right)] == [
            int(i == j) for j in range(length)]
    return length


def parity():
    # After the right limit, each left limit is either -A or +A.
    for length in range(1, 13):
        zero = any(sum(signs) == 0 for signs in product((-1, 1), repeat=length))
        assert zero == (length % 2 == 0)
    return 12


if __name__ == "__main__":
    print("abstract suffix grid", grid())
    print("normalized parent witnesses and child private kinks",
          sum(signed_rows(*case) for case in ((1, 3, 1), (3, 3, 2), (2, 4, 5))))
    print("widths checked", parity())
