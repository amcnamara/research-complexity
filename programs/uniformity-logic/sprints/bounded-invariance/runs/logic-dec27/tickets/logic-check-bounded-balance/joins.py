"""Stress only the marked-cell interface at the frozen revision.

Run from the repository root. The decoder in ports.py is tested on new,
untyped pairings, including non-permutations. Expected results for the
undamaged cells use the intended types of the stubs, hidden from the reader.
"""
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from runpy import run_path

PIN = "65c92b2356fd6c203e4bb7815879cd642ee42c06"
SOURCE = "programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.py"


def pairings(xs):
    if not xs:
        yield ()
    for i in range(1, len(xs)):
        for rest in pairings(xs[1:i]+xs[i+1:]):
            yield ((xs[0], xs[i]),)+rest


def admissible(pairs, stubs, n):
    target = {}
    for a, b in pairs:
        i, x = stubs[a]
        j, y = stubs[b]
        if x > y:
            i, x, j, y = j, y, i, x
        if (x, y) in ((2, 3), (6, 9)):
            if i != j:
                return False
        elif (x, y) in ((4, 5), (7, 8)):
            target[i, x] = j
        else:
            return False
    return all(target[target[i, 4], 7] == target[target[i, 7], 4] for i in range(n))


def rewire(mod, n):
    k = 11
    graph, blocks = mod["make"]([0]*n, list(range(n)), list(range(n)), k)
    # One cell includes both internal joins. At two and three cells keep
    # the internal joins and try all pairings of the external tips.
    stubs = {v: (i, code) for i, (_, _, tips) in enumerate(blocks)
             for code, v in tips.items() if n == 1 or code in (4, 5, 7, 8)}
    for x in stubs:
        graph[x].difference_update(stubs)
        assert len(graph[x]) == 1
    bare = [row.copy() for row in graph]
    expected = {x: r for r, tail, _ in blocks for x in tail}
    samples = list(range(len(graph))) if n < 3 else [tail[-1] for _, tail, _ in blocks]
    count = complete = partial = 0
    for pairs in pairings(list(stubs)):
        g = [row.copy() if x in stubs else row for x, row in enumerate(bare)]
        for a, b in pairs:
            g[a].add(b)
            g[b].add(a)
        good = admissible(pairs, stubs, n)
        read, _ = mod["reader"](g, k)
        hits = {x: r for x in samples if (r := read(x)) is not None}
        assert all(expected.get(x) == r for x, r in hits.items())
        if n < 3:
            assert 2*len(hits) <= len(g)
            all_pass = 2*len(hits) == len(g)
        else:
            all_pass = len(hits) == n
        assert all_pass == good, (n, pairs)
        count += 1
        complete += all_pass
        partial += bool(hits) and not all_pass
    print("cells", n, "pairings", count, "probed starts", count*len(samples),
          "complete", complete, "partial", partial)


def fuse(mod):
    # The horizontal swap has two joins between different cells.
    # Contract one matching edge, leaving the freed label isolated.
    total = 0
    for k in (11, 12, 17):
        g, blocks = mod["make"]([k-11]*2, [1, 0], [0, 1], k)
        (r, ta, a), (s, tb, b) = blocks
        x, y = a[4], b[5]
        assert y in g[x] and len(g[x]) == len(g[y]) == 2
        z, = g[y]-{x}
        g[x].remove(y)
        g[x].add(z)
        g[z].remove(y)
        g[z].add(x)
        g[y].clear()
        assert all(i not in row and len(row) <= 3 and all(i in g[j] for j in row)
                   for i, row in enumerate(g))
        read, weak = mod["reader"](g, k)
        l, m = weak(r), weak(s)
        assert l.points & m.points == {x}
        assert set(range(len(g))) - (l.points | m.points) == {y}
        assert l.tail == ta and m.tail == tb and len(set(ta+tb))*2 == len(g)
        assert not any(read(i) is not None for i in range(len(g)))
        total += len(g)
    print("shared tip and isolate, two weak cells, no successful starts in", total, "probes")


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        src = Path(directory)/"ports.py"
        src.write_bytes(subprocess.check_output(["git", "show", f"{PIN}:{SOURCE}"]))
        mod = run_path(str(src))
        fuse(mod)
        for n in (1, 2, 3):
            rewire(mod, n)
