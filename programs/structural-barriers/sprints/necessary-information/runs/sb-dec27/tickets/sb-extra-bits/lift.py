"""Replay ternary integer rounding, digit costs and the exact (9,4,6) control."""
from functools import cache
from itertools import product


def words(d):
    return product(range(3), repeat=d)


def hits(x, y):
    return all(a != b for a, b in zip(x, y))


@cache
def copies(x, w):
    if not x:
        return w
    half = copies(x[1:], w // 2)
    return copies(x[1:], w) - half if x[0] == 0 else half


def rounding():
    cases = 0
    for j in range(6):
        points = list(words(j))
        sides = [[x for x in points if hits(x, y)] for y in points]
        for w in range(4**j // 3, 4**j // 3 + 2**j + 3):
            c = {x: copies(x, w) for x in points}
            assert min(c.values()) >= 0
            assert all(3 * abs(2**j * z - w) <= 4**j - 1 for z in c.values())
            for y, side in zip(points, sides):
                granularity = 2**y.count(0)
                assert sum(c[x] for x in side) == w - w % granularity
            assert 2**j * sum(c.values()) + 4**j >= 3**j * (w + 1)
            cases += 1
    return cases


def digits():
    cases = 0
    for d in range(16):
        n = 2**d
        powers = [3**j * 2**(d - j) for j in range(d + 1)]
        assert sum(powers[1:]) <= n**2
        assert sum((2*j - 1)*powers[j] + n * 2**j for j in range(1, d+1)) <= 7*n**2
        for m in range(n**2, n**2 + n):
            z = m
            chosen = []
            for j in range(d, 0, -1):
                if z // 2**(d-j) % 2:
                    z -= powers[j]
                    chosen.append(j)
                assert z >= 0 and z % 2**(d-j+1) == 0
            assert z % n == 0 and z + sum(powers[j] for j in chosen) == m
            cases += 1
    return cases


def control():
    # Graph rows as integer masks, bit zero first. Enumerate its actual boxes.
    rows = [94, 73, 25, 7, 37, 16, 131, 64]
    assert all(z.bit_count() % 2 and not z >> i & 1 for i, z in enumerate(rows))
    assert all((z >> j) % 2 == (v >> i) % 2
               for i, z in enumerate(rows) for j, v in enumerate(rows))
    centers = []
    for x in range(256):
        y = tuple(((x >> i) & 1) + 2*((row & x).bit_count() % 2)
                  for i, row in enumerate(rows))
        if 0 not in y:
            centers.append(tuple(z - 1 for z in y))
    assert len(centers) == 51 <= 2**6
    # Binary tensor of the three nonzero columns of height two.
    cols = [sum(((a >> i & 1) & (b >> j & 1)) << (2*i+j)
                for i, j in product(range(2), repeat=2))
            for a, b in product(range(1, 4), repeat=2)]
    sides = {y: tuple(i for i, x in enumerate(words(2)) if hits(x, y))
             for y in words(2)}
    for side in sides.values():
        assert len(side) == 4
        assert len({tuple((r & cols[i]).bit_count() % 2 for i in side)
                    for r in range(16)}) == 16
    boxes = [tuple(sides[y[i:i+2]] for i in range(0, 8, 2)) for y in centers]
    covered = {x for box in boxes for x in product(*box)}
    assert len(covered) == 9**4
    assert 2**6 * 3**4 < len(covered) and 3**4 > 2**6
    return len(centers), len(covered), len(sides)


if __name__ == "__main__":
    print("rounding cases", rounding(), "digit residues", digits())
    print("labels, covered words, decoded sides", control())
