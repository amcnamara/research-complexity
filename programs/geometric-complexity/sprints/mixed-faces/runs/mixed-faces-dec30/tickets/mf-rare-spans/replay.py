"""Exact incidence and moment checks for graphs.md, with a small field."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product


def field_product(a, b):
    # Polynomial representatives in F_2[T]/(T^3+T+1).
    value = 0
    while b:
        if b & 1:
            value ^= a
        a <<= 1
        if a & 8:
            a ^= 11
        b >>= 1
    return value


def values(coeffs, field):
    for x in field:
        y = 0
        for c in coeffs:
            y = field_product(x, y) ^ c
        yield y


def moment_counts():
    r = 8
    field = range(r)
    n = r**4
    assert all(len({field_product(a, b) for b in field}) == r for a in range(1, r))
    masks = [tuple(values(c, field)) for c in product(field, repeat=4)]
    assert len(set(masks)) == n
    assert all(min(Counter(row).values()) == r**3 for row in zip(*masks))
    # Pair intersections are obtained from differences of polynomials.
    roots = Counter(row.count(0) for row in masks[1:])
    assert max(roots) <= 3 and sum(roots.values()) == n - 1
    # With the cubic coefficient and one of four quadratic parts fixed,
    # the number of columns equals the number of triples. Each hit repeats
    # for r/4 choices of the third symbol.
    block = r**3 // 4
    for start in range(0, n, block):
        cols = masks[start : start + block]
        assert len(cols) == block and len(cols[0]) * (r // 4) == r**2 // 4
        for word in zip(*cols):
            assert Counter(word) == {b: r**2 // 4 for b in field}
    # After fixing the hit at (0,0), the other evaluations are still
    # pairwise uniform. Translations of the argument and constant give
    # the same counts for every hit.
    active = [row for row in masks if row[0] == 0]
    assert len(active) == r**3
    for a in range(1, r):
        for b in range(1, a):
            counts = Counter((row[a], row[b]) for row in active)
            assert len(counts) == r**2 and set(counts.values()) == {r}

    prob = Q(1, r)
    ell = Q(r - 1, r**3)
    off2 = sum(freq * Q(t - 1, r**3) ** 2 for t, freq in roots.items())
    off4 = sum(freq * Q(t - 1, r**3) ** 4 for t, freq in roots.items())
    assert ell**2 + off2 == ell
    second = prob * (1 - prob)
    fourth = prob * (1 - prob) ** 4 + (1 - prob) * prob**4
    independent = n * (fourth * ell**4 + second**2 * (2 * ell**2 * off2 + off4))
    actual = (1 - 2 * prob) ** 4 + (r - 2) * prob**4
    assert independent <= n * prob * (ell**4 + 3 * prob * ell**3)
    assert actual - independent > Q(3, 10)
    print(f"r={r}: {n} masks, {n//block} regular blocks, roots {dict(sorted(roots.items()))}")
    print(f"fourth traces: graph {actual}, independent {independent}, gap {actual-independent}")


def large_counts(t):
    r = 2**t
    m = r**2
    d = m**2
    prefix = 3 * t - 2
    slots = r**3
    rank = r**3 // 4
    assert Q(r**2, 4) >= 1 + Q(3 * (r**3 // 16 - 1), r)
    assert Q(r**4, 16) >= 1 + Q(9 * (d - 1), r**2)
    assert slots - rank + 1 >= 3 * rank
    assert (m - prefix) * m > d // 8
    cost = (1 + Q(1, r)) * (prefix + 1) * slots
    print(f"r={r}: both union bounds pass, signed grouping cost/d <= {cost/d}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use assertions for this replay.")
    moment_counts()
    for t in (8, 10, 14):
        large_counts(t)
