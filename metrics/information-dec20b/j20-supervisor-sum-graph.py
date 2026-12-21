"""Check retained register independence on the graph by exact counts."""
from collections import Counter
from itertools import combinations, product


def check(t):
    n = 1 << t
    pairs = list(combinations(range(6), 2))
    counts = {pair: Counter() for pair in pairs}
    for x, y in product(range(n), repeat=2):
        words = [x, y] + [x + j * y for j in range(1, 5)]
        assert max(words) < 8 * n
        high = [(w % n) >> 2 for w in words]
        for i, j in pairs:
            counts[i, j][high[i], high[j]] += 1
    for table in counts.values():
        assert len(table) == (n // 4) ** 2 and set(table.values()) == {16}
    return n * n


if __name__ == "__main__":
    print(sum(check(t) for t in range(3, 9)), "input pairs")
