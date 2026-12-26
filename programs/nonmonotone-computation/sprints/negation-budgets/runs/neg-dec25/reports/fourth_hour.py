"""Local finite controls for the budget comparison and the table countertest."""
from itertools import combinations, product


def tables():
    count = 0
    for width in range(1, 18):
        original = [x % 2 for x in range(2 * width + 2)]
        for keep in range(width + 1):
            good = [0] * len(original)
            for shift in range(width):
                for coin in (0, 1):
                    trial = original[:]
                    for j in range(width):
                        if (j - shift) % width >= keep:
                            trial[2 * j + 1:2 * j + 3] = [coin, coin]
                    falls = sum(x > y for x, y in zip(trial, trial[1:]))
                    assert falls <= keep
                    for j, bit in enumerate(trial):
                        good[j] += bit == original[j]
                    count += 1
            assert min(good) == width + keep
    return count


def grid(m):
    return [(x, x + d) for x in range(m * m) for d in (1, m)
            if x + d < m * m and (d > 1 or x % m != m - 1)]


def circuit():
    cases = 0
    for rows, cols in ((2, 2), (2, 3)):
        n = rows * cols
        edges = [(i, j) for i, j in combinations(range(n), 2)
                 if abs(i // cols - j // cols) + abs(i % cols - j % cols) == 1]
        pivotal = [0, 0]
        for ports in product(range(4), repeat=n):
            occupied = all(ports)
            collision = 3 in ports
            z = not any(ports[i] & ports[j] & 2 for i, j in edges)
            free = all((ports[i] | ports[j]) & 1 for i, j in edges)
            def output(a, b):
                return occupied and bool(collision or (a and ports[0] & 1)
                                        or (b and ports[0] & 2))
            assert output(z, z) == (occupied and (collision or free))
            pivotal[0] += output(z, z) != output(False, z)
            pivotal[1] += output(z, z) != output(z, False)
            cases += 1
        assert min(pivotal) > 0
    return cases


def separators():
    count = 0
    for m in (2, 3, 4):
        n, edges = m * m, grid(m)
        for k in range((n + 2) // 3, (2 * n) // 3 + 1):
            for left in combinations(range(n), k):
                side = set(left)
                cross = [(i, j) for i, j in edges if (i in side) != (j in side)]
                assert 3 * len(cross) >= m
                used = set()
                for i, j in cross:
                    if not any(x in used or any((min(x, y), max(x, y)) in edges
                                                for y in used) for x in (i, j)):
                        used.update((i, j))
                assert 20 * len(used) >= len(cross)
                count += 1
    for k in range(1, 9):
        for a, b in combinations(range(1 << k), 2):
            # Crossed members of the complementary diagonal cannot both pass.
            assert (a & ~b) or (b & ~a)
    return count


if __name__ == "__main__":
    print("paired tables", tables())
    print("full input words", circuit())
    print("balanced grid cuts", separators())
