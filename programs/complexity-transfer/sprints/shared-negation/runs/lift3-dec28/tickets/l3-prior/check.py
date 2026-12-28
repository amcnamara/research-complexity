"""Finite checks of gap.md. Uses no graph construction or lifting premise."""

from itertools import combinations, product
from math import comb


def gap():
    # At the exceptional vertex the nonzero two-bit patterns are present.
    # Any local affine parity requirement holding there also holds at zero.
    for high, x, y, c in product(range(2), repeat=4):
        values = [high ^ (x & i) ^ (y & j) for i, j in ((1, 0), (0, 1), (1, 1))]
        if values == [c] * 3:
            assert high == c
    for i, j in ((1, 0), (0, 1), (1, 1)):
        assert (i, j) != (0, 0)
    # A simple graph with two distinct forced neighbors. Check free coordinates.
    for v in range(5, 80):
        lower = [0b1110] + [1] * (v - 1)
        upper = lower[:3] + [65535] * (v - 3)
        assert sum((x ^ y).bit_count() for x, y in zip(lower, upper)) == 15*v - 45


def probes():
    # All d=2 choices for each of m=3 rows, both AND and OR.
    # Literal inputs come in free pairs. No complements are supplied by a gate.
    m, d = 3, 2
    r = (m - 1).bit_length()
    def word(i):
        return sum(1 << (2*t + ((i >> t) & 1)) for t in range(r))
    def terms(x):
        return [i for i in range(m) if (word(i) & x) == word(i)]
    for i in range(m):
        assert terms(word(i)) == [i]
    tables = list(product(combinations(range(m), d), repeat=m))
    def value(table, x, y):
        return any(j in table[i] for i in terms(x) for j in terms(y))
    full = (1 << (2*r)) - 1
    signatures = []
    for table in tables:
        assert not value(table, 0, 0) and value(table, full, full)
        sig = tuple(value(table, word(i), word(j)) for i, j in product(range(m), repeat=2))
        assert sig == tuple(j in row for row in table for j in range(m))
        signatures.append(sig)
    for neutral in (False, True):
        def combine(x, y):
            return x and y if neutral else x or y
        outputs = {(tuple(combine(x, neutral) for x in a),
                    tuple(combine(neutral, y) for y in b))
                   for a, b in product(signatures, repeat=2)}
        assert len(outputs) == comb(m, d)**(2*m)
    print(f"{len(tables)} tables, {len(outputs)} ordered pairs per operation")


def counting():
    # Exact integer certificates. The spare budget is illustrative, without
    # substituting a finite threshold for the asymptotic cost of the separator.
    for h in (16, 32, 64, 128, 256):
        p = 2**h
        s = p**8
        d = 8*h
        m = s // (d + 10)
        r = (m - 1).bit_length()
        assert 8*r <= 15*(p//16) - 45
        assert m*(d + 9) + m <= s
        t = (2*d - 12*(d-1).bit_length())*s // d
        # log2 of the number of pairs is at least lb. The short codes
        # use 2 bits per token (3 gate types or a reference), plus labels.
        lb = 2*m*d*((m//d).bit_length() - 1)
        ub = 2*(2*t + 1) + (t + 1)*(p + t + 1).bit_length()
        print(f"log2 P={h}, T/S={t/s:.5f}, log2 margin >= {(lb-ub-1)//s} S")
        assert lb > ub + 1


if __name__ == "__main__":
    gap()
    probes()
    counting()
