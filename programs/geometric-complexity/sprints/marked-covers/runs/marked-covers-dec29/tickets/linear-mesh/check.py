"""Topology and resource checks on the actual printer. Run without -O."""

from collections import Counter, defaultdict
from io import StringIO
from itertools import combinations, pairwise
import json

from mesh import Page, Printer, adjacent, cycle, emit, key, path, tree

linear = adjacent("linear-diagram", "linear")


def sphere(triangles):
    """Check a connected closed surface with every vertex link a circle."""
    links = defaultdict(list)
    edges = Counter()
    for a, b, c in triangles:
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            links[x].append((y, z))
            edges[key((x, y))] += 1
    assert len(links) - len(edges) + len(triangles) == 2
    assert set(edges.values()) == {2}
    tree(edges, next(iter(links)))
    for pairs in links.values():
        tree(pairs, pairs[0][0])  # degrees two by the previous edge count


def closed(data):
    """Parse printed bytes. Test the full vertex links, and every based path."""
    buf = StringIO()
    emit(data, buf)
    out = json.loads(buf.getvalue())
    bare = {k: data[k] for k in data if k not in ("marks", "scores")}
    again = StringIO()
    emit(dict(bare, marks=[[1, -2]], scores=[113]), again)
    assert again.getvalue() == buf.getvalue()
    tets = set(map(key, out.pop("tetrahedra")))
    assert len(tets) == sum(1 for _ in Printer(Page(data)).tetrahedra())
    links = defaultdict(list)
    for tet in tets:
        assert len(set(tet)) == 4
        for i, v in enumerate(tet):
            links[v].append(tet[:i]+tet[i+1:])
    assert set(links) == set(range(len(links)))
    for triangles in links.values():
        sphere(triangles)
    edges = {key(e) for t in tets for e in combinations(t, 2)}
    tree(edges, out["base"])
    assert len(links)-len(edges)+len(tets) == 0  # two triangles per tet after gluing
    used = set()
    p = Page(data)
    for tag, i in out["ports"].items():
        rim = out["rims"][i]
        assert len(set(rim)) == 4 and not (used & set(rim))
        used.update(rim)
        v, z = divmod(rim[0], 6)
        stem = [6*x+5 for x in path(out["front_parent"], v)]
        stem += [6*v+h for h in range(4, z-1, -1)]
        walk = stem + rim[1:][::out["directions"][tag]] + stem[::-1]
        assert walk == p.based(tag)
        assert walk[0] == walk[-1] == out["base"]
        assert all(key(e) in edges for e in pairwise(walk))
    print("sphere links, tetrahedra, disjoint rims", len(links), len(tets), len(used)//4)


def check(data):
    p = Page(data)
    c, b = len(data["crossings"]), data["strands"]//2
    d = 2*(c+b)
    m = 5*d
    f = len(p.cells)
    assert len(p.rims) == m and len(p.ports) == 2*d
    assert len(p.lengths) == c+2 and sum(p.lengths) == 4*d+12*b
    assert f == 37*c+70*b-2*(c+2)-1
    assert max(Counter(v for cell in p.cells for v in cell).values()) <= 6
    assert len(set(v for r in p.rims for v in r)) == 4*m
    assert len(p.walls) == 4*m
    # Check all lane histories inclusively between successive literal crossings.
    assert sum(map(len, p.lanes)) == d
    for i, spans in enumerate(p.lanes, start=1):
        assert spans[0][0] == 0 and spans[-1][1] == c
        assert spans[0][2] == f"t{i}" and spans[-1][3] == f"b{i}"
        for (_, end, _, old), (start, _, new, _) in pairwise(spans):
            assert start == end+1
            j = abs(data["crossings"][end])
            assert j <= i <= j+1
            assert (old, new) == (f"x{end}N", f"x{end}W") if j == i else (
                (old, new) == (f"x{end}E", f"x{end}S"))
        assert all(a <= z and p.travel[u] == p.travel[v] for a, z, u, v in spans)

    stats = Counter()
    counts = []
    printer = Printer(p)
    for empty in (False, True):
        n = 0
        for apex, panels in printer.exterior(empty):
            tris = list(printer.triangles(panels))
            n += len(tris)
            stats[apex] += len(tris)
            for triangle in tris:
                stats.update(triangle)
        counts.append(n)
    assert counts[0] <= 176*f and counts[1] <= 56*f

    # Match the induced surface using the shared vertex names, including seams.
    boundary = Counter()
    nt = 0
    for t in printer.attachment():
        for block in t:
            for tet in block:
                nt += 1
                stats.update(map(printer.attach_id, tet))
                for triangle in combinations(tet, 3):
                    if max(triangle) < 4*m:
                        boundary[key(map(printer.attach_id, triangle))] += 1
    assert len(boundary) == 8*m
    assert boundary == Counter(key(tri) for wall in p.walls.values() for tri in wall)
    assert nt <= 64*m+192*(15+abs(p.writhe))
    assert max(stats.values()) <= 1552 and sum(stats.values()) == 4*(sum(counts)+nt)
    print("C b maxface w drilled empty cap total star",
          c, b, max(p.lengths), p.writhe, *counts, nt, sum(counts)+nt, max(stats.values()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    for n, word, period in (
        (2, [], 2), (4, [-2], 2), (6, [2, 4], 2), (2, [1, -1]*6, 4),
        (4, [2]*501, 2), (6, [2, 4] + [-5]*500, 2),
        (64, list(range(2, 64, 2)), 2), (4, [2, -2]*10+[2], 60),
    ):
        data = linear.replace(dict(strands=n, crossings=word, start_down=n), period)
        if len(data["crossings"]) <= 14:
            closed(data)
        check(data)
