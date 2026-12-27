"""Finite truth tables for the 2 by 2 grid, the half adder and the crossing."""
from collections import Counter
from itertools import product


def cycle():
    # Edge order is top, left, right, bottom (lexicographic endpoints).
    # Vertex order is TL, TR, BL, BR, with incident edges in edge order.
    terms = []
    for t, l, r, b in product(range(2), repeat=4):
        rows = ((t, l), (t, r), (l, b), (r, b))
        terms.append(sum(1 << (4 * i + 2 * u + v) for i, (u, v) in enumerate(rows)))
    assert len(set(terms)) == 16
    counts = [sum(x & term == term for term in terms) for x in range(1 << 16)]
    assert [counts[x] for x in (0x1100, 0x1111, 0x1144, 0x1155)] == [0, 1, 1, 2]
    found_pair = bytearray(len(counts))
    for x, k in enumerate(counts):
        # Every strict submask is contained in some one-bit deletion.
        found_pair[x] = k == 2 or any(found_pair[x ^ (1 << j)]
                                      for j in range(16) if x >> j & 1)
        assert bool(found_pair[x]) == (k >= 2)
        if all(((x >> j) & 15).bit_count() <= 2 for j in range(0, 16, 4)):
            assert k == 0 or k & (k - 1) == 0
    print("cycle counts", sorted(Counter(counts).items()))
    print("positive even", sum(k > 0 and k % 2 == 0 for k in counts))


def ports():
    # Multiplicities, so that accidental extra completions fail the test.
    xor = Counter()
    joint = Counter()
    for a, b, c, p, q, r in product(range(2), repeat=6):
        if (p + q, p + r, q + r) == (a, b, c):
            xor[a, b, c] += 1
            joint[a, b, c, p] += 1
    pairs = list(product(range(2), repeat=2))
    assert joint == Counter((a, b, a ^ b, a & b) for a, b in pairs)
    cross = Counter()
    for a, b, d, e, c in product(range(2), repeat=5):
        cross[a, b, d, e] += xor[a, b, c] * xor[b, c, d] * xor[a, c, e]
    assert +cross == Counter((a, b, a, b) for a, b in pairs)
    print("half adder and crossing each have four unique fillings")


if __name__ == "__main__":
    cycle()
    ports()
