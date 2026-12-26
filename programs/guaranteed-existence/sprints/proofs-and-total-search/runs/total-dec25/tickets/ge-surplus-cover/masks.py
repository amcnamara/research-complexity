"""Exact finite differences and conditional masking. Python standard library."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, perm, prod


def derivative(h, i, length):
    """Coefficients and points of the one-sided derivative at i/h."""
    direction = 1 if 2*i <= h else -1
    nodes = [F(i, h) + direction*length*F(j, h) for j in range(h+1)]
    assert min(nodes) >= 0 and max(nodes) <= 1
    out = {}
    for j in range(h+1):
        others = [k for k in range(h+1) if k != j]
        den = prod(nodes[j]-nodes[k] for k in others)
        out[nodes[j]] = sum(prod(nodes[0]-nodes[k] for k in others if k != skip)
                            for skip in others)/den
    return out


def moment(rho, r):
    return sum(weight*t**r for t, weight in rho.items())


def extrapolate(m, h):
    scales = [F(1, 2**j) for j in range(1, m+1)]
    w = [prod(t/(t-s) for t in scales if t != s) for s in scales]
    assert sum(w) == 1 and sum(map(abs, w)) < 110
    for i in range(h+1):
        derivatives = [derivative(h, i, s) for s in scales]
        for r in range(m+1):
            exact = r*F(i, h)**(r-1) if r else 0
            values = [moment(rho, r) for rho in derivatives]
            if r <= h:
                assert all(x == exact for x in values)
            assert sum(a*x for a, x in zip(w, values)) == exact
    return (m+1)*(h+1)


def conditional(h):
    """Enumerate row assignments, with the last label always forbidden.
    Only the r active rows influence the no-hit test.
    """
    a, s = F(1, 4), F(1, 2)
    nodes = [a+s*F(z, 2*h) for z in range(2*h+1)]
    # An order h+1 forward difference, padded by zeros.
    rho = {t: F((-1)**z*comb(h+1, z)) for z, t in enumerate(nodes)}
    probs = [a]+[s/(2*h)]*(2*h)+[1-a-s]
    conditional_sum = {}
    for j in range(2*h+1):
        # Use representative j active bins since chosen bin sets are uniform.
        c = 0
        for z, v in enumerate(rho.values()):
            good = sum(set(range(j)).issubset(S)
                       for S in combinations(range(2*h), z))
            pass_fraction = F(good, comb(2*h, z))
            assert pass_fraction == F(perm(z, j), perm(2*h, j))
            c += v*pass_fraction
        conditional_sum[j] = c
        if j <= h:
            assert c == 0
    checked = 0
    for r in range(h+3):
        result = 0
        for assignments in product(range(2*h+2), repeat=r):
            checked += 1
            if 2*h+1 in assignments:
                continue
            j = len(set(assignments)-{0})
            if j >= h+1:
                result += prod(probs[x] for x in assignments)*conditional_sum[j]
        assert result == moment(rho, r)
    return checked


if __name__ == "__main__":
    print("Derivative monomials", sum(extrapolate(m, h) for m in (4, 7, 10)
                                        for h in range(1, min(m, 5)+1)))
    for h in range(1, 4):
        print(f"h={h} conditional bin assignments={conditional(h)}")
