"""Exact witnesses for the cut calculations in cuts.md. No numerical optimizer."""

from fractions import Fraction as F
from itertools import product


def diagonal(root):
    """Match the identity test to a product majorant on the unnormalized table."""
    diag = [row[i] for i, row in enumerate(root)]
    assert all(v >= 0 and v**2 <= diag[i]*diag[j]
               for i, row in enumerate(root) for j, v in enumerate(row))
    mass = sum(v**2 for row in root for v in row)
    return F(sum(diag)**2, mass)


def b4_and_witness(table):
    """Construct the maximizing column probabilities and squared test entries."""
    sums = [sum(col) for col in zip(*table)]
    cols = [j for j, val in enumerate(sums) if val]
    channel = [[F(row[j], sums[j]) for j in cols] for row in table]
    maxima = list(map(max, channel))
    best = [row.index(m) for row, m in zip(channel, maxima)]
    B = sum(maxima)
    weights = [sum((m for m, j in zip(maxima, best) if j == k), F(0))
               for k in range(len(cols))]
    prob = [w / B for w in weights]
    assert sum(prob) == 1
    sqtest = [[m / w if j == k and w else F(0) for k, w in enumerate(weights)]
              for j, m in zip(best, maxima)]
    # Disjoint column supports and squared column norms in {0,1}.
    assert all(sum(v > 0 for v in row) <= 1 for row in sqtest)
    assert [sum(col) for col in zip(*sqtest)] == [int(w > 0) for w in weights]
    # Every nonnegative score contribution equals m_i / sqrt(B). Verify
    # squared terms and sum the numerators only, so no rounding is involved.
    for row, test, i, m in zip(channel, sqtest, best, maxima):
        assert all(w * q * entry * B == (m**2 if k == i else 0)
                   for k, (w, q, entry) in enumerate(zip(test, prob, row)))
    return B


def main():
    assert diagonal([[3, 0], [0, 4]]) == F(49, 25)
    assert b4_and_witness([[9, 0], [0, 16]]) == 2
    table = [[9, 1], [4, 4]]
    assert diagonal([[3, 1], [2, 2]]) == F(25, 18)
    assert b4_and_witness(table) == F(97, 65)
    assert b4_and_witness([[36, 4], [12, 12]]) == F(3, 2)
    for t in map(F, range(25)):
        # t = 4 times the ratio of the second to the first row scale.
        assert F(3, 2) - (9/(9+t) + t/(1+t)) == (t-3)**2/(2*(9+t)*(1+t))
        # Triangular example with row scales (1, t).
        assert b4_and_witness([[1, 1], [0, t]]) == 2 - 1/(1+t)
    print("Diagonal, fixed and column-optimized:", F(49, 25), 2)
    print("Positive example, fixed, columns and both:", F(25, 18), F(97, 65), F(3, 2))

    for entries in product(range(2), repeat=9):
        if any(entries):
            table = [entries[i:i+3] for i in range(0, 9, 3)]
            assert 1 <= b4_and_witness(table) <= 3
    print("Column witnesses on all 511 nonzero binary 3 by 3 tables passed.")


if __name__ == "__main__":
    main()
