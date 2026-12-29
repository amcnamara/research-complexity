"""Finite checks of the interpolation, mask recovery and price grid constants."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil


def bounds(g, k, H):
    u = g * k
    n = u - g
    tau = Q(1, 512*g*g)
    delta = tau / (64*g*g*u)
    R = 1024*H*g
    B = 4*R*g
    N = ceil(16*H*n / delta)
    A = ceil(32*n*g*H*(B+1) / delta)
    D = 4*(n+1)*(N+1)*A
    assert n*(N+1)*A+B+1 < D
    assert Q(4*H*A*n, N) + n*(8*g*H*(B+1)+Q(1, 4)) <= delta*A
    assert 8*g*g*tau + Q(8*H*g, R) < Q(1, 12)
    assert 2*g*g*delta/tau <= Q(1, 32*u)
    return tau, delta


def det(b):
    if not b:
        return 1
    return sum((-1)**i * v * det([r[:i]+r[i+1:] for r in b[1:]])
               for i, v in enumerate(b[0]))


def minor(a, rows, cols):
    return [[a[i][j] for j in cols] for i in rows]


def inverse(b):
    d = len(b)
    return [[Q((-1)**(i+j) * det([r[:i]+r[i+1:] for r in b[:j]+b[j+1:]]), det(b))
             for j in range(d)] for i in range(d)]


def combine(weights, rows, n):
    return [sum(t*r[j] for t, r in zip(weights, rows, strict=True))
            for j in range(n)]


def check(a, tau, delta, masks):
    g, k = len(masks), len(masks[0])
    _, rows, cols = max(
        (abs(det(minor(a, I, J))) / tau**d, I, J)
        for d in range(g+1)
        for I in combinations(range(len(a)), d)
        for J in combinations(range(g), d))
    inv = inverse(minor(a, rows, cols))
    assert all(abs(c)*tau <= 1 for r in inv for c in r)
    for r in a:
        weights = combine([r[j] for j in cols], inv, len(rows))
        est = combine(weights, [a[i] for i in rows], g)
        assert all(abs(x-y) <= tau for x, y in zip(r, est, strict=True))

    # Continue the selected rows with signed perturbations at nonpivot entries.
    full = [[a[i][j]*m + (0 if l == masks[j].index(1) else (-1)**(i+l)*2*delta)
             for j in cols for l, m in enumerate(masks[j])] for i in rows]
    recovered = combine(combine([1]*len(rows), inv, len(rows)), full, k*len(cols))
    for ell, expected in enumerate(m for j in cols for m in masks[j]):
        assert abs(recovered[ell] - expected) <= Q(1, 32*g*k)
    return len(rows)


def test_scales():
    cases = list(product((1, 2, 17, 2**14), (3, 9, 101), (1, 29, 2**180)))
    for params in cases:
        bounds(*params)
    print("grid and error checks", len(cases))


def test_interpolation():
    tau, delta = bounds(3, 3, 1)
    masks = [(1, 0, 0), (0, 0, 1), (1, 1, 1)]
    ranks = set()
    huge = 10**20
    matrices = [
        [[1, -huge, 2], [-1, huge, -2], [0, 1, 1], [1, -huge, 2+tau]],
        [[1, 1, 0], [1, 1+tau/2, 0], [1, 1, 1]],
        [[0, 0, 0]]*4,
        [[huge, huge-1, 1], [huge+1, huge, 1], [0, 0, tau/2]],
    ]
    for a in matrices:
        ranks.add(check(a, tau, delta, masks))
    grid = (0, tau/2, tau, 2*tau, 1, huge)
    for x, y, z in product(grid, repeat=3):
        a = [[x, y, z], [x, -y, z], [x, y, -z]]
        ranks.add(check(a, tau, delta, masks))
    assert ranks == set(range(4))
    print("border, cofactor and mask checks", len(matrices)+len(grid)**3)


def test_hinges():
    # Direct maxima on small blocks, including all pins and interior ties.
    cases = 0
    for k in (3, 5):
        for mask in product((0, 1), repeat=k):
            if sum(mask) % 2 == 0:
                continue
            signs = iter([6, -6] * k)
            pins = tuple(0 if x else next(signs) for x in mask)
            for v in product((-2, 0, 2), repeat=k):
                p = tuple(x+y for x, y in zip(pins, v, strict=True))
                direct = max(sum(max(-3*b, w-3*(1-b)) for w in p) for b in (0, 1))
                formula = (sum(x+y-3 for x, y in zip(pins, v, strict=True) if x > 0)
                           + max(0, sum(x*y for x, y in zip(mask, v, strict=True))))
                assert direct == formula
                cases += 1
    print("pinned hinge checks", cases)


if __name__ == "__main__":
    test_scales()
    test_interpolation()
    test_hinges()
