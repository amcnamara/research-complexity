"""Align the two recursive functions with both directions of one balanced tree."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
import sys

from average import low_high

REV = "6b36e56d4ff6c3b8ebf5eacf6c41572b155493fe"
DIR = ("programs/guaranteed-existence/sprints/proofs-and-total-search/"
       "runs/total-dec25/tickets/ge-primal/")


def expand(live, extra, change_at=None):
    """Keep the upper witness's edges even for labels outside the tree node."""
    assert len(extra) <= 2 and set(live).isdisjoint(extra)
    assert change_at is None or change_at == extra[0]
    q = len(live)
    if q < 4:
        if change_at is None:
            yield from total(live+extra)
        else:
            yield from change(live+extra[1:], change_at)
        return
    small, large = live[:q//2], live[q//2:]
    left, right = (small, large) if len(extra) == 1 else (large, small)
    e, f = extra[:1], extra[1:]
    b, r = left+e, right+f
    assert len(b)-len(r) in (0, 1)
    x = change_at
    if x is None:
        yield from expand(right, f)
        for i in b:
            for sign, child in expand(right, [i]+f, i):
                yield sign, star(b, i) | child
        for j in r:
            for sign, child in expand(left, [j]+e):
                yield sign, star(r, j) | child
    else:
        a = left  # the only extra label on this side is x
        for sign, child in expand(right, [x]+f, x):
            yield sign, star(b, x) | child
        for i in a:
            for sign, child in expand(right, [i]+f, i):
                yield -sign, star(a, i) | {(x, i)} | child
        for j in r:
            for sign, child in expand(left, [x, j], x):
                yield sign, star(r, j) | child


def branches(live, edges):
    """Check both complementary cuts and follow every surviving pivot."""
    q = len(live)
    if q < 4:
        return 1
    a, b = live[:q//2], live[q//2:]
    hits = []
    for removed, kept in [(a, b), (b, a)]:
        for v in removed:
            block = [v] + [u for u in removed if u != v]
            sign, sub = low_high(edges, block, kept)
            if sign:
                hits.append((kept, sub))
    assert len(hits) <= 1
    return sum(branches(t, sub) for t, sub in hits)


def identity(table, labels):
    """All comparisons, by summing free bits of each column."""
    bits = {p: 1 << i for i, p in enumerate(combinations(labels, 2))}
    size = 1 << len(bits)
    scores = [0]*size
    for edges, sign in table.items():
        base = sum(bits[a, b] for a, b in edges if a < b)
        free = size-1-base-sum(bits[b, a] for a, b in edges if a > b)
        mask = free
        while True:
            scores[base | mask] += sign
            if not mask:
                break
            mask = (mask-1) & free
    assert scores.count(1) == size


def test(n):
    labels = list(range(n))
    table = Counter()
    reaches = 0
    for sign, edges in expand(labels, []):
        assert len(edges) <= n and all(a != b and (b, a) not in edges for a, b in edges)
        assert sum((b, c) in edges and (c, a) in edges
                   for a, b in edges for c in labels) == 3
        reaches += branches(labels, edges)
        table[edges] += sign
    p, q, _, _ = counts(n)
    assert Counter(table.values()) == Counter({1: p, -1: q})
    for v in labels:
        table[star(labels, v)] += 1
    if n <= 7:
        identity(table, labels)
    print(n, "signed mass", n+p+q, "reaching size <4", reaches)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    with TemporaryDirectory() as tmp:
        for name in ("verify.py", "difference.py"):
            data = check_output(["git", "show", REV+":"+DIR+name])
            (Path(tmp)/name).write_bytes(data)
        sys.path.insert(0, tmp)
        from difference import total, change, counts, star
        for size in range(3, 21):
            test(size)
