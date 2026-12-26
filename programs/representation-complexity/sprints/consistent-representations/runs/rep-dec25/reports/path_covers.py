"""Finite checks for the two-path cover calculation. Run with Python 3.13 and NumPy."""

from collections import Counter, defaultdict
from math import sqrt

import numpy as np


def check(second):
    n = len(second)
    adj = [1 << i for i in range(n)]
    edges = set()
    for order in (range(n), second):
        for a, b in zip(order, order[1:]):
            adj[a] |= 1 << b
            adj[b] |= 1 << a
            edges.add((1 << a) | (1 << b))
    covers = [x for x in range(1 << n) if all(e & x for e in edges)]
    neighborhoods = {e: sum(1 << i for i, a in enumerate(adj) if e & a) for e in edges}
    gap = (3 + sqrt(5)) / 6
    tally = Counter()
    for cut in range(1 << n):
        if not n <= 3 * cut.bit_count() <= 2 * n:
            continue
        crossing = sorted(e for e in edges if 0 < (e & cut) < e)
        selected = []
        used = 0
        for e in crossing:
            if not used & neighborhoods[e]:
                selected.append(e)
                used |= neighborhoods[e]
        assert 1 <= len(selected) and len(crossing) <= 259 * len(selected)
        guards = [neighborhoods[e] ^ e for e in selected]
        assert all(g.bit_count() <= 6 for g in guards)
        tally[len(selected)] += 1
        words = sum(selected)
        histories = defaultdict(Counter)
        fibers = Counter()
        moment = 0.0
        positions = {}
        for x in covers:
            good = tuple((x & g) == g for g in guards)
            for j, flag in enumerate(good):
                histories[j, good[:j]][flag] += 1
            moment += gap ** sum(good)
            fibers[x & ~words] += 1
            positions[x & cut, x & ~cut] = 1
        for (j, _), counts in histories.items():
            assert counts[True] * (1 << guards[j].bit_count()) >= counts.total()
        for fixed, count in fibers.items():
            expected = 1
            for e in selected:
                ways = 0
                for assignment in (e, e & cut, e & ~cut):
                    ways += all((fixed | assignment) & f for f in edges if e & f)
                expected *= ways
            assert count == expected
        rows = {x & cut for x in covers}
        cols = {x & ~cut for x in covers}
        mat = np.array([[positions.get((r, c), 0) for c in cols] for r in rows], float)
        norm2 = np.linalg.svd(mat, compute_uv=False)[0] ** 2 / len(covers)
        assert norm2 <= moment / len(covers) + 1e-12
        assert moment / len(covers) <= (1 - (1 - gap) / 64) ** len(selected) + 1e-12
    print(len(covers), "covers,", tally.total(), "cuts by selected pair count", dict(tally))
    return max(tally)


if __name__ == "__main__":
    assert check((1, 5, 9, 3, 0, 7, 4, 2, 8, 6)) >= 1
    assert check(tuple(range(10))) >= 2
