"""Finite structural checks for proof.md and sharp.md, using only the standard library."""

from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from runpy import run_path


def routing_record():
    base = Path(__file__).resolve().parents[1]
    for name, digest in (
        ("lift-width/checks.py", "5fae14a3ce67d130f6236834b12a1484fade38e32287862b3255b477b7ba36e0"),
        ("lift-regular/route.py", "61d1289d37720b79cafde5be5c72b0d3c360406429e7be3f186b644f851701a8"),
    ):
        assert sha256((base / name).read_bytes()).hexdigest() == digest
    return run_path(str(base / "lift-regular/route.py"))


def walks():
    """Try three words different at p with all other letters equal.

    Equality outside p is the most favorable case for fitting in two slots.
    Check all possible complete directed chains as substrings, including
    chains that contain p and q repeatedly.
    """
    starts, ends = {}, {}
    count = triples = windows = reversing = 0
    for length in range(1, 6):
        for size in range(length, 9):
            paths = [f for f in product(range(1, length+1), repeat=size)
                     if f[0] == 1 and f[-1] == length and
                     all(abs(i-j) <= 1 for i, j in zip(f, f[1:]))]
            count += len(paths)
            for f in paths:
                for p, q in combinations(range(1, length+1), 2):
                    b = f.index(q)
                    a = max(i for i in range(b) if f[i] == p)
                    assert all(p < x < q for x in f[a+1:b])
                    reversing += any(j < i for i, j in zip(f[a:b], f[a+1:b+1]))
                    windows += 1
                    for pos, seen in ((a, starts), (b, ends)):
                        for i in range(pos+1):
                            for j in range(pos+1, size+1):
                                key = p, q, f[i:j]
                                assert seen.setdefault(key, pos-i) == pos-i
            if size > 6:
                continue
            for three in combinations_with_replacement(paths, 3):
                for p in range(1, length+1):
                    triples += 1
                    assert any(len({(i, t if i == p else 0) for t, i in enumerate(col)}) == 3
                               for col in zip(*three))
    assert reversing
    print("walks, triple-position tests, windows, reversing windows, offsets:",
          count, triples, windows, reversing, len(starts), len(ends))


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    return adj


def fringes():
    """Enumerate simple paths in all subgraphs, including disconnected cores."""
    tests = 0
    examples = (list(product(range(3), range(3, 6))) + [(6, 7), (7, 8), (8, 6)],
                [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3),
                 (0, 6), (6, 7), (6, 8), (4, 9)])
    for edges in examples:
        for mask in range(1 << len(edges)):
            adj = graph(1 + max(map(max, edges)), (e for i, e in enumerate(edges) if mask >> i & 1))
            core = set(range(len(adj)))
            while low := {v for v in core if len(adj[v] & core) < 2}:
                core -= low
            junctions = {v for v in core if len(adj[v] & core) == 3}
            for v in range(len(adj)):
                todo = [(v,)]
                prefixes, avoid = set(), Counter()
                while todo:
                    path = todo.pop()
                    tests += 1
                    hits = [i for i, u in enumerate(path) if u in junctions]
                    if hits:
                        prefixes.add(path[:hits[0]+1])
                        assert len(prefixes) <= 2
                        assert set(path[hits[0]:hits[-1]+1]) <= core
                    else:
                        avoid[path[-1]] += 1
                        assert avoid[path[-1]] <= 2
                    todo.extend(path + (w,) for w in adj[path[-1]] if w not in path)
    print("paths tested for prefix and core bounds:", tests)


def connectivity(route):
    # Delete each pair of edges, including pairs of ports of a single base loop.
    tests = 0
    for k in (2, 3, 4):
        edges = route["WIDTH"]["cubic"](k)
        adj = graph(8*k*k, edges)
        for (a, b), (c, d) in combinations(edges, 2):
            for u, v in ((a, b), (c, d)):
                adj[u].remove(v)
                adj[v].remove(u)
            seen, todo = {0}, [0]
            while todo:
                for w in adj[todo.pop()]:
                    if w not in seen:
                        seen.add(w)
                        todo.append(w)
            assert len(seen) == len(adj)
            for u, v in ((a, b), (c, d)):
                adj[u].add(v)
                adj[v].add(u)
            tests += 1
    print("two-edge deletions:", tests)


