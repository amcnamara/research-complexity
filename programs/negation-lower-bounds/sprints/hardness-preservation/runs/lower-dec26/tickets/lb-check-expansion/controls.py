"""Adverse certificates for the two finite assertions of lift.md.

Read only the unspliced host constructor from the pinned graphs.py.
All matching and Hall witnesses below are given explicitly.
"""
from collections import Counter
from hashlib import sha256
from itertools import product
from subprocess import check_output


def constructor():
    pin = "2f96ed89f1c5a3b22b2af637fe89772e3ea0d565"
    path = ("programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/"
            "tickets/lb-native-core/graphs.py")
    data = check_output(["git", "show", pin + ":" + path])
    assert sha256(data).hexdigest() == "6ed05c556583d105a609204ef4380c76f8620d47e7d1bd71b188b7d8a5a99083"
    body = data.decode().split("class Lift:", 1)[1].split("    def check(", 1)[0]
    space = {"Counter": Counter}
    exec(compile("class Lift:" + body, path, "exec"), space)
    return space["Lift"]


def edge(u, v):
    assert (u ^ v) & 1
    return (u, v) if u % 2 == 0 else (v, u)


def structure(g):
    """Supply the finite group and incidence hypotheses for every physical cut."""
    m = g.m
    base = {edge(*e) for e in g.fixed}
    host = {edge(*e) for edges in (g.fixed, g.off, g.opts, g.data) for e in edges}
    assert len(host) == 3*g.H and len(base) == 132*m + 10*g.h
    assert len(g.data) == m and len(g.opts) == 15*m
    assert set(Counter(v for e in host for v in e).values()) == {3}
    assert min(map(len, g.base)) == 2
    # The constructor checks every single-vertex deletion on the base.
    which = {v: (v//58) % m for v in range(116*m)}
    for path in g.paths.values():
        for i, v in enumerate(path):
            if i % 2 == 0 and i not in (0, len(path)-1):
                which[v] = which[path[i-1]]
            else:
                contact, = [u for u in g.base[v] if u < 116*m]
                which[v] = which[contact]
    assert set(which) == set(range(2*g.H))
    assert max(Counter(which.values()).values()) <= 132
    # Recover arcs from their actual endpoints, including edges whose
    # two labels coincide and multiple edges between the same labels.
    arcs = {(u, v) for u, v in base if u < 58*m <= v < 116*m and 2 <= (u//2) % 29 < 10}
    assert len(arcs) == 8*m
    assert len({x for e in arcs for x in e}) == 16*m
    assert Counter(which[u] for e in arcs for u in e) == Counter({i: 16 for i in range(m)})
    for i in range(m):
        start = 58*i
        seen, todo = {start}, [start]
        while todo:
            v = todo.pop()
            for u in g.base[v]:
                if which[u] == i and u not in seen and edge(u, v) not in arcs:
                    seen.add(u)
                    todo.append(u)
        assert seen == {u for u in which if which[u] == i}
    pairs = [(1 << which[u], 1 << which[v]) for u, v in arcs]
    checked = 0
    for mask in range(1, (1 << m)-1):
        n = mask.bit_count()
        out = sum(bool(mask & i) and not (mask & j) for i, j in pairs)
        assert 2*out >= min(n, m-n)
        checked += 1
    return checked


def matching(g):
    """Diagonal source, no optional edges. This is the least padded yes case."""
    diag = {e for e, (i, j) in enumerate(g.board) if i == j}
    assert len(diag) == g.h
    available = {edge(*e) for e in g.fixed} | {edge(*g.data[i]) for i in diag}
    cert = {(2*i, 2*i+1) for i in range(58*g.m)} | {edge(*g.data[i]) for i in diag}
    used = {v for e in cert for v in e}
    for path in g.paths.values():
        k, = [i for i, v in enumerate(path) if v in used]
        assert 0 < k < len(path)-1 and k % 2 == 0
        for part in (path[:k], path[k+1:]):
            cert.update(edge(a, b) for a, b in zip(part[::2], part[1::2], strict=True))
    assert cert <= available and len(cert) == g.H
    assert {v for e in cert for v in e} == set(range(2*g.H))


def deficient(g, source, rows):
    """Exhibit a deficient row set even with *every* optional edge present."""
    cols = {v for u, v in source if u in rows}
    assert len(cols) < len(rows)
    selected = g.fixed + g.opts + [g.data[k] for k, e in enumerate(g.board) if e in source]
    physical = set(range(58*g.m, 116*g.m, 2))
    for i in rows:
        physical.update(g.paths[2*i][::2])
    for j in cols:
        physical.update(g.paths[2*j+1][1::2])
    neighbors = {v for u, v in map(lambda e: edge(*e), selected) if u in physical}
    assert len(neighbors) < len(physical)


def hosts():
    build = constructor()
    deletions = cuts = yes = no = 0
    examples = [(1, [(0, 0)])]
    examples += [(h, [(0, j) for j in range(h)]) for h in (2, 8, 16)]
    # Upper triangular with a long first row and a superdiagonal.
    for h in (3, 4, 6):
        examples.append((h, [(0, j) for j in range(h)] +
                         [(i, j) for i in range(1, h) for j in range(i, min(i+2, h))]))
    for h, board in examples:
        m = len(board)
        moves = [[(i+j) % m for i in range(m)] for j in range(8)]
        g = build(h, board, moves, False)
        cuts += structure(g)
        deletions += 2*g.H
        deficient(g, set(), {0})
        no += 1
        if h > 1 and m == h:
            deficient(g, set(board), {h-1})
            no += 1
        else:
            matching(g)
            yes += 1
            for j in range(1, h-1):
                source = set(board) - {(j, j)}
                assert all(len(set(side)) == h for side in zip(*source))
                deficient(g, source, set(range(j, h)))
                no += 1
    return len(examples), deletions, cuts, yes, no


def long_path():
    # First row of a triangular source of side 3000 with all diagonal
    # edges and this full row. All source bits are zero. Take the strict
    # interior of that row path, all other vertices opposite.
    r = 3000
    interior = range(1, 2*r+2)
    links = sum(i % 2 for i in interior)
    assert len(interior) == 6001 and links == 3001
    assert 2*2244 < len(interior) <= (2+links)*2244
    return len(interior), 2, 2+links


def bands():
    # On a nested family every monotone answer is an initial string of
    # zeros and then ones. Bit c encodes threshold c, including constants.
    total = tuples = 0
    for m in range(1, 17):
        values = [(1 << (j+1))-1 for j in range(15*m+1)]
        for h in range(1, m+1):
            if h*h < m:
                continue
            base = 132*m + 10*h
            W = 7*(60*m+3*h)//3
            for a, gap in product(range(m+1), repeat=2):
                mid = 8*m-3*h-a
                assert 4*m <= mid <= 8*m
                for w in range(a, min(m, a+gap)+1):
                    low, high = mid+a-w, mid+a+gap-w
                    assert 0 <= low <= mid <= high <= 15*m
                    assert [base+w+j for j in (low, mid, high)] == [W, W+w-a, W+gap]
                    assert not (values[low] & ~values[mid])
                    assert not (values[mid] & ~values[high])
                    total += 15*m+2
                    tuples += 1
    return tuples, total


if __name__ == "__main__":
    print("long path (size, stripped boundary, actual boundary)", long_path())
    print("band tuples and threshold instances", bands())
    print("hosts, deletions, label cuts, matching and Hall witnesses", hosts())
