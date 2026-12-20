"""Exact controls for primitive quantum instruments. Python 3.13 standard library."""
from fractions import Fraction as F
from itertools import permutations, product
from math import prod, ceil, floor

w = F(1, 200)
# (trace, first diagonal, upper real and imaginary parts)
plus = (1, F(5, 6), F(1, 3), -F(1, 6))
minus = (1, F(1, 6), -F(1, 3), F(1, 6))
stationary = (1, F(1, 2), 0, 0)


def det(A):
    n = len(A)
    return sum((-1)**sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
               * prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))


def choi(t, k):
    # In the basis of the two projectors, diagonal populations flip
    # with probability t and coherences contract by 1-t per step.
    stay = (1+(1-2*t)**k)/2
    off = (1-t)**k
    return [[stay, 0, 0, off], [0, 1-stay, 0, 0],
            [0, 0, 1-stay, 0], [off, 0, 0, stay]]


def step(x, t, b):
    # In the original complex basis.
    tr, a, u, v = x
    p = (tr+4*a+4*u-2*v)/6
    r, s = ((1-w, w) if b == 0 else (w, 1-w))
    return tuple(r*((1-t)*m+t*p*l)+s*t*(tr-p)*h
                 for m, h, l in zip(x, plus, minus))


def positive(x, margin):
    tr, a, u, v = x
    return min(a, tr-a) >= margin and (a-margin)*(tr-a-margin) >= u*u+v*v


def corners(z, M):
    axes = []
    for x in z[1:]:
        j = floor(x*M)
        f = x*M-j
        axes.append([(F(j, M), 1-f)]+([(F(j+1, M), f)] if f else []))
    return [(prod(w for a, w in p), (1,)+tuple(a for a, w in p)) for p in product(*axes)]


def test(bits):
    t = F(1, 2**bits)
    assert det(choi(t, 1)) == 0
    d = det(choi(t, 2))
    assert d == t*t*(t*t+2*(1-t)**2)*(2*t*(1-t))**2 > 0
    alpha = d/8
    beta = w*w*alpha
    M = ceil(12/beta)
    trials = 0
    sources = [stationary, plus, minus, (1, F(1), 0, 0), (1, F(1, 2), 0, F(1, 2))]
    assert tuple(a+b for a, b in zip(step(stationary, t, 0),
                                     step(stationary, t, 1))) == stationary
    for x in sources:
        assert positive(x, 0)
        total = F(0)
        for b, c in product(range(2), repeat=2):
            y = step(step(x, t, b), t, c)
            assert all(isinstance(v, F) for v in y)
            assert y[0] >= w*w
            total += y[0]
            z = tuple(v/y[0] for v in y)
            assert positive(z, beta)
            weights = corners(z, M)
            for p, v in weights:
                assert p > 0 and positive(v, beta/2)
                trials += 1
            for j in range(4):
                assert sum(y[0]*p*v[j] for p, v in weights) == y[j]
        assert total == 1
    return M.bit_length(), trials


if __name__ == "__main__":
    results = [test(i) for i in (2, 3, 8, 32, 100, 512)]
    print("block outcomes", 20*len(results))
    print("positive corners", sum(n for b, n in results))
    print("largest grid bits", max(b for b, n in results))
