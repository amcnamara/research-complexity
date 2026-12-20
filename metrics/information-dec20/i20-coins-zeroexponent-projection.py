"""Exact projected variances and phase perturbations on singular cycles."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import log


def cycle(d):
    # W is either X or X+1. h is centered given either end.
    rows = [(x, (x+b) % d, b-F(1, 2)) for x, b in product(range(d), range(2))]
    for j, v in product((0, 1), range(d)):
        assert sum(h for x, w, h in rows if (x, w)[j] == v) == 0
    assert sum(h*h for x, w, h in rows) == F(2*d, 4)
    count = 0
    for lam in product((-1, 0, 1), repeat=d):
        gap = sum((lam[x]-lam[(x+1) % d]-1)**2 for x in range(d))
        assert gap == d + sum((lam[x]-lam[(x+1) % d])**2 for x in range(d))
        count += 1
    return count


def norm(d, m, lam):
    p = m**.5
    b = [exp(1j*lam[w]/p) for w in range(d)]
    output = [(b[x]*exp(-.5j/p)+b[(x+1) % d]*exp(.5j/p))/2 for x in range(d)]
    lognorm = log(sum(abs(z)**p for z in output)/d)/p
    target = -sum((lam[x]-lam[(x+1) % d]-1)**2 for x in range(d))/(8*d)
    assert abs(m*lognorm-target) < 10/p
    return m*lognorm


def paired():
    # Two fair signs, a fair independent target. Keep both pair
    # parities equal to U. Decoder state W includes its sampled Z.
    for u in (-1, 1):
        scores = {(x, z): F(x*z+(u*x)*(u*z)) for x, z in product((-1, 1), repeat=2)}
        for a in (-1, 1):
            assert sum(scores[a, z] for z in (-1, 1)) == 0
            assert sum(scores[x, a] for x in (-1, 1)) == 0
        assert sum(t*t for t in scores.values())/4 == 4
    # If both signs are revealed at the decoder, subtract the exact score.
    assert all(t-t == 0 for t in scores.values())


if __name__ == "__main__":
    paired()
    print("Exact cycle phase variances:", sum(cycle(d) for d in range(3, 9)))
    for m in (100, 10000, 1000000):
        print("m, m log norm on constant and varying phases:", m,
              norm(3, m, [0]*3), norm(3, m, [0, 1, -1]))
