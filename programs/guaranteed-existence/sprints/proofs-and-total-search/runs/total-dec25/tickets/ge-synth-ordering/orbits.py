"""Compare the relabeled 52-unit partition to Zhang MS §5.2 exactly."""
from collections import Counter
from itertools import permutations
from math import factorial

from chunks import expansion

PERMS = list(permutations(range(1, 7)))
DEN = factorial(6)


def images(edges):
    return [frozenset((p[u-1], p[v-1]) for u, v in edges) for p in PERMS]


def compare():
    # The generators use labels 0,...,5. In the thesis they are 1,...,6.
    average = Counter()
    for c, edges in expansion([4, 1, 1]):
        assert c == 1
        average.update(images([(u+1, v+1) for u, v in edges]))
    triangle = [(1, 2), (2, 3), (3, 1)]
    full = [(1, v) for v in range(2, 7)]
    cases = [
        (triangle + [(1, 4)], 1, 45),
        (triangle + [(1, 4), (1, 5), (1, 6)], 1, 15),
        (triangle + [(1, 4), (2, 5), (2, 6)], 1, 45),
        (triangle + [(1, 4), (1, 5), (2, 4), (2, 6)], 1, 90),
        (triangle + [(1, 4), (1, 5), (1, 6), (2, 4), (2, 5)], 1, 45),
        (full, 2, 3),
        (full + [(2, 3), (2, 4), (2, 5)], 1, 15)]
    output = Counter()
    for edges, num, den in cases:
        orbit = set(images(edges))
        assert orbit.isdisjoint(output)
        assert DEN % den == 0
        output.update({word: DEN*num//den for word in orbit})
        print(len(orbit), num, den, len(orbit)*num//den)
    assert output == average and sum(average.values()) == 52*DEN
    assert sum(v for edges, v in output.items()
               if all(sum(i == u for i, _ in edges) < 5 for u in range(1, 7))) == 40*DEN
    print(len(output), "distinct columns verified at scale", DEN)


if __name__ == "__main__":
    compare()
