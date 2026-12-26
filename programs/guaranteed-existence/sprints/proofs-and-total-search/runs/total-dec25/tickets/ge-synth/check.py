"""Finite checks for the modular example. Python 3.10+, no dependencies."""
from collections import Counter
from itertools import combinations, product


def encoding(k, b):
    """Take the lexicographically first integer passing the distance test."""
    span, rows = [0], []
    for _ in range(k):
        v = next(v for v in range(1 << b)
                 if all((u ^ v).bit_count() >= k for u in span))
        rows.append(v)
        span += [u ^ v for u in span]
    assert len(set(span)) == 2**k and min(x.bit_count() for x in span[1:]) >= k
    return rows


def marginals(rows, b, k):
    """Every pattern of fewer than k raw bits in each label fiber."""
    labels = [sum(((x & row).bit_count() % 2) << j for j, row in enumerate(rows))
              for x in range(1 << b)]
    for r in range(k):
        for coords in combinations(range(b), r):
            mask = sum(1 << j for j in coords)
            counts = Counter((label, x & mask) for x, label in enumerate(labels))
            assert len(counts) == 2**(len(rows) + r)
            assert set(counts.values()) == {2**(b - len(rows) - r)}


def slot(i, h):
    return 2 * (i % 2) + h


def special(i, h):
    row = [0] * 4
    row[slot(i, h)] = i
    for j in range(2):
        row[slot(i - 1, j)] = i - 1
    return (*row, i % 2)


def hits(point):
    return [(label, j % 2) for j, label in enumerate(point[:4])
            if label and j // 2 == label % 2]


def blocks(c):
    # Two nonzero uniform coefficients on the private completions.
    a = -1 if c == 1 else 1
    return a, c - a


def check(k):
    b = 5*k
    m = 2**k - 1
    w = 4*b + k + 1
    rows = encoding(k, b)
    # Exhaust the fibers directly in small ranks. At k=3, also check
    # a shorter valid map to keep raw enumeration small.
    if k <= 2:
        marginals(rows, b, k)
    if k == 3:
        marginals([0b000111, 0b011001, 0b101010], 6, k)
    marginals([(1 << k) - 1], k, k)
    c = [0]
    special_rows = {}
    dual = Counter()
    for i in range(1, m + 1):
        c.append(1 - 2*c[-1])
        for h in range(2):
            p = special(i, h)
            assert p not in special_rows
            special_rows[p] = (i, h)
            expected = {(i, h)} | ({(i-1, 0), (i-1, 1)} if i > 1 else set())
            assert set(hits(p)) == expected
            for parent in hits(p):
                dual[parent] += (-2)**(m-i)
    assert all(v == int(i == m) for (i, h), v in dual.items())
    assert len(dual) == 2*m and 3*c[m] == 1 + 2**m
    slack_max = 0
    # One representative per four labels and tag suffices. Count all
    # concrete completions via the equal fiber and private partition sizes.
    num_fillers = 0
    for p in product(range(m+1), range(m+1), range(m+1), range(m+1), range(2)):
        terms = [c[i] for i, _ in hits(p)]
        gated = sum(i % 2 == p[-1] for i, _ in hits(p))
        if p not in special_rows:
            num_fillers += 2**(w - 1 - 4*k - 1)
            terms.append(1 - sum(terms))
            gated += 1 - gated
        assert gated == sum(terms) == 1
        coeffs = [a for v in terms for a in blocks(v)]
        assert all(coeffs) and sum(coeffs) == 1 and len(coeffs) <= 10
        for q in (2, 3, 4, 5, 6, 8, 11, 97):
            residue_mass = sum(1 + ((a-1) % q) for a in coeffs)
            slack, rem = divmod(residue_mass-1, q)
            assert rem == 0 and 0 <= slack <= 9
            slack_max = max(slack, slack_max)
    parents = 2*m * 2**(b-k)
    clauses = 2 * (parents * 2**(w-b) + num_fillers * 2)
    assert 2**(w-2) <= num_fillers <= 2**(w-1)
    print(f"k={k} w={w} clauses={clauses} final={c[m]} "
          f"max_slack={slack_max} cheap_at={w+k}")


if __name__ == "__main__":
    for k in range(1, 5):
        check(k)
