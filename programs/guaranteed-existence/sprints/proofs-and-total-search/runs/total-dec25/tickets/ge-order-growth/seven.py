"""A small exact control for cancellation on every comparison touching a cycle."""

from collections import Counter
from itertools import combinations, permutations
from math import factorial

# A one bit means the earlier endpoint of the pair wins in lexicographic pair order.
WEIGHTS = {
    33: -41, 34: 31, 35: 17, 36: -30, 37: -20, 38: -19, 39: 7,
    40: -2, 41: -41, 42: 36, 44: -17, 45: -3, 46: -3, 47: 49,
    48: -2, 50: 2, 51: -17, 52: -2, 53: 8, 54: 9, 57: 7,
    58: -7, 60: 2, 161: 36, 163: 22, 169: 17, 171: -4, 185: -7,
    289: 24, 290: -18, 291: -24, 292: 18, 294: -18, 296: -18,
    298: 4, 300: 23, 301: 3, 303: -49, 306: -2, 308: 2, 310: 12,
    316: -8, 355: 20, 545: -1, 546: 2, 547: 5, 550: -5, 551: -4,
    552: -2, 554: 5, 558: -3, 563: 5, 564: -5, 565: -5, 566: 5,
    572: 4, 609: 3, 621: -1, 1072: 1,
}


def check():
    vertices = range(7)
    patterns = Counter()
    assert len(WEIGHTS) == 59 and sum(WEIGHTS.values()) == 1
    count = 0
    for mask, weight in WEIGHTS.items():
        beats = [[False]*7 for _ in vertices]
        for i, (a, b) in enumerate(combinations(vertices, 2)):
            beats[a][b] = bool(mask >> i & 1)
            beats[b][a] = not beats[a][b]
        assert all(sum(row) < 6 for row in beats)
        # Map every labeled position to its template vertex. No quotienting.
        for order in permutations(vertices):
            count += 1
            a, b, c = order[:3]
            if beats[a][b] and beats[b][c] and beats[c][a]:
                key = sum(beats[x][y] << (3*i+j)
                          for i, x in enumerate(order[3:])
                          for j, y in enumerate(order[:3]))
                patterns[key] += weight
    assert count == len(WEIGHTS) * factorial(7)
    assert all(patterns[key] == 0 for key in range(2**12))
    print("templates, relabelings, patterns seen, variation bound")
    print(len(WEIGHTS), count, len(patterns), sum(map(abs, WEIGHTS.values())))


if __name__ == '__main__':
    check()
