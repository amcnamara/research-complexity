"""Exact controls for the permutation and centering steps in dilution.md."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb
from collections import defaultdict


def multiply(a, b):
    c = defaultdict(F)
    for i, x in a.items():
        for j, y in b.items():
            c[i+j] += x*y
    return dict(c)


def law(k, shifted):
    """Base Bernoulli(1/3). Ratios use both two-site and higher interactions."""
    probs = defaultdict(F)
    for x in product([0, 1], repeat=k):
        count = sum(x)
        z = tuple(F(3*i-1, 2) for i in x)
        gain = (sum(a*b for a, b in combinations(z, 2)) / comb(k, 2))
        if k >= 3:
            gain = (gain+z[0]*z[1]*z[2])/2
        if shifted:
            gain = sum(z)/k
        assert -1 <= gain <= 1
        probs[count] += (1+F(1, 200)*gain) * F(2**(k-count), 3**k)
    assert sum(probs.values()) == 1
    assert (sum(i*t for i, t in probs.items()) == F(k, 3)) == (not shifted)
    return probs


def compare(k, shifted):
    tile = law(k, shifted)
    hist = {0: F(1)}
    u = F(9*k, 200)
    upper = (u/(1-u))**2
    violated = False
    for m in range(1, 81):
        hist = multiply(hist, tile)
        n = m*k
        # Both symmetrized laws are uniform at each count.
        chi = sum(x*x/F(comb(n, i)*2**(n-i), 3**n) for i, x in hist.items()) - 1
        violated |= chi > upper
        if not shifted:
            assert 0 <= chi <= upper
    return violated, chi


if __name__ == "__main__":
    for k in (2, 3, 4):
        _, chi = compare(k, False)
        print(k, "sites, centered densities, second moment minus one at 80 tiles:", float(chi))
    # With shifted means the count separates for a sufficiently long word.
    # The elementary chi-square lower bound uses the count variance under the base.
    k = 3
    delta = sum(i*t for i, t in law(k, True).items()) - F(k, 3)
    u = F(9*k, 200)
    assert 100000*delta**2 / (k*F(2, 9)) > (u/(1-u))**2
    print("Failure without centering certified by the count at 100000 tiles.")
