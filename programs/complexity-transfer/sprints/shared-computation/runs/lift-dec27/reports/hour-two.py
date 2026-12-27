"""Finite checks for the second audit. Run with python3 -B hour-two.py."""
from collections import Counter
from itertools import combinations, permutations, product


def check_majority():
    words = 0
    for q in range(3, 16, 2):
        for x in product((0, 1), repeat=q):
            z = list(x)
            gates = 0
            for last in range(1, q):
                for j in range(last, 0, -1):
                    a, b = z[j - 1:j + 1]
                    z[j - 1], z[j] = a | b, a & b
                    gates += 2
            assert z == sorted(x, reverse=True)
            assert z[q // 2] == (2 * sum(x) > q)
            assert gates == q * (q - 1)
            words += 1
    print(words, "insertion network inputs")


def check_marginals():
    pairs = 0
    for m in range(2, 7):
        r = m // 2
        labels = range(m)
        tables = list(combinations(labels, r))
        for x in labels:
            for y in tables:
                rows, cols = Counter(), Counter()
                for p in permutations(labels):
                    a, b = p[x], tuple(sorted(p[i] for i in y))
                    assert (a in b) == (x in y)
                    rows[a] += 1
                    cols[b] += 1
                    pairs += 1
                assert len(rows) == m and len(set(rows.values())) == 1
                assert len(cols) == len(tables) and len(set(cols.values())) == 1
        for u in product((0, 1), repeat=r):
            table = u + (1,) * (r - sum(u)) + (0,) * (m - 2 * r + sum(u))
            assert len(table) == m and sum(table) == r and table[:r] == u
    print(pairs, "address, table and permutation triples")


def check_coupling(q, n):
    """Track binary first-hit mass for each decoded first hit of rule two."""
    k = 2 ** (q - 1).bit_length()
    words = list(product(range(q), repeat=n))
    terms = [x for x in product(range(q + 1), repeat=n) if x != (q,) * n]

    def matches(cylinder, values):
        return all(a == q or a == b for a, b in zip(cylinder, values))

    masks = [
        sum(1 << j for j, y in enumerate(words) if matches(c, y))
        for c in terms
    ]
    # Canonical codes force one letter. Spare codes leave that letter uniform.
    # Weights use the common denominator (q * k) ** n.
    codes = list(product(range(k), repeat=n))
    possible = {
        z: [(h, q ** sum(a < q for a in z)) for h, y in enumerate(words)
            if all(a >= q or a == b for a, b in zip(z, y))]
        for z in codes
    }
    hits = [{z for z in codes if matches(c, z)} for c in terms]
    for i, first in enumerate(hits):
        for j, second in enumerate(hits):
            reserved = [0] * len(words)
            for z in second - first:
                for h, weight in possible[z]:
                    reserved[h] += weight
            width = sum(a != q for a in terms[j])
            for h, count in enumerate(reserved):
                if ((masks[j] & ~masks[i]) >> h) & 1:
                    assert count * k**width == q**width * k**n
    print(q, n, len(terms)**2, "ordered cylinder pairs checked")


if __name__ == "__main__":
    check_majority()
    check_marginals()
    for alphabet, cells in [(2, 3), (3, 2), (5, 2), (6, 2), (7, 2)]:
        check_coupling(alphabet, cells)
