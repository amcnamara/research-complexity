"""Exact finite checks of the one-block comparison and its degree cutoff."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def count_law(m, r, j):
    # Expand the powers of z-1 directly.
    coeff = [Q(0)] * (r + 1)
    for i in range(j):
        for t in range(i + 1):
            coeff[t] += Q(comb(r, i)*comb(i, t)*(-1)**(i-t), m**i)
    assert sum(coeff) == 1 and all((w > 0 if t < j else w == 0)
                                   for t, w in enumerate(coeff))
    iid = [Q(comb(r, t)*(m-1)**(r-t), m**r) for t in range(r + 1)]
    g = [w / v for w, v in zip(coeff, iid)]
    for i in range(j):
        assert sum(w*comb(t, i) for t, w in enumerate(coeff)) == Q(comb(r, i), m**i)
    assert m >= 2*r
    for t in range(j):
        assert abs(g[t]-1) <= Q(2*comb(r-t, j-t), m**(j-t))
    variance = sum(v*(x-1)**2 for v, x in zip(iid, g))
    assert variance <= Q(comb(r, j), m**j) + sum(
        Q(4*comb(r, t)*comb(r-t, j-t)**2, m**(2*j-t)) for t in range(j))
    return g, variance


def named_patterns(m, r, j):
    """Count the actual words, including distinct nonzero symbol patterns."""
    g, _ = count_law(m, r, j)
    tested = 0
    words = {w: g[w.count(0)]/m**r for w in product(range(m), repeat=r)}
    for i in range(j+1):
        for positions in combinations(range(r), i):
            probs = dict.fromkeys(product(range(m), repeat=i), Q(0))
            for w, mass in words.items():
                probs[tuple(w[u] for u in positions)] += mass
            if i < j:
                assert set(probs.values()) == {Q(1, m**i)}
            else:
                assert probs[(0,)*i] == 0
            tested += len(probs)
    return tested


def cutoff(m, r, j, blocks):
    """Project by the complete zero/nonzero contrast basis on the prefix."""
    g, variance = count_law(m, r, j)
    n = r * blocks
    degree = [Q(0)] * (n+1)
    # Nonzero symbols have identical weights. Their other contrasts vanish.
    vals = []
    for bits in product((0, 1), repeat=n):
        density = prod(g[sum(bits[a:a+r])] for a in range(0, n, r))
        weight = density * Q((m-1)**(n-sum(bits)), m**n)
        if weight:
            vals.append((tuple(m*x-1 for x in bits), weight))
    for k in range(n+1):
        for indices in combinations(range(n), k):
            moment = sum(w*prod(x[i] for i in indices) for x, w in vals)
            degree[k] += moment**2 / (m-1)**k
        bound = sum(comb(blocks, b)*variance**b
                    for b in range(min(blocks, k//j)+1))
        assert sum(degree[:k+1]) <= bound
    assert sum(degree) == (1+variance)**blocks
    return 2**n


if __name__ == "__main__":
    grid = [(m, r, j) for r in range(2, 17) for j in range(1, r+1)
            for m in (2*r, 2*r+1, 100)]
    for args in grid:
        count_law(*args)
    print("binomial comparisons", len(grid))
    print("named patterns", sum(named_patterns(*args) for args in
                                [(6, 3, 2), (8, 4, 2), (9, 4, 3)]))
    print("mixed contrasts", sum(cutoff(*args) for args in
                                 [(6, 3, 2, 3), (8, 4, 2, 2), (11, 4, 3, 2)]))
