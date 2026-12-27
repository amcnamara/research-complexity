"""Polynomial-time graph cells, representatives and uniform lifts.

All labels are zero-based. The rank partition is defined in shared.py.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import permutations
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path"))
from encoding import relabel, unrank


@dataclass(frozen=True)
class Cell:
    prefix: int       # 0 for an entire orbit, u for a singleton fallback
    rep: int          # row-major graph shared by the cell
    size: int
    counts: tuple     # suffix color multiplicities in increasing order


def rows(u, g):
    assert 0 <= g < 1 << (u*u)
    return tuple(tuple((g >> (u*u-1-i*u-j)) & 1 for j in range(u)) for i in range(u))


def tags(matrix, anchors, rest):
    return {i: tuple(matrix[i][j] for j in anchors) for i in rest}


def colors(matrix, rest, tag):
    """Record the outgoing arc count to each nonempty tag class."""
    classes = sorted(set(tag.values()))
    groups = [tuple(i for i in rest if tag[i] == t) for t in classes]
    return {i: (tag[i], tuple(sum(matrix[i][j] for j in group) for group in groups))
            for i in rest}


def full(matrix, g, width):
    """Minimize over ordered anchor tuples giving pairwise distinct suffix colors."""
    u = len(matrix)
    least, ties = None, 0
    for a in permutations(range(u), width):
        rest = tuple(i for i in range(u) if i not in a)
        key = colors(matrix, rest, tags(matrix, a, rest))
        if len(set(key.values())) < len(rest):
            continue
        image = relabel(u, g, a+tuple(sorted(rest, key=key.get)))
        if least is None or image < least:
            least, ties = image, 1
        elif image == least:
            ties += 1
    if least is None:
        return None
    assert factorial(u) % ties == 0
    return Cell(0, least, factorial(u)//ties, ())


def partial(matrix, g, width):
    """Try disjoint blocks in order. Freeze all labels up to the first regular one."""
    u = len(matrix)
    classes = 1 << width
    for s in range(width, u//2+1, width):
        rest = range(s, u)
        tag = tags(matrix, range(s-width, s), rest)
        threshold = (u-s)//(2*classes)
        hist = Counter(tag.values())
        if threshold and (len(hist) != classes or min(hist.values()) < threshold):
            continue
        key = colors(matrix, rest, tag)
        # Python sorting is stable. Ties keep their original label order.
        word = tuple(range(s))+tuple(sorted(rest, key=key.get))
        hist = Counter(key.values())
        counts = tuple(hist[x] for x in sorted(hist))
        size = factorial(u-s)
        for n in counts:
            size //= factorial(n)
        return Cell(s, relabel(u, g, word), size, counts)
    return Cell(u, g, 1, ())


def cell(u, g):
    matrix = rows(u, g)
    width = min(4, u)
    return full(matrix, g, width) or partial(matrix, g, width)


def shuffle(counts, size, index):
    """Unrank a multiset word, outputting stable indices into its sorted word."""
    assert 0 <= index < size
    left = list(counts)
    n = sum(left)
    out = []
    while n:
        offset = 0
        for i, count in enumerate(left):
            ways = size*count//n
            if index < ways:
                out.append(offset+counts[i]-count)
                left[i] -= 1
                size = ways
                break
            index -= ways
            offset += counts[i]
        n -= 1
    assert size == 1 and index == 0
    return tuple(out)


def lift(u, c, ticket):
    """A uniform integer below u! maps to a uniform graph in the given cell."""
    assert 0 <= ticket < factorial(u)
    if c.prefix == 0:
        return relabel(u, c.rep, unrank(u, ticket))
    if c.prefix == u:
        return c.rep
    order = shuffle(c.counts, c.size, ticket % c.size)
    word = tuple(range(c.prefix)) + tuple(c.prefix+i for i in order)
    return relabel(u, c.rep, word)
