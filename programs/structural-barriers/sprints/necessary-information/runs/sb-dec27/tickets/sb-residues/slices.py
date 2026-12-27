"""Replays of the crossing argument and the small normalized-width covers."""

from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction as F


def check_cover(m, omitted):
    """Each entry gives the set of label masks omitted in one coordinate."""
    full = (1 << m) - 1
    reach = {0}
    for col in omitted:
        reach = {taken | bits for taken in reach for bits in col}
        assert full not in reach
    return len(reach)


def orbit():
    columns = []
    for jump in (1, 2, 7):
        columns.append([sum(1 << i for i in range(15) if (x - jump * i) % 15 >= 7)
                        for x in range(15)])
    assert all(sum(bool(b & 1 << i) for b in col) == 8
               for col in columns for i in range(15))
    return check_cover(15, columns)


def path():
    columns = [[], [], [], [], []]
    words = []
    for word in product(range(2), repeat=5):
        if not any(a and b for a, b in zip(word, word[1:])):
            s = (0, *word, 0)
            words.append(tuple(0 if x else 2 - (s[i] ^ s[i + 2]) for i, x in enumerate(word)))
    assert len(words) == 13
    for j in range(5):
        columns[j] = [sum(1 << i for i, word in enumerate(words) if word[j] == x)
                      for x in range(3)]
    return check_cover(13, columns)


def grouped(t, sizes, missing):
    edges = []
    start = 0
    for n in sizes:
        edges.extend(combinations(range(start, start+n), missing))
        start += n
    col = [sum(1 << j for j, edge in enumerate(edges) if i in edge) for i in range(start)]
    reach = check_cover(len(edges), [col] * t)
    return len(edges), F(start - missing, start), reach


def compatible(p, q):
    # Each tuple gives the matched endpoint adjacent to each of four outsiders.
    return not any(a ^ b == 1 and i != j
                   for i, a in enumerate(p) for j, b in enumerate(q))


def extra_possible(cross, color, hidden):
    # Could an endpoint unused by this color have any further crossing edge?
    return any(all(all(x ^ a != 1 or i == j for j, a in enumerate(p))
                   for k, p in enumerate(cross) if k != color)
               for x in hidden for i in range(4))


def can_extend(cross, color, hidden):
    # Use the forced internal edge, one crossing from each other unused
    # color, and one retained edge of the original matching.
    p, q = [c for k, c in enumerate(cross) if k != color]
    return any(i != j and len({a, b, *hidden, x, x+1}) == 6
               for i, a in enumerate(p) for j, b in enumerate(q) for x in (0, 2, 4))


def crossings():
    # By permuting matched pairs, their ends, and outsiders, the first
    # matching of four crosses has shape (2,2,0) or (2,1,1).
    cases = Counter()
    for p in [(0, 1, 2, 3), (0, 1, 2, 4)]:
        remaining = [q for q in permutations(range(6), 4) if compatible(p, q)]
        for q, w in product(remaining, repeat=2):
            if not compatible(q, w):
                continue
            cross = (p, q, w)
            double = sum(sum(x in c and x + 1 in c for c in cross) == 2
                         for x in (0, 2, 4))
            cases[double] += 1
            for color, c in enumerate(cross):
                hidden = set(range(6)) - set(c)
                if not extra_possible(cross, color, hidden) and can_extend(cross, color, hidden):
                    break
            else:
                raise AssertionError(cross)
    return cases


if __name__ == "__main__":
    print("residual crossing shapes by number of doubles", crossings())
    print("three-torus and five-vertex path, reachable omission unions", orbit(), path())
    for t, groups, r in [(4, [3, 3, 2], 2), (6, [3, 3, 3, 2], 2),
                         (7, [4] * 4, 3), (8, [4, 3, 3, 3], 2),
                         (9, [3] * 5, 2), (10, [3] * 5 + [2], 2)]:
        m, width, reach = grouped(t, groups, r)
        print(f"t={t}, labels={m}, width={width}, unions={reach}")
