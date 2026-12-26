"""Small finite checks for the shared control array. No hardness assumed."""

from collections import Counter, defaultdict
from itertools import product


def squared(x, y):
    return sum((a - b) ** 2 for a, b in zip(x, y, strict=True))


def pack(bits, mask):
    # Fixed binary tree, right child shifted by the occupied length of the left.
    # An active zero bit still contributes one to the count.
    if len(mask) == 1:
        return int(mask[0]), bits[0] * mask[0]
    half = len(mask) // 2
    a, x = pack(bits[:half], mask[:half])
    b, y = pack(bits[half:], mask[half:])
    return a + b, x | (y << a)


def numeral(x, p):
    out = 0
    for digit in x:
        out = p * out + digit
    return out


def reflect(mask, offset):
    # Least significant input bit denotes position D-1 in the left mask.
    D = len(mask)
    store = numeral(mask, 2)
    keep = (1 << (2 * D - 1)) - 1
    for i in range((2 * D - 2).bit_length()):
        if (offset >> i) & 1:
            store = (store << (1 << i)) & keep
    return tuple(y for y in range(D) if store >> (D - 1 + y) & 1)


def array_checks():
    rows = 0
    for D in range(1, 8):
        for mask in product(range(2), repeat=D):
            positions = [i for i, b in enumerate(mask) if b]
            for offset in range(2 * D - 1):
                expected = sorted(offset - i for i in positions if 0 <= offset - i < D)
                assert reflect(mask, offset) == tuple(expected)
            for bits in product(range(2), repeat=D):
                word = sum(bits[j] << i for i, j in enumerate(positions))
                assert pack(bits, mask) == (len(positions), word)
                rows += 1
    return rows


def grid_checks(p, weights):
    d = len(weights)
    positions = list(product(range(p), repeat=d))
    D = len(positions)
    # The small grids test the geometry, not the asymptotic concentration bound.
    lo = (d * (p**2 - 1) + 5) // 6 - d
    hi = lo + 2 * d
    colors = [sum(a * b for a, b in zip(x, weights, strict=True)) for x in positions]
    assert max(colors) < 12**d
    pairs = defaultdict(list)
    for i, x in enumerate(positions):
        for j, y in enumerate(positions):
            dist = squared(x, y)
            if i != j and colors[i] == colors[j]:
                assert dist > 2 * d
            if lo <= dist <= hi:
                center = tuple(a + b for a, b in zip(x, y, strict=True))
                pairs[center, colors[i]].append((i, j))
    by_color = defaultdict(list)
    for i, c in enumerate(colors):
        by_color[c].append(i)
    stats = Counter()
    for (s, c), block in pairs.items():
        # Recompute membership from the descriptor on the left alone.
        selected = []
        for i in by_color[c]:
            x = positions[i]
            y = tuple(a - b for a, b in zip(s, x, strict=True))
            if min(y) >= 0 and max(y) < p and lo <= squared(x, y) <= hi:
                selected.append(i)
        assert selected == [i for i, _ in block]
        for i, _ in block:
            for ii, j in block:
                if i != ii:
                    assert squared(positions[i], positions[j]) < lo
                    stats["cross pairs"] += 1
        # Check each complete or partial chunk of the two smallest useful sizes.
        for m in (2, 3):
            for start in range(0, len(block), m):
                left = selected[start:start + m]
                if len(left) != m:
                    stats["rejected tails"] += 1
                    continue
                mask = [0] * D
                for i in left:
                    mask[i] = 1
                right = reflect(mask, numeral(s, p))
                assert list(zip(left, reversed(right), strict=True)) == block[start:start + m]
                stats["complete chunks"] += 1
                if start:
                    stats["later chunks"] += 1
    return stats


if __name__ == "__main__":
    print("Compactions:", array_checks())
    stats = grid_checks(6, (1, 2)) + grid_checks(5, (1, 3, 9, 27))
    assert stats["later chunks"] and stats["rejected tails"] and stats["cross pairs"]
    print(dict(stats))
