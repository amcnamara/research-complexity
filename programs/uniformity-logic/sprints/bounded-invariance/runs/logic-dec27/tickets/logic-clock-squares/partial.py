"""Check the failure bound, seam tests and the positive tail surplus."""
from collections import Counter
from itertools import permutations
from random import Random

from pointed import voters
from replay import fixture, labels, make, positions, rule, size, union


def scan(start, step, mark, live):
    assert start in mark
    visited = []
    a = start
    while True:
        assert a not in visited
        visited.append(a)
        if a not in live or step[a] in mark:
            return visited
        a = step[a]


def examine(h, v, x, y, live, count):
    # Only images of live cells matter for the ownership check.
    corners = x & y & live
    dead = set(range(len(h))) - live
    owner = {}
    clean = []
    for z in corners:
        rows = []
        for first in scan(z, v, y, live):
            row = scan(first, h, x, live)
            for t in row:
                assert t not in owner
                owner[t] = z
            rows.append(row)
        if all(a in live for row in rows for a in row):
            clean.append(rows)
    assert len(corners) <= len(dead) + len(clean)
    count["ownership checks"] += 1
    count["dead endpoints"] += len(owner.keys() & dead)
    if len(corners) > len(dead):
        count["forced clean"] += 1
        assert clean
    if any(h[v[a]] != v[h[a]] or (h[v[a]] in x) != (h[a] in x)
           or (v[h[a]] in y) != (v[a] in y) for a in live):
        return
    for rows in clean:
        for i, row in enumerate(rows):
            assert len(row) == len(rows[0])
            for j, a in enumerate(row):
                assert (a in x) == (j == 0)
                assert (a in y) == (i == 0)
                assert (h[a] in x) == (j+1 == len(row))
                assert (v[a] in y) == (i+1 == len(rows))
                if i+1 != len(rows):
                    assert v[a] == rows[i+1][j]
        count["aligned rectangles"] += 1


def exhaust():
    count = Counter()
    for n in range(1, 5):
        pts = range(n)
        sets = [{i for i in pts if mask >> i & 1} for mask in range(1 << n)]
        # Every injection on the live subset extends to a permutation.
        # Enumerating full permutations repeats some restrictions and tests
        # a range of values beyond a failed boundary.
        for live in sets:
            choices = [(p, m) for p in permutations(pts) for m in sets
                       if all((j in m) == (p[j] in m) for j in live)]
            for h, y in choices:
                for v, x in choices:
                    if x & y & live:
                        examine(h, v, x, y, live, count)
    print(dict(count), flush=True)


def without_seam():
    # Three horizontal pairs and two vertical triples.
    h, v = (1, 0, 3, 2, 5, 4), (2, 3, 4, 5, 0, 1)
    live, x, y = {0, 2, 3}, {0, 1, 2, 4}, {0, 1, 4, 5}
    for a in live:
        assert h[v[a]] == v[h[a]]
        assert (v[a] in x) == (a in x)
        assert (h[a] in y) == (a in y)
        assert (v[h[a]] in y) == (v[a] in y)
    rows = [scan(r, h, x, live) for r in scan(0, v, y, live)]
    assert rows == [[0], [2, 3]]
    assert h[0] in x and h[v[0]] not in x
    # After transposing, a single row disagrees about the last time.
    transposed = [scan(r, v, y, live) for r in scan(0, h, x, live)]
    assert transposed == [[0, 2]]
    assert [h[a] in x for a in transposed[0]] == [True, False]
    # If live edges merge, two independent first columns can hit one failure.
    merge = (2, 2, 2)
    assert [scan(z, merge, {0, 1}, {0, 1}) for z in (0, 1)] == [[0, 2], [1, 2]]
    print("without the two seam checks", rows, transposed, flush=True)


def sample_surplus():
    ngraphs = starts = balanced = 0
    for w in (1, 2):
        xs = labels(w)
        check = rule(fixture(w-1)[1])
        k = 10 + len(xs)
        c = size(k)
        g, blocks = make(list(range(w*w)), *positions(w), k, seed=w)
        # Extend only the joint corner. Then discard the block coordinates.
        tip = blocks[0][1][-1]
        for _ in range(3):
            g[tip].add(len(g))
            g.append({tip})
            tip = len(g)-1
        assert len(g) == 2*c*w*w + 3
        for copies, isolated, extra in ((1, 3, 0), (1, 4, 0), (2, 3, 0),
                                         (2, 6, 0), (2, 4, 1)):
            graph = union([g]*copies + [[{1}, {0}]]*extra + [[set() for _ in range(isolated)]])
            order = list(range(len(graph)))
            Random(len(graph)+copies).shuffle(order)
            shuffled = [None] * len(order)
            for a, row in enumerate(graph):
                shuffled[order[a]] = {order[t] for t in row}
            hits = voters(shuffled, xs, check, 3)
            surplus = 2*len(hits) - len(graph)
            assert surplus == 3*copies - isolated - 2*extra
            if surplus == 0:
                assert len(graph) >= 2*c*w*w + 6
                balanced += 1
            starts += len(graph)
            ngraphs += 1
    print("surplus graphs, starts, balanced", ngraphs, starts, balanced)


if __name__ == "__main__":
    without_seam()
    exhaust()
    sample_surplus()
