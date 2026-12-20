"""Exact finite controls for the five-bit contrast and its count tilts."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def contrast(b):
    return (b[0]-b[1]) * (-1)**sum(b[2:])


def check(rho, m):
    n = 5*m
    words = list(product(range(2), repeat=n))
    weights, scores = {}, {}
    histogram, signed = Counter(), Counter()
    for x in words:
        h = [contrast(x[i:i+5]) for i in range(0, n, 5)]
        weights[x] = prod(1+rho*z for z in h)
        scores[x] = sum(h)
        histogram[sum(x)] += weights[x]
        signed[sum(x)] += weights[x]*scores[x]
    assert len(set(scores.values())) == 2*m+1
    for k in range(n+1):
        assert histogram[k] == comb(n, k)
        assert signed[k]/histogram[k] == m*rho*F(2*k*(n-k), n*(n-1))
    cells = 0
    for s in range(4):
        for I in combinations(range(n), s):
            seen = Counter()
            for x in words:
                seen[tuple(x[i] for i in I)] += weights[x]
            assert len(seen) == 2**s and set(seen.values()) == {2**(n-s)}
            cells += len(seen)
    for a in (F(1, 2), F(1, 3), F(3, 4)):
        law = {x: a**sum(x)*(1-a)**(n-sum(x))*weights[x] for x in words}
        assert sum(law.values()) == 1
        # The face x_2 = 0 has the same alternating odds at all densities.
        odds = F(1)
        for face in product(range(2), repeat=4):
            x = (face[0], 0, *face[1:]) + (0,)*(n-5)
            odds *= law[x]**((-1)**sum(face))
        assert odds == ((1-rho)/(1+rho))**4
        for k in range(1, n):
            assert comb(n, k)*F(k, n)**k*F(n-k, n)**(n-k) >= F(1, n+1)
    # Count tilt a^(centered count)^4. Compare unnormalized masses exactly.
    tilt = {k: F(1, 2)**(k-n//2)**4 for k in range(n+1)}
    assert sum(weights[x]*tilt[sum(x)] for x in words) == sum(tilt[sum(x)] for x in words)
    return cells


if __name__ == '__main__':
    cells = sum(check(rho, m) for rho in [F(1, 5), F(1, 2), F(3, 4)] for m in [1, 2])
    print(cells, 'marginal cells, 51 count bins, 18 tilted face ratios')
