"""An optimal-width layout with a persistent extra bit, and its local repair."""

from itertools import combinations, product

leaves = (3, 4, 5, 6)  # a+b, c, c+a, c+b in a three-dimensional binary space
pairs = tuple(combinations(range(4), 2))
blocks = dict(zip(product(range(2), repeat=3), pairs + pairs[:2]))


def other(pair):
    return tuple(i for i in range(4) if i not in pair)


def independent(axis, pair):
    a, b = (leaves[i] for i in pair)
    return axis not in (0, a, b, a ^ b)


def direction(pair):
    # Give the two outside leaves a direction different from their sum.
    if 0 in pair:
        return 3 ^ direction(other(pair))
    i, j = pair
    return 2 if leaves[i] ^ leaves[j] == 1 else 1


def layout(d, repair):
    a = tuple(range(d))
    b = tuple(range(d, 2 * d))
    for block, pair in blocks.items():
        swap = repair and direction(pair) == 2
        first = a[:-1] + (b[-1] if swap else a[-1],)
        second = b[:-1] + (a[-1] if swap else b[-1],)
        for core, edge in ((first, pair), (second, other(pair))):
            yield (core + tuple(2 * d + i for i in edge),) + tuple(
                tuple(range(j * (d + 2), (j + 1) * (d + 2))) for j in block
            )


def check(d, repair):
    h, k = 2 * d + 4, d + 2
    boxes = list(layout(d, repair))
    assert len(boxes) == 16 and all(len(set(e)) == k for box in boxes for e in box)
    total = sum(len(set(product(*box))) for box in boxes)
    assert len(set().union(*(set(product(*box)) for box in boxes))) == total == h**4
    core = [1 << (3 + j) for j in range(d - 1)]
    if repair:
        masks = core + [1] + core + [2] + list(leaves)
    else:
        masks = (core + [1 << k]) * 2 + [1, 2, 4, 7]
    rows = [tuple((i & mask).bit_count() % 2 for mask in masks)
            for i in range(1 << (k + int(not repair)))]
    for first, *rest in boxes:
        assert len({tuple(row[j] for j in first) for row in rows}) == 1 << k
        assert all(len({i % k for i in e}) == k for e in rest)
    return total


if __name__ == "__main__":
    for pair in pairs:
        assert independent(direction(pair), pair)
        assert independent(3 ^ direction(pair), other(pair))
    print("directions", [direction(e) for e in pairs])
    print("supplier words across both layouts",
          sum(check(d, repair) for d in range(1, 8) for repair in (False, True)))
