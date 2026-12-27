"""Check the restricted cover, its exact winning multiplicities and report map.

Rows of a binary linear output map are represented by integers. Only the
small projection maps are materialized. No enumeration of large tables.
"""

from collections import Counter
from itertools import combinations, cycle, islice, product
from math import comb


def rank(rows):
    basis = {}
    for row in rows:
        while row:
            bit = row.bit_length() - 1
            if bit not in basis:
                basis[bit] = row
                break
            row ^= basis[bit]
    return len(basis)


def projection(b):
    # Coordinates of X, s X in the basis with defining relation
    # a^(b+1) = a + 1 for b=1,2,3. Append the b free coordinates of Y.
    def slope(s):
        answer = [1 << (b + 1 + i) for i in range(b)]
        for j in range(b + 1):
            for i in range(b):
                if (s >> i) & 1:
                    answer[i] ^= 1 << j
            top, s = s >> b, (s << 1) % (1 << (b + 1))
            s ^= 3 * top
        return answer

    m = (1 << b) + 2
    slopes = list(map(slope, range(m)))
    for a, c in combinations(slopes, 2):
        assert rank(a + c) == 2 * b
    # On each group, shift every visible word except two.
    for group in range(m):
        visible = [s for i, s in enumerate(slopes) if i != group]
        shifted = [row ^ ((1 << (1 + i)) if i >= 2 * b else 0)
                   for i, row in enumerate(sum(visible, []))]
        assert rank(shifted) == b * (m - 1)
    return comb(m, 2)


def restriction(b):
    m = (1 << b) + 2
    L = m - 1
    base_pairs = list(combinations(range(m), 2))
    p = (m * m + len(base_pairs) - 1).bit_length()
    M = 1 << p
    labels = frozenset(range(M))
    blocks = [frozenset(range(i * m, (i + 1) * m)) for i in range(m)]
    common = frozenset(range(m * m, M))
    pair = dict(zip(sorted(common), cycle(base_pairs)))
    rare = [frozenset([i * m] + [x for x in common if i not in pair[x]])
            for i in range(m)]
    regular = [block - {x} for block in blocks for x in sorted(block)]
    faces = [common] + rare + regular
    tests = blocks + [frozenset(ab) for ab in combinations(labels, 2)
                      if not any(frozenset(ab) <= f for f in faces)]
    assert all(not f.issuperset(test) for test in tests for f in faces)
    # Every proper subgroup omitting m-1 labels is a parity block.
    cols = [1 << i for i in range(L)] + [(1 << L) - 1]
    assert all(rank(cols[:i] + cols[i+1:]) == L for i in range(m))
    # Pick the first d for which the padding with disjoint pairs fits.
    d = 1
    while True:
        r = L * d + 1
        g = m * (m * d + 1)
        h, k = g + r + 2, g + 2
        if h >= len(tests) and p + b * ((h + len(tests) + 1) // 2) <= b * k:
            break
        d += 1
    D = m * m + L
    assert k * D - h * m * m == m - 2
    n = Counter({common: r - m + 2})
    n.update(rare)
    for j, f in enumerate(regular):
        n[f] = d + int(j % m == 0)
    assert sum(n.values()) == h
    for x in labels:
        assert sum(number for f, number in n.items() if x in f) == r
    for x in common:
        assert tuple(i for i in range(m) if x not in rare[i]) == pair[x]
    padding = [frozenset((0, m)), frozenset((2 * m, 3 * m))]
    assert all(f in tests for f in padding)
    used = Counter(i for test in tests for i in test)
    for test in islice(cycle(padding), h - len(tests)):
        used.update(test)
    assert p + b * max(used.values()) <= b * k
    assert (r - m + 2) + (m - 3) == L * d
    print(f"b={b} p={p} tests={len(tests)} h={h} k={k} report={b*k+1}")


def counts(m, bound):
    L = m - 1
    feasible = []
    for n in product(range(bound + 1), repeat=m):
        peak = sum(sorted(n)[-2:])
        extra = m - 2 + peak - sum((u + L - 1) // L for u in n)
        if extra <= 0:
            feasible.append((n, extra))
    assert feasible == [((1,) * m, 0)]
    return (bound + 1) ** m


if __name__ == "__main__":
    print("count patterns", counts(4, 10) + counts(6, 5))
    for bits in [1, 2, 3]:
        print("pair ranks", projection(bits))
        restriction(bits)
