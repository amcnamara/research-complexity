"""Exact Laurent and convexity tests for the finite header lemma."""
from fractions import Fraction as F
from itertools import product
from math import prod


def residual_poly(word, residuals):
    poly = {0: 1}
    for x, d in zip(word, residuals, strict=True):
        out = {}
        for k, v in poly.items():
            out[k] = out.get(k, 0) + (1-d)*v
            j = k+1-2*x
            out[j] = out.get(j, 0) + d*v
        poly = out
    assert sum(poly.values()) == 1
    assert sum(2**abs(k)*abs(v) for k, v in poly.items()) <= prod(
        1+3*abs(d) for d in residuals)
    assert sum(v*v for v in poly.values()) <= 4
    poly[0] -= 1
    return {k+sum(word): v for k, v in poly.items()}


def norm(poly):
    return sum(map(abs, poly.values()))


def check_rounding():
    # n=4, R=2, D=1. Probabilities are dyadic on the proxy grid.
    s = F(1, 2**20)
    grid = [F(i, 64) for i in range(1, 5)]
    frac = [F(i, 8) for i in range(1, 5)]
    target = [a+s*b for a, b in zip(grid, frac)]
    slope = [1/(1+2*u) for u in target]
    assert prod(slope) >= F(1, 2)
    words = list(product(range(2), repeat=4))
    weights = [F(i, 136) for i in range(1, 17)]
    header = []
    for bits in words:
        mass = prod(t if b else 1-t for t, b in zip(frac, bits))
        u = [a+s*b for a, b in zip(grid, bits)]
        residuals = [d*(a-b) for d, a, b in zip(slope, target, u)]
        assert prod(1+2*q for q in u) <= 64
        assert abs(sum(residuals)) <= F(1, 8)
        assert sum(map(abs, residuals)) <= 32
        for x, y in ((F(3, 5), F(4, 5)), (F(-1), F(0))):
            for d in residuals:
                assert (1+d*(x-1))**2+(d*y)**2 == 1+2*(1-x)*(d*d-d)
        errors = [residual_poly(w, residuals) for w in words]
        blended = {j: sum(a*e.get(j, 0) for a, e in zip(weights, errors))
                   for j in range(5)}
        assert norm(blended) <= sum(a*norm(e) for a, e in zip(weights, errors))
        header.append((mass, errors))
    assert sum(p for p, _ in header) == 1
    for i in range(len(words)):
        assert sum(p*norm(errors[i]) for p, errors in header) <= F(1, 128)
        for j in range(5):
            assert sum(p*errors[i].get(j, 0) for p, errors in header) == 0
    return len(header) * len(words)


def check_long():
    # Opposite residuals, aligned directions, and nonempty high-degree tail.
    s = F(1, 2**20)
    n = 324
    residuals = [s, -s]*(n//2)
    for word in ([0]*n, [0, 1]*(n//2), [1, 0]*(n//2)):
        error = residual_poly(word, residuals)
        assert 0 < sum(abs(v) for k, v in error.items() if abs(k-sum(word)) > 160) < 1


if __name__ == "__main__":
    print("word and rounding pairs", check_rounding())
    check_long()
    print("nonempty tails", 3)
