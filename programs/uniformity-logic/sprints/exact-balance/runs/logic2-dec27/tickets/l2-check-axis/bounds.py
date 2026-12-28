"""Checks on synthetic rows and exact rational interpolation weights."""

from fractions import Fraction as F
from itertools import product
from math import prod


def rows():
    crossings = regular = 0
    for n in range(1, 6):
        M = 6*n+1
        for ds in product(range(1, 7), repeat=n):
            x = [0]
            for d in ds:
                x.append(x[-1]+d)
            total = x.pop()
            y = x[1:]+[0]
            loss = [a+d-b for a, b, d in zip(x, y, ds)]
            assert sum(loss) == sum(ds) == total < M
            assert loss == [0]*(n-1)+[total]
            for t in range(M):
                occupied = sum(a <= t < a+d for a, d in zip(x, ds))
                assert occupied == (t < total)
                crossings += 1
            regular += 1
    # At the mass level alone, a fractional cycle can have mass one.
    # Conditioning on an occurrence would force the phase increment to
    # persist around the cycle with mass at least M, exceeding the budget.
    n, M = 64, 512
    weights = [F(1)]*(n-1) + [F(1, M)]*M
    x = list(range(n-1))+list(range(M))
    y = list(range(1,n-1))+[0]+list(range(1,M))+[0]
    assert sum(weights) == n
    for t in range(M):
        assert sum(w for i, w in zip(x, weights) if i == t) == sum(
            w for i, w in zip(y, weights) if i == t)
    laps = [w for i, j, w in zip(x, y, weights) if i+1-j >= M]
    assert sum(laps) == F(1, M)
    assert 6*n < M
    # If strictness is dropped a genuine cycle at the threshold fits.
    wrap = [6*i for i in range(n)]
    assert all((u+6) % (6*n) == v for u, v in zip(wrap, wrap[1:]+[0]))
    print("rows", regular, "threshold crossings", crossings, "fractional lap", sum(laps))


def polynomial():
    systems = coeffs = steps = 0
    for D in (1, 2, 3, 5, 8, 13):
        for delta in (F(1,8), F(1,16), F(1,79), F(1,256)):
            xs = [1-2*delta+i*delta/D for i in range(D)]
            b = prod(xs)
            weights = [b*(1-x*x)/x*prod((1-x*y)/(y-x) for y in xs if y != x)
                       for x in xs]
            assert all(abs(w) <= 2*b*(D/delta)**(D-1) for w in weights)
            a = [F(1)]+[F(0)]*31
            for x in xs:
                z = left = right = F(0)
                out = []
                for val in a:
                    out.append(x*val-(1-x*x)*z)
                    z = val+x*z
                    left += val**2
                    right += out[-1]**2
                    assert right+(1-x*x)*z**2 == left <= 1
                    steps += 1
                a = out
            for t, value in enumerate(a):
                assert abs(value) <= 1
                estimate = sum(w*x**t for x, w in zip(xs, weights))
                assert b*value + estimate == int(t == 0)
                coeffs += 1
            systems += 1
    print("node systems", systems, "coefficient identities", coeffs, "energy steps", steps)


if __name__ == '__main__':
    rows()
    polynomial()
