"""Optional short mark lists for the five-sheeted actions in source.md.

Input and output use the d_j alphabet of plat.py. The default preserves elements.
--traces uses two adjacent triples or two separated triples for a pair and
preserves the traces. Neither option replaces the actual filling word.
"""

import argparse
from itertools import combinations
import json
import sys

from plat import reverse_word, source


def triple(i):
    return [2*i - 1, 2*i, 2*i + 1]


def switch(t, i):
    """Activate a supplied involution port t using the three ports of factor i."""
    x, y, z = triple(i)
    r = [x, y, x, z]
    s = [y, x, z, y]
    return [t] + (([t] + r) * 15 + s) * 3


def probes(n, *, traces=False, edges=None):
    """Stream the n singles and one pair per requested edge, default all pairs."""
    if n < 1:
        raise ValueError("n must be positive")

    def single(i):
        if traces:
            return [2*i - 1] + triple(i) * 5
        return switch(1, i)

    for i in range(1, n+1):
        yield {"indices": [i], "word": single(i)}
    if edges is None:
        edges = combinations(range(1, n+1), 2)
    for i, j in edges:
        if not 1 <= i < j <= n:
            raise ValueError("pair indices must satisfy 1 <= i < j <= n")
        anchor = 2*i - 1 if traces else 1
        yield {"indices": [i, j], "word": single(i) + reverse_word(switch(anchor, j))}


def compact(n, *, traces=False):
    """The full dictionary with a quadratic mark list, built directly."""
    data = source(n, include_probes=False)
    data["probe_mode"] = "filled_S5_traces" if traces else "filled_S5_elements"
    data["probes"] = list(probes(n, traces=traces))
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("--traces", action="store_true")
    parser.add_argument("--plat", action="store_true", help="include the full dictionary")
    args = parser.parse_args()
    if args.n < 1:
        parser.error("n must be positive")
    output = compact(args.n, traces=args.traces) if args.plat else list(probes(args.n, traces=args.traces))
    json.dump(output, sys.stdout, separators=(",", ":"))
    print()
