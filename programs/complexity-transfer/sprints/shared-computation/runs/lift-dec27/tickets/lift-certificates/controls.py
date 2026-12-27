"""Finite exact controls for the paired terminal argument. Python 3.11+."""

from collections import Counter
from itertools import product


def pack(words):
    return sum(1 << w for w in set(words))


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def compression():
    # Two pairs per letter, two letters. Every orientation subfamily.
    tuples = list(product(range(2), repeat=2))
    projection = {
        j: [((y >> j[0]) & 1) + 2 * ((y >> (2 + j[1])) & 1) for y in range(16)]
        for j in tuples
    }
    projections = []
    for b in range(1 << 16):
        projections.append([pack(projection[j][y] for y in members(b)) for j in tuples])
    changed = 0
    for old in range(1 << 16):
        b = old
        for bit in (1, 2, 4, 8):
            c = b
            for y in members(b):
                if y & bit and not b & (1 << (y ^ bit)):
                    c ^= (1 << y) | (1 << (y ^ bit))
            assert b.bit_count() == c.bit_count()
            for p, q in zip(projections[b], projections[c]):
                assert q.bit_count() <= p.bit_count()
            b = c
        changed += b != old
        for p, q in zip(projections[old], projections[b]):
            # Replace the largest possible set of old missing signs per tuple.
            wanted = 4 - p.bit_count()
            chosen = list(members(15 ^ q))[:wanted]
            assert len(chosen) == wanted
            assert all(s & v != s for s in chosen for v in members(q))
    return changed


def posterior():
    # Relative weights are computed by enumeration of the latent W and X.
    count = 0
    for m in range(1, 8):
        weights = Counter()
        for w in range(1 << m):
            for j, b in product(range(m), range(2)):
                weights[w | (b << j), j, b] += 3 ** (m - w.bit_count())
        for q in range(1 << m):
            count += 1
            base = 3 ** (m - q.bit_count())
            for j in range(m):
                assert weights[q, j, 0] == base
                assert weights[q, j, 1] == 4 * base * ((q >> j) & 1)
    # At and above the actual m-pair threshold, test all posterior shapes.
    # Ticket positions carry multiplicity one or four. Four samples use one
    # offset and are spaced by exactly a quarter turn.
    shapes = 0
    for m in (16, 17, 31, 32, 65):
        for size in range(m + 1):
            tickets = list(range(m)) + [j for j in range(m, m + size) for _ in range(4)]
            n = len(tickets)
            actual = Counter()
            for offset in range(n):
                chosen = [tickets[(offset + i * n) // 4] for i in range(4)]
                assert len(set(chosen)) == 4
                actual.update(chosen)
            assert actual == Counter({j: 4 * t for j, t in Counter(tickets).items()})
            shapes += 1
    return count, shapes


def agreements():
    # On two four-symbol coordinates, count ordered pairs at each
    # agreement level. The polynomial below is scaled by 16*12^2.
    words = list(product(range(4), repeat=2))
    agree = [[sum(a == b for a, b in zip(x, y)) for y in words] for x in words]
    maxima = [0, 0, 0]
    for family in range(1, 1 << len(words)):
        f = list(members(family))
        k = Counter(agree[x][y] for x in f for y in f)
        degree = min(k)
        maxima[degree] = max(maxima[degree], len(f))
        coeffs = [16*k[0], 12*k[1] - 8*k[0], k[0] - 3*k[1] + 9*k[2]]
        assert all(c == 0 for c in coeffs[:degree])
        assert sum(coeffs) == 9*len(f)**2
        assert sum(abs(c)*2**i for i, c in enumerate(coeffs)) <= 12**2 * len(f)
        assert len(f) * 2**degree <= 16
    return maxima


def witness():
    # The candidate row can be different for each planted x at the same Q.
    # Each row has two contacts. Distinct rows share none.
    demands = [frozenset((j, 16 + j)) for j in range(16)]
    q = set().union(*demands)
    for x in demands:
        w = q - x
        assert q == w | x
        other = min(demands, key=lambda u: len(x & u))
        assert other <= w
        assert any(u - w == x for u in demands)
    assert all(any(x & u for x in demands) for u in demands)


def quantifiers():
    # Every word occurs, yet no fixed row realizes all words on B.
    # With all signs zero, even the fixed all-ones word disappears.
    records = []
    for n, m in ((2, 2), (3, 2), (2, 3), (4, 2)):
        columns = [y for y in product(range(2**m), repeat=n) if 0 in y]
        assert len(columns) == 2**(m*n) - (2**m - 1)**n
        all_words = set(range(2**n))
        ones = 2**n - 1
        obtained = set()
        for j in product(range(m), repeat=n):
            projection = {sum(((block >> i) & 1) << l
                              for l, (block, i) in enumerate(zip(y, j)))
                          for y in columns}
            assert ones not in projection
            for signs in all_words:
                image = {v ^ signs for v in projection}
                assert ones ^ signs not in image
                obtained.update(image)
        assert obtained == all_words
        records.append((n, m, len(columns)))
    return records


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Column sets changed out of 65536", compression())
    print("Posterior weights and mixture shapes", *posterior())
    print("Largest families at agreement 0, 1 and 2", *agreements())
    witness()
    print("Posterior witness dependence passed")
    print("Zero orientation blocks (letters, pairs, tables)", quantifiers())
