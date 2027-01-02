"""Exact controls for the fourth-root review. Standard library only.

These check factorizations and inequalities on supplied data. No SDP is run.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt, lcm


def bit(x, i):
    return (x >> i) & 1


def word_loss(a, s, t, x):
    j = (a & x).bit_count()
    return t * (1 - s) + (s - t) * j + comb(j, 2)


def row(a, k):
    yield 1
    for i in range(k):
        for b in range(2):
            hit = int(bit(a, i) == b)
            yield hit
            for j in range(i + 1, k):
                for d in range(2):
                    yield hit * (bit(a, j) == d)


def column(c, s, t, x, k, scale):
    yield word_loss(c, s, t, x)
    for i in range(k):
        earlier = (c & x & ((1 << i) - 1)).bit_count()
        for b in range(2):
            hit = int(bit(c, i) != b)
            sign = (2 * b - 1) * bit(x, i)
            yield hit * (2 * scale - (k - i - 1) + sign * (s - t + earlier))
            for j in range(i + 1, k):
                for d in range(2):
                    yield hit * (1 + sign * d * bit(x, j))


def tilted_cube():
    k, r, scale = 9, 3, 1 << 151
    rows = {}
    for labels in combinations(range(k), r):
        a = sum(1 << i for i in labels)
        factors = tuple(row(a, k))
        assert set(factors) <= {0, 1} and len(factors) == 1 + 2 * k * k
        rows[a] = tuple(i for i, z in enumerate(factors) if z)
    a, c = 0b111, 0b111000
    tested = 0
    for vertex, s, t, x in product((0, a, c, (1 << k) - 1), range(2), range(2), range(1 << k)):
        values = tuple(column(vertex, s, t, x, k, scale))
        assert min(values) >= 0 and len(values) == 1 + 2 * k * k
        for mask, active in rows.items():
            target = word_loss(mask, s, t, x) + 2 * scale * (mask ^ vertex).bit_count()
            assert sum(values[i] for i in active) == target
            tested += 1

    # Both pure rows have one hit on this word. Vary their mixing weight.
    x = (1 << 0) | (1 << 3) | (1 << 6)
    assert word_loss(a, 0, 1, x) == word_loss(c, 0, 1, x) == 0
    assert word_loss(0b100110, 0, 1, x) == 1
    denom = 1 << 257
    checked = ties = 0
    for num in (0, denom // 2 - 1, denom // 2, denom // 2 + 1, denom):
        prices = [2 * (num * bit(a, i) + (denom - num) * bit(c, i)) - denom
                  for i in range(k)]
        scores = [scale * sum((2 * bit(v, i) - 1) * p for i, p in enumerate(prices))
                  for v in range(1 << k)]
        best = max(scores)
        assert best == scale * sum(map(abs, prices))
        assert scores.count(best) == (2 ** (2 * r) if 2 * num == denom else 1)
        if abs(2 * num - denom) == 2:
            assert F(min(best - y for y in scores if y < best), denom) == F(1, 1 << 104)
        for v, value in enumerate(scores):
            vals = tuple(column(v, 0, 1, x, k, scale))
            averaged = (num * sum(vals[i] for i in rows[a])
                        + (denom - num) * sum(vals[i] for i in rows[c]))
            gap = averaged - (best - value)
            assert gap == 4 * scale * r * min(num, denom - num)
            checked += 1
            ties += value == best
    return tested, checked, ties


def ceil_log2(z):
    return (z - 1).bit_length()


def field_length(k):
    d = comb(k, 2)
    h = factorial(d) << (k * (d - 1))
    # Compute the two ceilings exactly. Only the bit length of U is needed.
    exp = (d * (d + 1) + ceil_log2((8 * h) ** (4 * d)) + 3) // 4
    j = ((4 * h << exp) + 1).bit_length()
    return d * j


def block_array(t):
    u = 5 - t
    return (t * (t - 1) / 20, t * u / 25, u * (u - 1) / 20)


def perturb():
    # Two five-label blocks and five unused labels, r=5. Check all word
    # count profiles, computing singleton masses from the supplied edges.
    h = field_length(15)
    for depth in (0, 1, 257, 1025):
        wt = F(1, 2 ** depth) if depth else F(0)
        a, b, c = z = [(1 - wt) * p + wt * q for p, q in
                       zip(block_array(F(2)), block_array(F(3, 2)))]
        assert min(z) >= 0 and 10 * a + 25 * b + 10 * c == 10
        den = lcm(*(q.denominator for q in z))
        for edge in z + [F(0)]:
            y = int(edge * den)
            assert F(y, den) == edge
            for minus in (0, (1 << 2048) - 1):
                plus = y + minus
                assert 0 <= plus and plus.bit_length() <= h and plus - minus == y
        m1, m2 = (4 * a + 5 * b) / 4, (4 * c + 5 * b) / 4
        bad = set()
        for i, j in product(range(6), repeat=2):
            loss = 1 - m1 * i - m2 * j + comb(i, 2) * a + i * j * b + comb(j, 2) * c
            if (i, j) == (5, 0):
                assert loss == -wt / 8
            if loss < 0:
                assert (20 * den * loss).denominator == 1 and 20 * den * loss <= -1
                bad.add((i, j))
        assert bad == ({(5, 0)} if wt else set())
    return h


def determinant(matrix):
    """Schur expansion. In this test every successive pivot must be positive."""
    if not matrix:
        return F(1)
    pivot, *tail = matrix[0]
    assert pivot > 0
    return pivot * determinant([[r[j + 1] - r[0] * x / pivot for j, x in enumerate(tail)]
                                for r in matrix[1:]])


def atom(w, rounded):
    # In coordinates on the span of the 32 words, the initial six ones
    # become one coordinate. The ridge there is divided by six.
    v = [1] + [bit(w, i) for i in range(5)]
    return [[F(x * y) + (F(1, 800 if i else 4800) if i == j and rounded else 0)
             for j, y in enumerate(v)] for i, x in enumerate(v)]


def combine(a, b, left, right):
    return [[left * x + right * y for x, y in zip(r, s)] for r, s in zip(a, b)]


def leverage(center, w):
    # Rank-one determinant identity checked against a direct formula at step 0.
    return determinant(combine(center, atom(w, False), 1, 1)) / determinant(center) - 1


def fixed_trace():
    center = atom(0, True)
    for w in range(32):
        assert leverage(center, w) == F(4800, 4801) + 800 * w.bit_count()
    for w in (1, 2, 4, 8, 16, 31):
        assert leverage(center, w) > 8 * 16 - 1
        updated = combine(center, atom(w, True), F(31, 32), F(1, 32))
        assert determinant(updated) > 2 * determinant(center)
        center = updated
    last = [leverage(center, w) for w in range(32)]
    assert 50 < max(last) < 51
    for w in range(32):
        determinant(combine(center, atom(w, False), 8 * 16, -1))
    return len(last)


def repair_costs():
    count = 0
    for k in (3 * r for r in range(10, 1610)):
        s = 3 + isqrt(16 * (k + 1) - 1)
        m = max(8, 1 + isqrt(16 * s - 1))
        assert m + 1 < s
        w = sum(comb(k, j) << j for j in range(m + 2))
        assert w <= (m + 1) * s * k**m
        count += 1
    return count


if __name__ == "__main__":
    print("Pure entries, mixed entries, maximizing mixed-test vertices:", tilted_cube())
    print("Signed field width per sign at r=5:", perturb())
    print("Simultaneous words covered after six prescribed updates:", fixed_trace())
    print("Correction budgets checked:", repair_costs())
