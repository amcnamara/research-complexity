"""Print the based plat of source.md. All words are literal signed, one-based lists.

Top generators d_j are at odd ports 2j-1. The summand alphabet in order is
m, a_1, b_1, a_2, b_2, ... . Each dictionary lists the words for its target
generators in the source alphabet. No group or coloring is supplied to print.
"""

import argparse
from itertools import combinations
import json
import sys


def reverse_word(word):
    return [-j for j in reversed(word)]


def based(path, word):
    return path + word + reverse_word(path)


def source(n, *, include_probes=True):
    """Construct for unary size n, independent of weights, targets and actions."""
    if n < 1:
        raise ValueError("n must be positive")
    k = n + 1
    width = 2 * k + 1
    caps = [[2 * j - 1, 2 * j] for j in range(1, width + 1)]
    letters = []
    paths, local, probes = [], [], []
    to_summands, to_top = [[1]], [[1]]
    h, H = [], []
    products = []
    for i in range(1, k + 1):
        for j in [2 * i - 1, 2 * i] * 5:
            letters.extend([-(2 * j - 1), 2 * j, 2 * j - 1])

        p = [2 * i - 1, 2 * i, 2 * i + 1]
        products.append(p)
        paths.append({"loops": h, "front_port": 4 * i - 3})
        local.append(based(h, p * 5) + [-1] * 15)
        b_word = based(h, p)
        to_summands.extend([b_word * 2 + [-1], b_word])
        h = h + reverse_word(p)

        # In the other alphabet, slot 2i+1 is b_i. The preceding z supplies x.
        b = 2 * i + 1
        to_top.append(based(reverse_word(H), [-b, -b, 1, b, b]))
        H = [-b] + H
        to_top.append(based(reverse_word(H), [1]))

    longitude = [d for p in products[:-1] for d in p * 4] + products[-1] * 5
    longitude.extend(d for p in reversed(products[:-1]) for d in p)
    longitude.extend([-1] * (15 * k))
    if include_probes:
        for i in range(n):
            probes.append({"indices": [i + 1], "word": local[i]})
        for i, j in combinations(range(n), 2):
            probes.append({"indices": [i + 1, j + 1],
                           "word": local[i] + reverse_word(local[j])})
    return {
        "n": n, "strands": 2 * width, "start_down": 1,
        "top_caps": caps, "bottom_caps": caps,
        "top_directions": [1, -1] * width, "bottom_directions": [1, -1] * width,
        "right_over_positive": True, "crossings": letters,
        "paths": paths, "meridian": [1], "local_longitudes": local,
        "longitude": longitude, "slope": [1, 15], "relator": [1] + longitude * 15,
        "probes": probes, "top_to_summands": to_summands, "summands_to_top": to_top,
    }


def trace_weights(singles, pairs):
    """Return c, w with 8 times the score equal to c + w dot probe traces.

    Pair coefficients are in lexicographic order, the order in source(n).
    """
    n = len(singles)
    linear = [2 * x for x in singles]
    for (i, j), value in zip(combinations(range(n), 2), pairs, strict=True):
        linear[i] += value
        linear[j] += value
        linear.append(-value)
    return 5 * sum(linear), [-x for x in linear]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    args = parser.parse_args()
    if args.n < 1:
        parser.error("n must be positive")
    json.dump(source(args.n), sys.stdout, separators=(",", ":"))
    print()
