"""Audit the published JSON against path squares, and test a second ordering."""

import hashlib
import json
import subprocess
import sys
from collections import Counter, defaultdict, deque
from itertools import combinations, pairwise
from pathlib import Path


PIN = "eca5e7aa56541d42eb81ceb28dd0161524b70ca7"
SHA256 = "fb3e500f799b697a586e716135ffaf4ec4bc621042d99b33603dfa0a283c6d9b"


def a(i, j):
    return ("a", i, j)


def s(i, t):
    return ("s", i, t)


def edge(u, v):
    assert u != v
    return (u, v) if u < v else (v, u)


def dictionary(n):
    """One square of an alternating path per row, plus a reciprocal matching."""
    vertices, edges = set(), set()
    for i in range(1, n+1):
        path = [s(i, 0)]
        for j in range(1, n+1):
            if i != j:
                path.extend((a(i, j), s(i, (len(path)+1)//2)))
                if i < j:
                    edges.add(edge(a(i, j), a(j, i)))
        vertices.update(path)
        for gap in (1, 2):
            edges.update(edge(u, v) for u, v in zip(path, path[gap:]))
    assert len(vertices) == n*(2*n-1)
    assert len(vertices)+len(edges) == 13*n*(n-1)//2
    return vertices, edges


def direct(n):
    """Use only measured edges, including for the tree and all detours."""
    tree = [(a(i, j), a(j, i)) for i, j in combinations(range(1, n+1), 2)]
    tree.extend((a(i, j), a(i, j+1)) for i in range(1, n) for j in range(i+1, n))
    tree.extend((a(n, i), a(n, i+1)) for i in range(1, n-1))
    paths = []
    for j in range(n-1, 2, -1):
        for i in range(1, j-1):
            paths.append((a(j, i), a(i, j), a(i, j+1), a(j+1, i),
                          a(j+1, i+1), a(i+1, j+1), a(i+1, j), a(j, i+1)))
    for i in range(2, n):
        paths.append((a(i, i-1), a(i-1, i), a(i-1, i+1),
                      a(i+1, i-1), a(i+1, i), a(i, i+1)))
    for i in range(1, n+1):
        row = [None] + [a(i, t + int(t >= i)) for t in range(1, n)]
        tree.append((s(i, 0), row[1]))
        tree.extend((s(i, t), row[t]) for t in range(1, n))
        paths.append((s(i, 0), row[1], s(i, 1)))
        for t in range(2, n):
            start = (s(i, t-1), row[t-1], row[t])
            paths.extend((start, start + (s(i, t),)))
    return tree, paths


def replay(vertices, edges, marked, tree, paths):
    graph, load = defaultdict(set), Counter()

    def insert(x, y):
        e = edge(x, y)
        assert e in edges and e not in load
        graph[x].add(y)
        graph[y].add(x)
        load[e] = 1 + 2*int(e in marked)  # tree tube or pivot, plus two arcs

    assert len(tree) == len(vertices)-1
    for x, y in tree:
        insert(x, y)
    todo = [next(iter(vertices))]
    seen = set(todo)
    while todo:
        for v in graph[todo.pop()] - seen:
            todo.append(v)
            seen.add(v)
    assert seen == vertices
    lengths = Counter()
    for p in paths:
        assert len(set(p)) == len(p) and len(p) >= 3
        for x, y in pairwise(p):
            assert edge(x, y) in load
            load[edge(x, y)] += 1
        insert(p[0], p[-1])
        lengths[len(p)-1] += 1
    assert set(load) == edges and set(graph) == vertices
    return max(map(len, graph.values())), max(load.values()), lengths


def pinned(n, bits, marks, code):
    raw = subprocess.check_output([sys.executable, "-B", "-", str(n)], input=code)
    data = json.loads(raw)
    assert data["n"] == n
    assert Counter(map(tuple, data["bits"])) == Counter(bits)
    grid = {("g", i, j) for i in range(1, n+1) for j in range(1, n+1)}
    assert Counter(map(tuple, data["grid"])) == Counter(grid)
    expected = set(marks)
    for g in grid:
        _, i, j = g
        for h in (("g", i+1, j), ("g", i, j+1)):
            if h in grid:
                expected.add(edge(g, h))
    for vertex in bits:
        tag, i, t = vertex
        if tag == "s":
            t = max(t, 1)
            t += int(t >= i)
        expected.add(edge(vertex, ("g", min(i, t), max(i, t))))
    tree, squares, pairs = [
        [tuple(map(tuple, path)) for path in data[k]] for k in ("tree", "squares", "products")
    ]
    assert Counter(edge(p[0], p[-1]) for p in pairs) == Counter(marks)
    assert all(set(p) <= grid and len(p) == 4 for p in squares)
    result = replay(bits | grid, expected, marks, tree, squares + pairs)
    assert result == (9, 6, {2: (3*n*n+n)//2, 3: (n-1)**2 + 3*(n-1)*(n-2), 4: 3*(n-2)})
    if n == 22:
        assert len(raw) == 159870


def corner(n, marks):
    """Length of a shortest alternate route for the extreme reciprocal."""
    u, v = a(1, n), a(n, 1)
    graph = defaultdict(set)
    for x, y in marks - {edge(u, v)}:
        graph[x].add(y)
        graph[y].add(x)
    q = deque([u])
    distances = {u: 0}
    while q:
        x = q.popleft()
        if x == v:
            return distances[x]
        for y in graph[x]:
            if y not in distances:
                distances[y] = distances[x]+1
                q.append(y)
    raise AssertionError("reciprocal is a bridge")


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    path = (Path(__file__).resolve().parent.parent / "one-host" / "host.py").relative_to(Path.cwd())
    code = subprocess.check_output(["git", "show", f"{PIN}:{path}"])
    assert hashlib.sha256(code).hexdigest() == SHA256
    print("n marks pinned_degree/load direct_degree/load corner_distance")
    for n in (4, 6, 8, 10, 22, 44, 88):
        bits, marks = dictionary(n)
        pinned(n, bits, marks, code)
        d, load, lengths = replay(bits, marks, marks, *direct(n))
        assert d == 5 and load <= 7
        assert lengths == {2: n*(n-1), 3: n*(n-2), 5: n-2, 7: (n-2)*(n-3)//2}
        dist = corner(n, marks)
        assert dist == 7
        print(n, len(bits)+len(marks), "9/6", f"{d}/{load}", dist)


if __name__ == "__main__":
    main()
