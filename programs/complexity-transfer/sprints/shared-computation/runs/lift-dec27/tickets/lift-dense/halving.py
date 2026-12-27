"""Exact finite checks of nested row components and the alphabet estimates."""

from collections import Counter
from itertools import combinations, product
from math import comb, lcm, prod
from random import Random


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b


def subsets(mask, size):
    for tup in combinations(bits(mask), size):
        yield sum(1 << i for i in tup)


def components(rows, adj):
    left = rows
    blocks = []
    while left:
        block = 0
        todo = left & -left
        while todo:
            x = todo & -todo
            block |= x
            todo |= adj[x.bit_length() - 1] & left
            todo &= ~block
        blocks.append(block)
        left ^= block
    return blocks


def entropy_bound(sizes, blocks, long_counts):
    # Compare entropy to sum_i log(size_i) * Pr[long edit on i].
    # Raise both sides after exponentiation to clear all denominators.
    order = prod(sizes)
    assert sum(c.bit_count() for c in blocks) == order
    scale = lcm(*(s - 1 for s in sizes))
    left = order ** (order * scale)
    right = prod(c.bit_count() ** c.bit_count() for c in blocks) ** scale
    right *= prod(s ** (cnt * scale // (s - 1)) for s, cnt in zip(sizes, long_counts))
    assert left <= right


def check_nested(small, big):
    for block in small:
        assert sum((block & parent) == block for parent in big) == 1


def two_axes():
    # A fixed short-pair graph on 64 rows. Membership need not be an equivalence.
    rng = Random(15289)
    axis = [[0] * 64 for _ in range(2)]
    for i, j in combinations(range(64), 2):
        if i // 8 == j // 8 or i % 8 == j % 8:
            side = int(i // 8 == j // 8)
            if rng.randrange(7) < 2:
                axis[side][i] |= 1 << j
                axis[side][j] |= 1 << i
    adj = [a | b for a, b in zip(*axis)]
    full = 255
    parts = (full, *subsets(full, 4))
    boxes = {}
    totals = Counter()
    visited = Counter()
    for a, b in product(parts, repeat=2):
        rows = sum(1 << (8*i+j) for i in bits(a) for j in bits(b))
        blocks = components(rows, adj)
        boxes[a, b] = blocks
        sizes = (a.bit_count(), b.bit_count())
        counts = [sum(sizes[k] - 1 - (rows & axis[k][i]).bit_count()
                      for i in bits(rows)) for k in range(2)]
        entropy_bound(sizes, blocks, counts)
        for k in range(2):
            totals[sizes, k] += counts[k]
            visited[sizes, k] += prod(sizes) * (sizes[k] - 1)
    for key in visited:
        original = ((8, 8), key[1])
        assert totals[key] * visited[original] == totals[original] * visited[key]

    histories = 0
    for a, b in product(parts[1:], repeat=2):
        for parent in (boxes[a, full], boxes[full, b]):
            check_nested(boxes[a, b], parent)
            check_nested(parent, boxes[full, full])
            histories += 1
    print("two axes, boxes, ordered histories", len(boxes), histories)


def two_phases():
    full = (1 << 16) - 1
    # A cycle with two chords. Conditioning on the side of a split
    # induces the row graph on that side.
    adj = [1 << ((i + 1) % 16) | 1 << ((i - 1) % 16) for i in range(16)]
    for i, j in [(2, 9), (5, 14)]:
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    boxes = {}
    for size in (16, 8, 4):
        for a in subsets(full, size):
            blocks = components(a, adj)
            boxes[a] = blocks
            long = sum(size - 1 - (adj[i] & a).bit_count() for i in bits(a))
            entropy_bound([size], blocks, [long])
    histories = Counter()
    for a in subsets(full, 8):
        check_nested(boxes[a], boxes[full])
        for b in subsets(a, 4):
            check_nested(boxes[b], boxes[a])
            histories[b] += 1
    # Each final set has the same number of histories. At a fixed
    # history the possible hidden letters are exactly its last four.
    assert len(histories) == comb(16, 4)
    assert set(histories.values()) == {comb(12, 4)}
    print("two phases, boxes, histories", len(boxes), sum(histories.values()))


def separation():
    for a in range(2, 10):
        # Take hidden letter 0, distinguished other letter 1.
        sides = list(subsets((1 << (2*a)) - 2, a - 1))
        assert len(sides) == comb(2*a - 1, a - 1)
        assert sum((b & 2) == 0 for b in sides) * (2*a - 1) == a * len(sides)
    for m in range(3, 10**6 + 1):
        s = max(3, (m + 15) // 16)
        cap = m - s + 1
        assert s**4 >= m and 15*(m-2) <= 16*cap <= 16*(m-2)
        assert (2*s)**7 >= 5**7 * s
    print("separation up to 18 letters, caps through 1000000")


def star_lists():
    hist = Counter()
    for m in range(3, 7):
        stars = {sum(1 << (e*m + j) for e, j in enumerate(x))
                 for x in product(range(m), repeat=3)}
        # Any three distinct active stars at a high vertex must span
        # all the incident differences. Check all such choices.
        for a, b, c in combinations(stars, 3):
            span = (0, a, b, c, a ^ b, b ^ c, c ^ a, a ^ b ^ c)
            assert len(set(span)) == 8
            count = sum(v in stars for v in span)
            assert count in (3, 4)
            hist[m, count] += 1
    print("stars, (alphabet, capacity) counts", dict(sorted(hist.items())))


if __name__ == "__main__":
    star_lists()
    separation()
    two_axes()
    two_phases()