def near(adj, u, g):
    front, seen = {u}, {u}
    for _ in range(g-1):
        front = {w for v in front for w in adj[v]} - seen
        seen |= front
    return seen


def complete(base, g):
    # Treat each old edge as an independent symbol. A new edge is zero.
    n, r = len(base[2]), len(base[3])
    length = 2*g + 1 + 2*((12*(1 << g) + r - 1)//r)
    mid = range(n, n+r*(length-1))
    adj = graph(mid.stop, [])
    chord = (n, n+g-1)
    seen = defaultdict(Counter)
    for label, (u, v, *_) in enumerate(base[3]):
        start = n + label*(length-1)
        path = [u, *range(start, start+length-1), v]
        for a, b in zip(path, path[1:]):
            adj[a].add(b)
            adj[b].add(a)
            seen[a][label] += 1
            seen[b][label] += 1
    for i in mid:
        assert list(seen[i].values()) == [2]
    for v in range(n):
        assert seen[v] == Counter(base[2][v])

    def link(u, v):
        assert v not in adj[u] and u != v
        adj[u].add(v)
        adj[v].add(u)

    link(*chord)
    left = set(mid) - set(chord)
    # Keep an adjacent pair unpaired to force a switch at the end.
    held = (n+g, n+g+1)
    left.difference_update(held)
    pairs = set()
    switches = 0
    while left or held:
        if left:
            u = left.pop()
            close = near(adj, u, g)
            v = next((x for x in left if x not in close), None)
            if v is not None:
                left.remove(v)
                pairs.add((u, v))
                link(u, v)
                continue
            v = left.pop()
        else:
            u, v = held
            held = None
            assert v in adj[u]
        both = near(adj, u, g) | near(adj, v, g)
        x, y = next((x, y) for x, y in pairs if x not in both and y not in both)
        pairs.remove((x, y))
        adj[x].remove(y)
        adj[y].remove(x)
        for a, b in ((u, x), (v, y)):
            link(a, b)
            pairs.add((a, b))
        switches += 1
    assert all(len(ns) == 3 for ns in adj)
    assert switches and 2*len(pairs) + 2 == len(mid)
    # Independent final check. Suppress each edge and test for a path
    # of length at most g-2 joining its endpoints. The chord witnesses g.
    for u, ns in enumerate(adj):
        for v in tuple(ns):
            if u < v:
                ns.remove(v)
                adj[v].remove(u)
                assert v not in near(adj, u, g-1)
                if (u, v) == chord:
                    assert v in near(adj, u, g)
                link(u, v)
    print("exact girth, vertices, switches:", g, len(adj), switches)


def prefix_charges():
    """Check charge preservation on whole states, including forgotten histories."""
    edges = list(combinations(range(4), 2))
    tests = 0
    for charge in product((0, 1), repeat=4):
        if sum(charge) % 2 == 0:
            continue
        for z in product((0, 1), repeat=6):
            for v in range(4):
                old = sum(charge[:v]) + sum(b for b, (i, j) in zip(z, edges) if i < v <= j)
                star = charge[v] + sum(b for b, e in zip(z, edges) if v in e)
                new = sum(charge[:v+1]) + sum(b for b, (i, j) in zip(z, edges) if i <= v < j)
                assert (old + star - new) % 2 == 0
                if v == 3:
                    assert new % 2 == 1
                tests += 1
    print("prefix identities:", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    walks()
    fringes()
    prefix_charges()
    route = routing_record()
    connectivity(route)
    source = list(combinations(range(4), 2))
    routing = route["build"](source, 3)
    print("symbolic rows:", route["check_rows"](source, 3, routing))
    for target in (3, 4, 7, 8):
        complete(routing, target)
