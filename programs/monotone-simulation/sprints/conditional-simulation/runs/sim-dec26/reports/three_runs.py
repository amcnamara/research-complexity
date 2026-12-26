"""Exhaust the rank accounting on small ordered keys and ternary sum tests."""

from itertools import product


def falls(rows):
    labels = [bit for _, bit in sorted(set(rows))]
    return sum(a > b for a, b in zip(labels, labels[1:]))


def restriction():
    # Each child is the first of two coordinates. The other can affect order.
    from random import Random
    rng = Random(7865)
    counts = [0, 0, 0]
    words = range(4)
    for _ in range(2400):
        terms = [rng.randrange(1, 64) for _ in range(10)]
        rows = {}
        for x, g, y in product(words, repeat=3):
            packed = 16*x + 4*g + y
            addr = sum((packed & t) == t for t in terms)
            rows[x, g, y] = (addr, int((x >> 1) + (g >> 1) + (y >> 1) >= 2))
        keys = sorted(set(rows.values()))
        rank = {w: falls(keys[:keys.index(row)+1]) for w, row in rows.items()}
        graph = [(0, i, 3) for i in words]
        gy = min((2, 3), key=lambda i: rank[0, i, 3])
        gn = max((0, 1), key=lambda i: rank[0, i, 3])
        p, z = rank[0, gy, 3], rank[0, gn, 3]
        counts[(p > z) - (p < z) + 1] += 1
        left = [(i, gn, 3) for i in words]
        right = [(0, gy, i) for i in words]
        if p > z:
            selected = min((2, 3), key=lambda i: rank[i, gn, 3])
            right = [(selected, gn, i) for i in words]
        assert sum(falls(rows[a] for a in face) for face in (left, graph, right)) <= falls(keys)
    return counts


def probe(data, target, labels, width, junk):
    if not data:
        return int(target < 0 or (target == 0 and sum(labels) >= 2))
    head, *tail = data
    prefix = 0
    for i in reversed(range(width)):
        trial = prefix + (1 << i)
        bit = int(head >= trial)
        other = probe(tail, target-trial, (), width, junk) if labels else int(sum(tail) > target-trial)
        if bit == other:
            return int(bit + other + junk >= 2)
        prefix += bit << i
    assert prefix == head
    return probe(tail, target-prefix, labels, width, junk)


def replay():
    count = 0
    for ranks, labels, cutoff, junk in product(product(range(4), repeat=3),
                                                product(range(2), repeat=3),
                                                range(-1, 11), range(2)):
        expected = sum(ranks) > cutoff or (sum(ranks) == cutoff and sum(labels) >= 2)
        assert probe(ranks, cutoff, labels, 2, junk) == expected
        count += 1
    return count


if __name__ == "__main__":
    print(restriction(), replay())
