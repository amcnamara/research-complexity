"""Exact endpoints of the two-coordinate aggregate, including at ties."""
from fractions import Fraction as F
from itertools import product
from mirrors import plus, delta
from replay import dot

N = 4
B = 1
EPS = F(1, 2**B)
D = B + (N-1).bit_length()
GRID = 2**D
BUDGET = D+1


def endpoint(s, t, direction, reverse):
    """Compute a point of each wire face, summing each physical maximum once."""
    value = (0, 0)
    zero = ((0, 0), (0, 0))
    a, b = ((1, 0), (0, 0)), ((0, 1), (0, 0))
    if reverse:
        a, b = b, a

    def pair_sum(x, y):
        return plus(x[0], y[0]), plus(x[1], y[1])

    def mx(x, y):
        nonlocal value
        l, r = plus(x[0], y[1]), plus(y[0], x[1])
        u, v = delta(l, r)
        test = (s*t.denominator*u + t.numerator*v, direction*v)
        out = l if test >= (0, 0) else r
        value = plus(value, out)
        return out, plus(x[1], y[1])

    def fold(x):
        return mx(x, x[::-1])

    a, b = fold(a), fold(b)
    for _ in range(BUDGET+1):
        powers = [b]
        for _ in range(1, BUDGET):
            powers.append(pair_sum(powers[-1], powers[-1]))
        for z in reversed(powers):
            a = fold(pair_sum(a, z[::-1]))
        c = mx(a[::-1], pair_sum(a, b[::-1]))[::-1]
        mx(c, zero)
        a, b = b, c
    return value


def chord(s, t, branch, sign, reverse):
    base = endpoint(s, t, branch, reverse)
    # Strict next grid line, even if t is itself on the grid.
    next_t = F(sign*((sign*t*GRID)//1+1), GRID)
    assert 0 < sign*(next_t-t) <= F(1, GRID)
    other = endpoint(s, next_t, sign, reverse)
    diff = delta(other, base)
    h = sign*diff[1]
    assert h >= 1
    assert dot(diff, (s, t)) <= 0 <= dot(diff, (s, next_t))
    chord_r = F(diff[0], h)
    loss = -(s*chord_r + t*sign)
    assert 0 <= loss <= F(1, GRID)
    assert chord_r == -s*(t*sign+loss)
    return chord_r


def main():
    values = sorted({F(i, n) for n in (3, 7, GRID) for i in range(-n, n+1)})
    signs = (-1, 1)
    moves = {data: chord(*data) for data in product(signs, values, signs, signs, (False, True))}
    print("oriented pair chords, including grid ties and both pivot orders:", len(moves))
    count = 0
    for s, sector in product(signs, product((F(-1), F(-2, 3), F(0), F(3, 8), F(1)), repeat=N-1)):
        price = (s,)+sector
        for u in product((-1, 0, 1), repeat=N):
            if dot(u, price) > 0:
                continue
            shift = sum(moves[s, t, 1 if j % 2 else -1, u[j], j == 1]
                        for j, t in enumerate(sector, 1) if u[j])
            # Feasible along the single-coordinate segment from either high or low side.
            tilt = s*(u[0]-shift)
            assert -2*N <= tilt-EPS <= 0
            if dot(u, price) <= -EPS:
                assert -2*N <= tilt <= 0
            count += 1
    print("common-shift displacement checks:", count)


if __name__ == "__main__":
    main()
