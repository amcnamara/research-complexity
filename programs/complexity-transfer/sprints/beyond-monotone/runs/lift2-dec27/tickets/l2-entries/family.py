"""Replay the published cubic router, padding, tree and tag extension."""

from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from math import isqrt
from pathlib import Path
from runpy import run_path

# Pin the two earlier source files used by this test. The introduction of
# tags and a second half is entirely outside those routines.
prior = (Path(__file__).resolve().parents[5] / "shared-computation"
         / "runs" / "lift-dec27" / "tickets")
for name, digest in [
    ("lift-regular/route.py", "61d1289d37720b79cafde5be5c72b0d3c360406429e7be3f186b644f851701a8"),
    ("lift-width/checks.py", "5fae14a3ce67d130f6236834b12a1484fade38e32287862b3255b477b7ba36e0"),
]:
    assert sha256((prior / name).read_bytes()).hexdigest() == digest
route = run_path(str(prior / "lift-regular" / "route.py"))
cubic = route["WIDTH"]["cubic"]


def side(size):
    q = isqrt((size + 3) // 8) + 1
    assert 8*(q-1)**2 < size + 4 <= 8*q*q
    return q


def spanning_tree(vertices, edges):
    adj = {w: [] for w in vertices}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    todo = [min(vertices)]
    seen = set(todo)
    tree = set()
    for u in todo:
        for v in sorted(adj[u]):
            if v not in seen:
                tree.add((min(u, v), max(u, v)))
                seen.add(v)
                todo.append(v)
    assert seen == set(vertices) and len(tree) + 1 == len(vertices)
    return tree


def graph_test(base, m):
    r = route["build"](base, m)
    count = route["check_rows"](base, m, r)
    size = len(r[2])
    assert size == route["cubic_size"](2*len(base)//3, m)
    q = side(size)
    n = 8*q*q
    pad = n-size
    assert pad >= 4 and pad % 2 == 0
    edges = [(u, w) for u, w, _, _ in r[3]]
    edges.extend((size+i, size+(i+1) % pad) for i in range(pad))
    edges.extend((size+i, size+i+pad//2) for i in range(pad//2))
    outside = sorted((n+min(u, w), n+max(u, w)) for u, w in cubic(q))
    matching = [(u, n+u) for u in range(n)]
    edges += outside + matching
    assert len(edges) == len(set(map(frozenset, edges))) == 4*n
    assert all(u != w for u, w in edges)
    assert Counter(u for e in edges for u in e) == {u: 4 for u in range(2*n)}
    tree = spanning_tree(range(n, 2*n), outside) | set(matching)
    assert spanning_tree(range(2*n), tree) == tree
    chords = sorted(set(outside) - tree)
    assert len(chords) == n//2+1
    tags = chords[:2*len(base)//3]
    # Entry bits off the first half. At a marker, all tree addresses
    # are 0. Its companion toggles only the matching edge.
    inc = {u: [] for u in range(n, 2*n)}
    for e in outside + matching:
        for u in e:
            if u in inc:
                inc[u].append(e)
    for j in tags:
        slope = tree | {j}
        for e in tags:
            star = inc[e[0]]
            assert len(star) == 4
            pairs = []
            for pattern in product(range(2), repeat=4):
                a = {z for z, b in zip(star, pattern) if b}
                pairs.append(int(len(a & slope) % 2 == 0))
            assert sum(pairs) == 8
            assert ({e} & slope == set()) == (e != j)
            flip = (e[0]-n, e[0])
            assert flip in tree and (len({e, flip} & slope) % 2 == 0) == (e == j)
        for i in tags:
            selected = slope & {i}
            assert selected == ({j} if i == j else set())
    cuts = 0
    for a in range(n+1):
        for b in range(n+1-a):
            assert 2*(40*abs(a-b) + min(b, n-b)) >= a+b
            cuts += 1
    print("M", m, "rows", count, "router", size, "order", 2*n,
          "ports", 32*n, "tags", len(tags), "cut sizes", cuts)


def parameters():
    # Include large symbolic lengths. No materialization of either family.
    for p in [1, 2, 10, 200, 1000, 2**30]:
        N = 8*p*p
        for m, t in [(N*(N-1).bit_length()**2, N), (1 << 32784, N//200000)]:
            s = route["cubic_size"](N, m)
            n = 8*side(s)**2
            assert n % 2 == s % 2 == 0 and n-s >= 4 and t <= n//2+1
            if t >= 2 and m == 1 << 32784:
                assert N > (2*t+2)*69120
    print("12 size checks, including the optional fixed range")


if __name__ == "__main__":
    for M in (2, 3):
        graph_test(list(combinations(range(4), 2)), M)
    graph_test(cubic(1), 2)
    parameters()
