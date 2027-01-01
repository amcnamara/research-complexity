"""Exact checks of fixed section samples. No chart sequence is generated."""

from itertools import product

from sympy import Matrix

M = 1024  # The fixed interior inputs below are in units of 1/M.


def check(p, X, j, *, determinant=False, clipped=False):
    """j is a supplied first-entry face, tested against all other faces."""
    d = len(p)
    K = max(map(abs, p))
    assert len(X) == d and all(abs(x) < M for x in X)
    assert 4 <= K and K * K <= d and abs(p[j]) > 1
    sign = 1 if p[j] > 0 else -1
    # r = A/Q, b = B/C and y = Y/(M*A)
    A = M * abs(p[j]) - sign * X[j]
    Q = M * (abs(p[j]) - 1)
    assert A > Q > 0 and A * (K - 1) <= Q * (K + 1)
    Y = [M * a * A + Q * (x - M * a) for a, x in zip(p, X)]
    assert max(map(abs, Y)) == sign * Y[j] == M * A
    ties = sum(abs(y) == M * A for y in Y) > 1
    B, C = (2 * d + 1) * Q - A, 2 * d * A
    assert 0 < B < C and B * d * (K + 1) >= C * (d * (K - 1) - 1)
    # w = W/F in the original affine section.
    F = M * C
    W = [F * a + B * (x - M * a) for a, x in zip(p, X)]
    R = max(map(abs, W))
    assert F < sign * W[j] <= R and d * R <= (d + 1) * F
    assert all((2 * d + 1) * y == w + A * x for y, w, x in zip(Y, W, X))
    if clipped:
        # Both points lie inside S and w hits the previous transverse strip.
        assert min(X) > M // 2 and min(W) * 2 > F
        assert sum(X) < 2 * d * M and sum(W) < 2 * d * F
        assert all(8 * d * w > sum(W) for w in W)
        assert 0 < F < R  # transverse chart has t=F/sum(W) < max(z)
    if determinant:
        assert not ties and sum(abs(w) == R for w in W) == 1
        # Differentiate w = p + b(x-p) directly. J is scaled by C*A.
        J = Matrix(d, d, lambda i, k: B * A * int(i == k) +
                   (X[i] - M * p[i]) * (2 * d + 1) * sign * Q * int(k == j))
        assert J.det() == -A**2 * (B * A)**(d - 1)
        # Independently differentiate (1,w)/max|w|, deleting its fixed
        # coordinate. Multiply by J and clear the factor 1/R^2.
        k = next(i for i, w in enumerate(W) if abs(w) == R)
        t = 1 if W[k] > 0 else -1
        rows = [-t * F**2 * J.row(k)]
        rows.extend(F * (R * J.row(i) - t * W[i] * J.row(k))
                    for i in range(d) if i != k)
        assert abs(Matrix.vstack(*rows).det()) == (
            F**(d + 1) * R**(d - 1) * A**2 * (B * A)**(d - 1))
    return ties, abs(W[j]) < R


def main():
    # A fixed choice of the largest coordinate of p fails. At t = 7/19
    # the second coordinate hits 1 but the first has already reached 49/38.
    assert (7 * 19 + 9 * 7) * 38 == 49 * 8 * 19 and 49 * 16 > 38 * 17
    check([2, 4] + [0] * 14, [896, -768] + [0] * 14, 0, determinant=True)
    # Competing faces, including exact ties and a change of normalization pivot.
    tied = switched = cases = 0
    for u, v, delta in product((-1, 1), (-1, 1), (-1, 0, 1)):
        p = [2 * u, 4 * v] + [0] * 14
        X = [u * 512, v * (-512 + delta)] + [768, -768] * 7
        tie, switch = check(p, X, int(delta > 0), determinant=delta != 0)
        assert tie == (delta == 0)
        tied += tie
        switched += switch
        cases += 1
    assert tied == 4 and switched == 8
    print("competing faces", cases, "ties", tied, "changed pivot", switched)
    # Positive orthant section of an unbounded slice, then the published S.
    check([4] + [0] * 15, [512] * 16, 0, determinant=True)
    boxes = 0
    for d, K in ((16, 4), (25, 4), (25, 5), (64, 8)):
        for i in range(d):
            p = [1] * d
            p[i] = K
            X = [640 if (i + j) % 3 else 896 for j in range(d)]
            check(p, X, i, clipped=True, determinant=(i == 0 and d == 16))
            boxes += 1
    print("clipped section", boxes, "unbounded section", 1, "determinant pairs", 11)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run these checks.")
    main()
