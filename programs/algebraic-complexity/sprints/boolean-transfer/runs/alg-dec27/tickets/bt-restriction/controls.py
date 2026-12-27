"""Local incidence, coordinate and transition checks. No input masks."""

from collections import Counter
from itertools import product


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def edge(x, y):
    assert sum(abs(i - j) for i, j in zip(x, y)) == 1
    return tuple(sorted((x, y)))


steps = ((-1, 0), (0, 1), (1, 0), (0, -1))


def placement(n):
    m = n // 3
    occupied = []
    edges = []
    for i, j in product(range(m), repeat=2):
        center = (3 * i + 1, 3 * j + 1)
        occupied.append(center)
        for index, delta in enumerate(steps):
            relay = add(center, delta)
            leaf = add(relay, steps[(index + 1) % 4])
            occupied.extend((relay, leaf))
            edges.extend((edge(center, relay), edge(relay, leaf)))
            if (index == 1 and j + 1 < m) or (index == 2 and i + 1 < m):
                edges.append(edge(relay, add(relay, delta)))
    assert len(occupied) == len(set(occupied)) == 9 * m * m
    assert set(occupied) == set(product(range(3 * m), repeat=2))
    assert set(occupied) <= set(product(range(n), repeat=2))
    assert len(edges) == len(set(edges)) == 8 * m * m + 2 * m * (m - 1)
    assert all(x in occupied and y in occupied for x, y in edges)


def perimeter(n):
    # Longer-side alternative, one outgoing mid-edge relay per corner.
    m = n // 3
    corner = {}
    successor = {}
    for i, j in product(range(m), repeat=2):
        square = [(2*i + a, 2*j + b) for a, b in ((0, 0), (0, 1), (1, 1), (1, 0))]
        for src, dst in zip(square, square[1:] + square[:1]):
            corner[src] = (3*i + 2*(src[0] % 2), 3*j + 2*(src[1] % 2))
            successor[src] = dst
    assert len(corner) == len(successor) == 4*m*m
    assert set(successor.values()) == set(corner)
    middle = set()
    logical_edges = 0
    for src, a in corner.items():
        for direction in ((0, 1), (1, 0)):
            dst = add(src, direction)
            if dst not in corner:
                continue
            b = corner[dst]
            logical_edges += 1
            if successor[src] == dst or successor[dst] == src:
                mid = add(a, direction)
                assert mid not in middle and add(mid, direction) == b
                middle.add(mid)
            else:
                assert add(a, direction) == b
    assert logical_edges == 4*m*(2*m - 1)
    assert len(middle) == len(corner)
    assert middle.isdisjoint(corner.values())


def spans(n):
    m = n // 3
    main = [3*i + 1 for i in range(m)]
    wide = [3*(i//2) + 2*(i % 2) for i in range(2*m)]
    # Both axes use the same increasing coordinate lists.
    count = 0
    for lo in range(n):
        for hi in range(lo, n):
            b = hi - lo
            for axis, bound in ((main, b // 3), (wide, (2*b + 1) // 3)):
                live = [i for i, coord in enumerate(axis) if lo <= coord <= hi]
                if live:
                    assert live[-1] - live[0] <= bound
                count += 1
    return count


def tag_tuple(labels):
    # A tag also depends on other labels at the center.
    return tuple(2 * labels[i] + (labels[(i+1) % 4] ^ labels[(i+2) % 4])
                 for i in range(4))


def local_rows():
    # All 3 by 3 logical positions. Two symbols, two tags and two leaf
    # values. Different tags deliberately use the same leaf value.
    count = tested = 0
    for v in product(range(3), repeat=2):
        present = [all(0 <= i < 3 for i in add(v, d)) for d in steps]
        alphabets = [range(2) if exists else range(1) for exists in present]
        words = list(product(*alphabets))
        centers = {tag_tuple(word): word for word in words}
        assert len(centers) == len(words)
        relays = [{(x, 2 * x + t, x ^ (i % 2))
                   for x in alphabet for t in range(2)}
                  for i, alphabet in enumerate(alphabets)]
        leaves = [{y for _, _, y in table} for table in relays]
        for word in words:
            lifts = []
            for row, name in centers.items():
                for colors in product(range(2), repeat=4):
                    tested += 1
                    if all((word[i], row[i], colors[i]) in relays[i]
                           and colors[i] in leaves[i] for i in range(4)):
                        lifts.append(name)
            assert lifts == [word]
            count += 1
    assert count == 4 * 4 + 4 * 8 + 16
    print("external tuples, local combinations, unique lifts =", count, tested, count)

    # Negative control. Admitting two good leaf values for one input
    # creates two copies of the same formal variable in the sum.
    relay = {(0, 0, 0), (0, 0, 1)}
    assert sum((0, 0, y) in relay for y in (0, 1)) == 2


def linear_action(w):
    def image(x, rows):
        result = 0
        for i in range(w):
            if x & (1 << i):
                result ^= rows[i]
        return result

    size = 1 << w
    counts = Counter()
    for rows in product(range(size), repeat=w):
        outputs = [image(x, rows) for x in range(size)]
        if len(set(outputs)) == size:
            counts.update((x, outputs[x]) for x in range(1, size))
    assert len(counts) == (size - 1)**2
    assert set(counts.values()) == {2: {2}, 3: {24}}[w]
    print("width, prescribed pairs, matrices per pair =",
          w, len(counts), counts[1, 1])


if __name__ == "__main__":
    for side in range(6, 31, 2):
        placement(side)
        perimeter(side)
    print("both layouts passed on 13 even squares")
    print("band checks =", sum(spans(n) for n in range(6, 31, 2)))
    local_rows()
    for width in (2, 3):
        linear_action(width)
