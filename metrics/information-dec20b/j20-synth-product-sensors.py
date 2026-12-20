"""Exact finite randomized-response controls, Python 3.13 standard library."""

from fractions import Fraction as F
from itertools import product
from math import comb


def posteriors(k, root_m):
    # Randomized response W = I/2 + J/8. Group the two neutral outputs.
    m, delta = root_m**2, F(1, 8 * root_m)
    weights = (k**4, k, 1)
    rows = []
    for u in range(m + 1):
        for v in range(m + 1 - u):
            freq = comb(m, u) * comb(m - u, v)
            laws = [freq * (F(5, 8) - j * delta / 2)**u
                    * (F(1, 8) + j * delta / 2)**v
                    * F(1, 4)**(m - u - v) for j in range(3)]
            a, b, c = laws
            assert 4 * a * c >= 3 * b**2
            total = sum(w * z for w, z in zip(weights, laws))
            posterior = k * b / total
            assert (1 + k) * posterior <= 1
            rows.append((total / sum(weights), posterior))
    assert sum(r for r, _ in rows) == 1
    assert sum(r * z for r, z in rows) == F(k, sum(weights))
    return rows


def check_selection(k, n):
    rows = posteriors(k, 2)
    # Select the site giving the largest posterior using the entire record.
    score = sum(a * b * c * (max(x, y, z) - F(1, 1 + k))
                for (a, x), (b, y), (c, z) in product(rows, repeat=3))
    assert n == 3 and score <= 0
    ideal = F(0)
    for theta in product(range(3), repeat=n):
        prior, no_b = F(1), F(1)
        for t in theta:
            prior *= F((k**4, k, 1)[t], k**4 + k + 1)
        for t in theta:
            ideal += prior * no_b * F(t, 16) * ((t == 1) - F(1, k + 1))
            no_b *= 1 - F(t, 16)
    hit = 1 - (1 - F(k + 2, 16 * (k**4 + k + 1)))**n
    assert ideal == hit * (F(k, k + 2) - F(1, k + 1)) > 0
    return len(rows)**n


if __name__ == "__main__":
    ks = (3, 4, 8)
    for i, j in product(range(4), repeat=2):
        assert sum((2 * (i == s) - F(1, 4)) * (F(s == j, 2) + F(1, 8))
                   for s in range(4)) == (i == j)
    print("inverse entries", 16)
    print("likelihood triples", sum(len(posteriors(k, r))
                                    for k in ks for r in (1, 2, 3, 4, 8)))
    print("selected-site tables", sum(check_selection(k, 3) for k in ks))
