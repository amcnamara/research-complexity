"""Print the unique-fiber family. No scores or colors are inputs.

Read signed generators downwards. A positive letter takes the right strand
over the left. The probes use signed top down-meridian indices (not slots).
"""

import argparse
from itertools import combinations
import json
import sys


def ordinary(n):
    """Left-to-right word, including the cancelling last shuffle."""
    if type(n) is not int or n < 0:
        raise ValueError("expected a nonnegative integer")
    word = []
    for q in range(2, n+2):
        word.extend([-(q+1)]*4 + [q]*6 + [q+1]*5 + [-q]*6)
        word.extend([q+1, q])
    for q in reversed(range(2, n+2)):
        word.extend([-q, -(q+1)])
    word.extend([1, 2]*5)
    return word


def source(n):
    b = n + 3
    letters = []
    for a in ordinary(n):
        odd = 2*abs(a) - 1
        letters.extend([-odd, 2*a, odd])
    caps = [[2*j-1, 2*j] for j in range(1, b+1)]
    return dict(strands=2*b, start_down=1, right_over_positive=True,
                top_caps=caps, bottom_caps=caps, top_directions=[1, -1]*b,
                bottom_directions=[1, -1]*b, slope=[1, 15], crossings=letters)


def probes(n):
    for i in range(1, n+1):
        yield dict(indices=[i], word=[3+i, -3])
    for i, j in combinations(range(1, n+1), 2):
        yield dict(indices=[i, j], word=[3+i, -3-j])


def manifold(n):
    """The three added rows and every old crossing expanded literally."""
    if type(n) is not int or n < 0:
        raise ValueError("expected a nonnegative integer")
    data = source(n)
    old = data["crossings"]
    even = range(2, data["strands"], 2)
    odd = range(1, data["strands"]-1, 2)
    letters, cuts = [], [0]

    def put(index, exponent):
        sign = 1 if index % 2 == 0 else -1
        count = 60 if exponent == 0 else (1 if sign == exponent else 59)
        letters.extend([index * sign] * count)
        cuts.append(len(letters))

    for row in (even, odd):
        for j in row:
            put(j, 0)
    for a in old:
        put(abs(a), 1 if a > 0 else -1)
    for j in even:
        put(j, 0)
    return dict(data, crossings=letters, slot_cuts=cuts,
                source_start=len(even)+len(odd), source_count=len(old))


def marked(n):
    return dict(manifold(n), n=n, top_down_slots=list(range(1, 2*(n+3), 2)),
                probes=list(probes(n)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    args = parser.parse_args()
    json.dump(marked(args.n), sys.stdout, separators=(",", ":"))
    print()
