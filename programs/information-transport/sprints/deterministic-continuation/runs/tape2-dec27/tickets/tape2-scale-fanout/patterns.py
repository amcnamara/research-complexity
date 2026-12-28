"""Small checks of block interference and subcube membership counts."""
from itertools import combinations, product
from functools import lru_cache


def interference():
    # Index bits give which of a,b to release from their low clamps.
    def value(row, releases):
        a, b, y, p, q = row
        return ((a & releases[0]) | (y & p)) & ((b & releases[1]) | (y & q))

    rows = list(product(range(2), repeat=5))
    full = (1, 1)
    for a, y in product(range(2), repeat=2):
        assert value((a, 1, y, 1, 0), full) == a | y
        assert value((a, 0, y, 0, 1), full) == a & y
    kept = set()
    for choice in product(range(2), repeat=2):
        supported = all(not value(w, choice) for w in rows if not w[2])
        assert supported == (choice != full)
        markers = (value((1, 1, 1, 0, 1), choice), value((1, 1, 1, 1, 0), choice))
        assert markers == choice
        if supported:
            kept.add(tuple(value(w, choice) for w in rows if w[2]))
    assert len(kept) == 3
    print('five-gate control, supported tables', len(kept))


@lru_cache(maxsize=None)
def maximal_independent(neighbors, width):
    # Small bipartite incidence graphs. For each choice of the left side,
    # maximality forces all possible right vertices and conversely.
    total = 0
    for left in range(1 << len(neighbors)):
        right = (1 << width) - 1
        for i, mask in enumerate(neighbors):
            if (left >> i) & 1:
                right &= ~mask
        if all(bool((left >> i) & 1) == (mask & right == 0)
               for i, mask in enumerate(neighbors)):
            total += 1
    return total


def check(boxes, width):
    # A box is a pair of bit masks (fixed positions, required ones).
    signatures = {frozenset(i for i, (m, v) in enumerate(boxes) if x & m == v)
                  for x in range(1 << width)}
    rows = range(len(boxes))
    conflicts = []
    for m, v in boxes:
        conflicts.append({i for i, (n, w) in enumerate(boxes) if m & n & (v ^ w)})
    caps = []
    for size in range(len(boxes)+1):
        for subset in combinations(rows, size):
            q = frozenset(subset)
            if any((i in q) == bool(conflicts[i] & q) for i in rows):
                continue  # an internal conflict or a possible extension
            assert q in signatures
            inc = tuple(sorted(boxes[i][0] for i in q))
            cap = maximal_independent(inc, width)
            assert cap == len({s & q for s in signatures})
            caps.append(cap)
    assert max(len(caps), max(caps)) <= len(signatures) <= sum(caps)
    return len(signatures)


def families():
    for width, limit in [(2, 9), (3, 4)]:
        boxes = [(m, v) for m in range(1 << width) for v in range(1 << width)
                 if v & m == v]
        count = 0
        for size in range(limit+1):
            for subset in combinations(boxes, size):
                check(subset, width)
                count += 1
        print('width', width, 'families', count)
    for width in range(2, 9):
        full = (1 << width) - 1
        # One disjoint exceptional box per coordinate.
        assert check([(full, full ^ (1 << i)) for i in range(width)], width) == width+1
        # All boxes compatible, one different required bit apiece.
        assert check([(1 << i, 0) for i in range(width)], width) == 2**width
    # Independent choices of one of four labels on each of three blocks.
    labels = [(3 << (2*j), v << (2*j)) for j in range(3) for v in range(4)]
    assert check(labels, 6) == 4**3
    print('disjoint, compatible and block examples passed')


if __name__ == '__main__':
    interference()
    families()
