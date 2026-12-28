"""Audit rank multiplicity and one inconsistent walk in the compiled graph."""

from collections import Counter, defaultdict
from checks import Program


def audit(n, b):
    p = Program(n, b)
    ranks, edges = defaultdict(set), set()
    for i in range(p.h):
        v, rank = p.root, 0
        while v > 1:
            wire, lo, hi = p.gates[v]
            if wire < 2*n:
                reply = (i >> (n-1-wire//2)) & 1
            else:
                ranks[v].add(rank)
                rank += 1
                reply = 0
            edges.add((v, reply))
            v = hi if reply else lo
        assert rank == p.h and v == 0
    hist = Counter(map(len, ranks.values()))
    threshold = 1 << (b-2)
    many = sum(count for m, count in hist.items() if m >= threshold)
    # In every full digit, each parity's chain has at least half its
    # node interval visited by at least a quarter of the possible digits.
    assert many >= (n//b) * p.h
    assert max(hist) == (1 << (b-1))
    print("n", n, "b", b, "gates", len(p.gates), "with at least", threshold,
          "table ranks", many, "max ranks", max(hist))
    return p, edges


def inconsistent():
    # For a 2-bit digit the edge choices of the first pass on 00 can
    # be followed by the choices of a decoder on 11. The repeated reply
    # changes. Check that even the last output can follow real edges.
    p, edges = audit(2, 2)
    v = p.root
    probes, cells = [], []
    replies = iter((0, 0, 1, 1))
    while v > 1:
        wire, lo, hi = p.gates[v]
        if wire < 4:
            reply = next(replies)
            probes.append((wire, reply))
        else:
            cells.append(wire-4)
            reply = 0
        assert (v, reply) in edges
        v = hi if reply else lo
    assert probes == [(0, 0), (2, 0), (1, 1), (2, 1)]
    assert cells == [3] and v == 0
    print("inconsistent walk", probes, "cells", cells)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    inconsistent()
    for pair in ((6, 3), (8, 4), (9, 4), (10, 5)):
        audit(*pair)
