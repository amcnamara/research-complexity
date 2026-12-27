"""Exact checks for the union estimate and the interpolation obstruction."""

from fractions import Fraction as F
from math import comb, prod


def check(n):
    nodes = [0, 1] + [16 * i * i for i in range(1, n + 1)]
    size = n**3
    assert nodes[-1] <= size
    scale = prod(-x for x in nodes[1:])
    weights = [F(scale, prod(x-y for y in nodes if y != x)) for x in nodes]
    mass = sum(w for w in weights if w > 0)
    assert 1 <= mass <= F(19, 15)
    for i, x in enumerate(nodes[2:], 1):
        assert abs(weights[i+1]) == F(2*comb(2*n, n+i), (x-1)*comb(2*n, n))
    hits = []
    for j in range(n+1):
        terms = [w*comb(x, j) for w, x in zip(weights, nodes)]
        assert sum(terms) == 0
        hits.append(sum(t for t in terms if t > 0) / mass / comb(size, j))
    coefficients = [8*n, 192*n*n-80*n, 7680*n**3-8640*n*n+2416*n]
    for j, b in enumerate(coefficients, 2):
        falling = prod(range(size-j+1, size+1))
        assert hits[j] == F(2**(2*n)*b, 2*comb(2*n, n)*falling) / mass
    ratio = hits[2]*hits[4]/hits[3]**2
    assert 1 < ratio < 2
    assert 2*F(18,n)**(n+1) < F(1,2**n)
    for divisor in ([8,4] if n >= 256 else [8]):
        p = n.bit_length()-1
        loss = F(2**17*n*n*(p+15)*9**(n//divisor), 2**n)
        assert loss < F(1,4)
    print(n, float(1-1/mass), float(ratio))


if __name__ == "__main__":
    for length in (64, 128, 256):
        check(length)
