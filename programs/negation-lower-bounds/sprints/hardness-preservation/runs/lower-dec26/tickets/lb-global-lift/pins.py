"""Test permission gates and counts of omissions after forced clearings."""
from itertools import combinations, product
from math import comb


def permissions(rows, cols):
    cells = tuple(product(range(rows), range(cols)))
    counts = [0, 0]
    for live_mask in range(1 << len(cells)):
        live = {c for i, c in enumerate(cells) if live_mask >> i & 1}
        other = [c for c in cells if c not in live]
        for bits in product(range(2), repeat=len(other)):
            hits = {c for c, b in zip(other, bits) if b}
            possible = any(all((i, j) in live | hits for j in range(cols))
                           for i in range(rows))
            for i in range(rows):
                if all((i, j) in live or (i, j) in hits for j in range(cols)):
                    assert possible
                    counts[0] += 1
            for j in range(cols):
                if all((i, j) not in hits for i in range(rows)):
                    if possible:
                        assert any((i, j) in live for i in range(rows))
                    counts[1] += 1
    return counts


def forced(n):
    total = 0
    for labels in product(range(3), repeat=n):
        # All n positions present. A position can be a pinned gain,
        # a candidate unpinned gain, or required to be kept.
        pin, allowed, keep = [{i for i, j in enumerate(labels) if j == k}
                              for k in range(3)]
        for d in range(len(pin), n+1):
            cards = 0
            for z in combinations(range(n), n-d):
                if pin.intersection(z) or not keep.issubset(z):
                    continue
                removed = set(range(n)) - set(z) - pin
                assert removed <= allowed and len(removed) + len(pin) == d
                cards += 1
            assert cards == comb(len(allowed), d-len(pin))
            total += 1
    return total


if __name__ == "__main__":
    print("left and right duties:", permissions(3, 3))
    print("pin patterns with surplus:", sum(forced(i) for i in range(1, 9)))
