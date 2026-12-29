"""Emit the relative solid torus of collar.md, with literal tetrahedra.

python3 cap.py m q k > cap.json
Boundary vertex (i,j) has index 4*i+j. Columns are longitude first.
"""
import argparse
import json
from itertools import chain
import sys


def square(a, b, c, d, positive=False):
    """Corners in cyclic order from lower left."""
    if positive:
        return [(a, b, c), (a, c, d)]
    return [(a, b, d), (b, c, d)]


def long_side(bottom, left, right):
    return [(left, a, b) for a, b in zip(bottom, bottom[1:])] + [
        (left, bottom[-1], right)
    ]


def brick(outer, inner, start, end, col, row, outer_plus, inner_plus):
    """One coarsening block or unit cube, with compatible vertical sides."""
    low = [outer(i, row) for i in range(start, end + 1)]
    high = [outer(i, row + 1) for i in range(start, end + 1)]
    a, b = inner(col, row), inner(col + 1, row)
    d, c = inner(col, row + 1), inner(col + 1, row + 1)
    faces = square(a, b, c, d, inner_plus)
    for i in range(end - start):
        faces.extend(square(low[i], low[i + 1], high[i + 1], high[i], outer_plus))
    faces.extend(square(low[0], high[0], d, a))
    faces.extend(square(low[-1], high[-1], c, b))
    faces.extend(long_side(low, a, b))
    faces.extend(long_side(high, d, c))
    return faces


def surface(first, width, shear=None):
    """Return vertex in the abstract marking given physical grid indices."""
    def index(i, j):
        # On a positive-diagonal end the marking sends T^- to T^+.
        # We are indexing its physical vertices by the inverse marking.
        if shear == "U":
            i -= j
        elif shear == "L":
            j -= i
        return first + 4 * (i % width) + j % 4

    return index


def core(surface_at_end):
    # The core's disk boundary goes up in the second coordinate after swap.
    for t in range(4):
        disk = [surface_at_end(t, i) for i in range(4)]
        other = [surface_at_end(t + 1, i) for i in range(4)]
        faces = square(*disk, positive=True) + square(*other, positive=True)
        for i in range(4):
            j = (i + 1) % 4
            faces.extend(square(disk[i], disk[j], other[j], other[i]))
        yield faces


def widths(m):
    if m < 4:
        raise ValueError("m must be at least four")
    while m > 4:
        m = max(4, m // 2)
        yield m


def powers(q, k):
    """Word from outer to inner. Lowercase letters denote inverses."""
    return ("l" if k > 0 else "L") * abs(k) + ("U" if q >= 0 else "u") * abs(q)


def layers(m, word):
    """Yield lists of coned blocks from the outer grid to the final core."""
    first = 0
    width = m
    # Reserve all grid vertices before numbering private block centers.
    center = 4 * (m + sum(widths(m)) + 4 * len(word))
    shrink = ((v, "") for v in widths(m))
    twists = ((4, g) for g in word)
    for v, g in chain(shrink, twists):
        if g not in ("", "U", "u", "L", "l"):
            raise ValueError("unknown letter")
        next_first = first + 4 * width
        outer = surface(first, width, g.upper() if g.islower() else None)
        inner = surface(next_first, v, g if g.isupper() else None)
        layer = []
        start = 0
        for col in range(v):
            end = start + width // v + int(col < width % v)
            for row in range(4):
                faces = brick(outer, inner, start, end, col, row,
                              g.islower(), g.isupper())
                layer.append([(center, *f) for f in faces])
                center += 1
            start = end
        yield layer
        first, width = next_first, v
    last = surface(first, 4)
    yield [[(center + i, *f) for f in block] for i, block in enumerate(core(last))]


def tetrahedra(block_layers):
    return chain.from_iterable(chain.from_iterable(block_layers))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("m", "q", "k"):
        parser.add_argument(key, type=int)
    args = parser.parse_args()
    data = layers(args.m, powers(args.q, args.k))
    json.dump({"boundary": [[4*i+j for j in range(4)] for i in range(args.m)],
               "tetrahedra": list(tetrahedra(data))}, sys.stdout)
    print()
