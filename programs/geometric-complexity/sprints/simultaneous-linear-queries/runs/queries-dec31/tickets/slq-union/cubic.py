"""A cubic correction outside the linear span, and an exact block comparison."""
from itertools import product
from math import prod


def test_cubic():
    signs = list(product((-1, 1), repeat=2))
    # Rotate the gradient of x^3 y, expanding the quartic in powers.
    # Weight for (x+t y)^3 (t,-1), after clearing the denominator 12.
    directions = {1: 8, -1: -8, 2: -1, -2: 1}
    assert sum(len({a+t*b for a, b in signs}) for t in directions) == 14
    for t in directions:
        assert t*1+(-1)*t == 0  # trace of the linear part
    for i, j, k, f in product(range(2), repeat=4):
        coefficient = sum(w*prod((1, t)[r] for r in (i, j, k))*(t, -1)[f]
                          for t, w in directions.items())
        assert coefficient == 12*((i+j+k == 0 and f == 0)-(i+j+k == 1 and f == 1))
    # W arbitrary 2x2, split it into a traceless part and diag(1,-3).
    # Solve the three independent moment constraints on the linear weights.
    for i, j in product(range(2), repeat=2):
        a, b, c, d = (int((r, f) == (i, j)) for r, f in product(range(2), repeat=2))
        z = -(a+d)  # twice the coefficient of diag(1,-3)
        A, B, C = 2*a-z, 2*b, 2*c
        assert -A == 2*d+3*z
        # Match sum(t u_t)=A, sum(u_t)=-B, sum(t^2 u_t)=C. Scale by six.
        u2 = 2*(C+B)
        w = {1: (-6*B+6*A-3*u2)//2, -1: (-6*B-6*A+u2)//2, 2: u2, -2: 0}
        assert sum(w.values()) == -6*B
        assert sum(t*w[t] for t in w) == 6*A
        assert sum(t*t*w[t] for t in w) == 6*C
        for x, y in signs:
            picked = {t: x+t*y for t in w}
            for f in range(2):
                got = sum((2*w[t]*h+z*directions[t]*h**3)*(t, -1)[f]
                          for t, h in picked.items())
                assert got == 24*(x, y)[i]*(f == j)
    print("four cubic slots, 14 labels, all four signs and every data unit")


def test_blocks():
    # Blocks H_i H_j^T, with H_0=I and H_1 a quarter turn.
    H = (((1, 0), (0, 1)), ((0, -1), (1, 0)))

    def block(i, j):
        return tuple(tuple(sum(a*b for a, b in zip(x, y)) for y in H[j]) for x in H[i])

    for i, j in product(range(2), repeat=2):
        M = block(i, j)
        assert abs(M[0][0]*M[1][1]-M[0][1]*M[1][0]) == 1
        for a, b in product(range(2), repeat=2):
            assert M[a][b]+block(j, i)[a][b] == 2*(i == j and a == b)
    print("quarter-turn blocks have full image in both off-diagonal positions")


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    test_cubic()
    test_blocks()
