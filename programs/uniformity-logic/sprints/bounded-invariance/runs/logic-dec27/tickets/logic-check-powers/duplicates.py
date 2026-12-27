"""Build hostile graphs by hand and score them with the pinned graph fixture.

The forged source says every row has a successor in the first order.
Labels in the graph construction are independent of the parent's builder.
"""
import hashlib
import subprocess
import sys
import tempfile
from collections import Counter
from itertools import product
from pathlib import Path

PIN = "cc6f9a8e4bf492ee32b51337698e48f5811e8fde"
PARENT = "programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-thin"
DIGESTS = {
    "graphs.py": "ab925f80ae905d250c18aefa4c12f195e690f77021dbbeb6cbce86a2370cba96",
    "powers.py": "965a32549e60d921e4e8ebcbda47c7a4e6a7fc43a79474bffb93ab8b05cc5ee8",
}
STAR = 5
GOOD, BAD = 5, 6
ROW, COL1, COL2 = (0, 1, STAR), (0, 2, STAR), (0, 3, STAR)
TARGET = (GOOD, GOOD, 0)
EXTRAS = [(0, 1, BAD), (0, 2, BAD)]


def slot(i, letter):
    return tuple(letter if j == i else 0 for j in range(3))


def build(extra, copies):
    """A full pair of groups, or only a subset of the failed group's slots."""
    fixed = list(product(range(5), repeat=3))
    words = list(product(range(7 if extra == "full" else 6), repeat=3))
    if extra != "full":
        words.extend(EXTRAS[:extra])
    pos = {w: i for i, w in enumerate(words)}
    data = set(pos) - set(fixed)
    edges = [set() for _ in words]

    def link(x, y):
        u, v = pos[x], pos[y]
        assert u != v
        edges[u].add(v)
        edges[v].add(u)

    starts = []
    it = iter(fixed)
    center = next(it)
    for length in [*range(3, 13), 24, 25]:
        prev = center
        for depth in range(length):
            cur = next(it)
            if depth == 0:
                starts.append(cur)
            link(prev, cur)
            prev = cur
    assert next(it, None) is None
    patterns = sorted(set(product(range(6), repeat=3)) - set(fixed))
    for w in data:
        pat = tuple(min(v, STAR) for v in w)
        code = patterns.index(pat) + 1
        for k in range(7):
            if code & (1 << k):
                link(w, starts[k])
        inds = [i for i, a in enumerate(w) if a >= STAR]
        if len(inds) == 1:
            letter = w[inds[0]]
            root = slot(0, letter)
            if root != w and root in data:
                link(w, root)
        else:
            for i in inds:
                link(w, slot(i, w[i]))
            parent = list(w)
            parent[max(inds)] = 0
            link(w, tuple(parent))

    for i in (GOOD, BAD):
        row = (0, 1, i)
        if row not in data:
            continue
        # The inner bit claims a successor even at the last row.
        # Leave the outer existential for a violation false everywhere.
        link(row, starts[7])
        for j in (GOOD, BAD):
            if j <= i and (0, 2, j) in data:
                link(row, (0, 2, j))
            if j >= i and (0, 3, j) in data:
                link(row, (0, 3, j))

    for _ in range(copies):
        new = len(edges)
        edges.append(edges[pos[TARGET]].copy())
        for x in edges[new]:
            edges[x].add(new)
        words.append(TARGET)
    return words, edges


def cutoff(n):
    # Independently take the first integer cube reaching n squared.
    return next(k for k in range(n+1) if k*k*k >= n*n)


def run(graphs):
    book = graphs.Roles(3)
    assert (book.m, book.bits, book.a, book.b, book.c) == (5, 7, ROW, COL1, COL2)
    for extra, clones in [(0, 0), (1, 0), (2, 0), (2, 1),
                          ("full", 0), ("full", 14), ("full", 15)]:
        words, g = build(extra, clones)
        certified, scores = graphs.count(g, book, forged=True, all_starts=True)
        assert certified == int(extra in (2, "full"))
        # Independently count candidate addresses on the known construction.
        # Structural and rank-one addresses already have unique representatives.
        cap = 5 + certified
        counts = Counter((i, j) for i, j, z in words if z == 0 and i < cap and j < cap)
        actual = sum(count == 1 for count in counts.values())
        relaxed = sum(counts.values())
        n = len(g)
        k = cutoff(n)
        assert scores == [cap, actual]
        assert actual == cap**2 - int(clones > 0)
        assert min(actual, n - actual) < k
        assert (min(relaxed, n - relaxed) >= k) == (
            (extra, clones) in ((2, 1), ("full", 15)))
        print(f"extra={extra} copies={clones} n={n} cutoff={k} votes={actual} "
              f"ignoring uniqueness={relaxed}")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as scratch:
        for name, digest in DIGESTS.items():
            src = subprocess.check_output(["git", "show", f"{PIN}:{PARENT}/{name}"])
            assert hashlib.sha256(src).hexdigest() == digest
            (Path(scratch)/name).write_bytes(src)
        sys.path.insert(0, scratch)
        import graphs
        run(graphs)
