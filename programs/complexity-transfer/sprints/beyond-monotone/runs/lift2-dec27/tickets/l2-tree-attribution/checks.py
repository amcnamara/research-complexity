"""Finite exact tests of the rank profile and normalization, using only Python."""

from itertools import combinations, product
from math import gcd, lcm, prod, factorial


def rank(rows):
    """Integer elimination with primitive rows, hence rank over the rationals."""
    pivots = {}
    for row in rows:
        r = list(row)
        for j in range(len(r)):
            if not r[j]:
                continue
            if j not in pivots:
                pivots[j] = r
                break
            v = pivots[j]
            a, b = v[j], r[j]
            r = [a * x - b * y for x, y in zip(r, v)]
            divisor = gcd(*r) or 1
            r = [x // divisor for x in r]
    return len(pivots)


def profile(n, edges, q, charge, w, tip=False):
    # Bitsets encode vertices or edges according to context.
    m = len(edges)
    star = sum(1 << i for i, e in enumerate(edges) if w in e)
    k = n // 2
    all_edges = (1 << m) - 1
    shores = []
    for s in range(1 << n):
        if s.bit_count() <= k:
            cut = sum(1 << i for i, (a, b) in enumerate(edges)
                      if (s >> a ^ s >> b) & 1)
            shores.append((s, cut, (s & charge).bit_count() % 2))
    middle = [(s, d, c) for s, d, c in shores
              if s.bit_count() == k and not (s >> w) & 1]
    assert len({d for _, d, _ in middle}) == len(middle)

    def value(terms, z):
        return sum((-1) ** (c + ((all_edges ^ d) & z).bit_count())
                   for _, d, c in terms)

    full = [value(shores, z) for z in range(1 << m)]
    local = [value(middle, z) for z in range(1 << m)]
    for z in range(1 << m):
        if ((z & star).bit_count() ^ charge >> w) & 1:
            assert full[z] == local[z]

    def rows(tab, fixed=False):
        if fixed:
            assert star.bit_count() == 1
        for addresses in product(range(q), repeat=m):
            if fixed and addresses[star.bit_length() - 1]:
                continue
            row = []
            for y in range(1 << (m * q)):
                if fixed:
                    block = (y >> (q * (star.bit_length() - 1))) & ((1 << q) - 1)
                    if block != ((1 << q) - 1) * (1 ^ (charge >> w & 1)):
                        continue
                z = sum((y >> (i * q + a) & 1) << i
                        for i, a in enumerate(addresses))
                row.append(tab[z])
            yield row

    def dimension(fixed=False):
        free = all_edges ^ (star if fixed else 0)
        # Enumerate the nonconstant support of each tensor basis direction.
        return sum((q - 1) ** mask.bit_count() for mask in range(1 << m)
                   if mask & ~free == 0 and any(mask & d == 0 for _, d, _ in middle))

    a, b = rank(rows(full)), rank(rows(local))
    assert a == q ** m and b == dimension()
    c = None
    if tip:
        c = rank(rows(full, True))
        assert n % 2 == 0 and c == dimension(True)
    return a, b, c


def normalization(r):
    d = 2 * r + 1
    denominators = [d - 2 * i for i in range(r + 1)]
    scale = lcm(*denominators)
    table = [scale // h for h in denominators]
    values = table
    for i in range(r + 1):
        assert values[0] * prod(denominators[:i + 1]) == scale * 2 ** i * factorial(i)
        values = [y - x for x, y in zip(values, values[1:])]
    n = 1 << r
    assert rank([[table[(a & b).bit_count()] for b in range(n)] for a in range(n)]) == n
    return n


def main():
    tables = list(product((0, 1), repeat=2))
    for masks in [(0,), (0, 1)]:
        print("one-edge rank", rank([[1 + (-1) ** (t[x] ^ mask) for t in tables]
                                      for mask in masks for x in (0, 1)]))
    path = [(0, 1), (1, 2), (2, 3)]
    tests = [
        (4, path, 2, 1, 3, True),
        (4, path, 3, 7, 3, True),
        (4, path + [(2, 0)], 2, 13, 3, True),
        (4, path + [(3, 0)], 2, 2, 0, False),
        (5, path + [(3, 4), (4, 0)], 2, 31, 2, False),
        (4, list(combinations(range(4), 2)), 2, 7, 2, False),
    ]
    for test in tests:
        print("rank profile", profile(*test))
    print("normalized ranks", [normalization(r) for r in range(1, 7)])


if __name__ == "__main__":
    main()
