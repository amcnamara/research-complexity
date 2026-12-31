"""Exact small chart calculation for the local differences in normal.md."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from checks import rank


def without_first(s):
    return s & (s-1)


def second(s):
    a = without_first(s)
    if not a:
        return ()
    b = without_first(a)
    return ((s, 1), (a, -1), (s ^ a ^ b, -1), (b, 1))


def first(s):
    return ((s, 1), (without_first(s), -1)) if s else ()


def coefficient(row, i):
    return sum(v for j, v in row if i == j)


def small_ranks():
    for r in range(2, 7):
        n = 1 << r
        for test, loss in ((first, 1), (second, r+1)):
            rows = [[coefficient(test(s), i) for i in range(n)] for s in range(n)]
            assert rank(rows) == n-loss


def split():
    # One output suffices for a coefficient identity. Repeat separately
    # in all outputs. The last four signs have six available pair characters.
    h, m, q = 6, 9, 4
    n = 1 << (m-1)
    k = 1 << h
    masks = [a | b for a, b in combinations((1 << j for j in range(q)), 2)][:q+1]

    def char(y, mask):
        return (-1)**((y & mask).bit_count())

    for a in masks:
        for b in [0]+[1 << j for j in range(q)]:
            assert sum(char(y, a ^ b) for y in range(1 << q)) == 0

    active = defaultdict(int)
    # Store constant and nonconstant character coefficients in the extra cube.
    # The tag chosen here checks the local formulas, not the large minors.
    per_row = []
    min_disc = {}
    for s in range(n):
        row = {}
        prefix = s % k
        for j in range(m+q):
            def value(t):
                return 1 if not j or j >= m else char(t, 1 << (j-1))

            extra = 0 if j < m else 1 << (j-m)
            tag = masks[0 if j < m else 1+j-m]
            grouped = defaultdict(int)
            for t, v in (second if j < m else first)(s):
                grouped[t % k] += v*value(t)
            assert sum(grouped.values()) == 0
            grouped[prefix] += 0
            for part, discrepancy in grouped.items():
                base = value(s) if part == prefix else 0
                if not base and not discrepancy:
                    continue
                key = (j, part)
                assert (part ^ prefix).bit_count() <= 2
                row[key] = (base, discrepancy, extra, tag)
                min_disc[key] = min_disc.get(key, 0)+discrepancy**2
                active[key] += 1
        per_row.append(row)

    assert len(active) == k*(m+q) and min(min_disc.values()) > 0
    assert max(active.values())*k <= n*(1+h+comb(h, 2))
    assert max(map(len, per_row)) <= 4*m+2*q
    for scale in (10**4, 10**40):
        for key in active:
            # P1 can only come from the base character. Orthogonality
            # bounds its energy by 1/k. Tag energy is exactly as below.
            price = Q(active[key], n)*(Q(1, k)+Q(scale**2*min_disc[key], n))
            assert Q(1, k) / price <= Q(1, scale)
        for s, row in enumerate(per_row):
            for y in range(1 << q):
                recovered = [0]*(m+q)
                for (j, _), (base, discrepancy, extra, tag) in row.items():
                    v = base*char(y, extra) + scale*discrepancy*char(y, tag)
                    assert v != 0
                    recovered[j] += v
                assert recovered == [1]+[char(s, 1 << j) for j in range(m-1)]+[
                    char(y, 1 << j) for j in range(q)]
    print("local ranks 10, split columns", len(active), "maximum active", max(map(len, per_row)),
          "maximum support", Q(max(active.values()), n), "representatives per scale", n << q)


if __name__ == "__main__":
    small_ranks()
    split()
