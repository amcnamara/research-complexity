"""Test the local three-edge replacement against the published prism templates."""

from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path
import runpy
from subprocess import check_output
from tempfile import TemporaryDirectory

from triangle import patch, sectors, vertex, POLES


PIN = "0b11c8d638ede05f612345783e455e955aa9975e"


def published(relative):
    d = Path(__file__).resolve().parent
    src = check_output(["git", "show", f"{PIN}:../{relative}"], cwd=d)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / Path(relative).name
        path.write_bytes(src)
        return runpy.run_path(str(path))


def boundary(tets):
    faces = Counter(f for tet in tets for f in combinations(tet, 3))
    assert set(faces.values()) == {1, 2}
    return {f for f, count in faces.items() if count == 1}


def old_surface(block, mesh, ids):
    # Cancel actual tetrahedron faces before flagging the boundary.
    tets = [tuple(sorted(t)) for c in block for p in mesh["prisms"](*c, "x")
            for t in mesh["tetrahedra"](p)]
    assert len(tets) == 72 * len(block)
    assert all(mesh["det"](t) for t in tets)
    return {tuple(sorted((ids[(p,)], ids[tuple(sorted((p, q)))], ids[f])))
            for f in boundary(tets) for p, q, _ in permutations(f)}


def graph_connected(edges):
    adj = defaultdict(set)
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    todo = [next(iter(adj))]
    reached = set()
    while todo:
        v = todo.pop()
        if v not in reached:
            reached.add(v)
            todo.extend(adj[v] - reached)
    assert reached == set(adj)


def cycle_or_interval(edges, ends):
    graph_connected(edges)
    degrees = Counter(v for e in edges for v in e)
    assert all(d in (1, 2) for d in degrees.values())
    assert sum(d == 1 for d in degrees.values()) == ends


def check_mesh(tets, outer, chi):
    assert len(set(tets)) == len(tets)
    assert all(tuple(sorted(set(t))) == t and len(t) == 4 for t in tets)
    assert boundary(tets) == outer
    vertex_links, edge_links = defaultdict(list), defaultdict(list)
    outer_edges = {e for f in outer for e in combinations(f, 2)}
    outer_vertices = {v for e in outer_edges for v in e}
    for t in tets:
        for v in t:
            vertex_links[v].append(tuple(j for j in t if j != v))
        for e in combinations(t, 2):
            edge_links[e].append(tuple(j for j in t if j not in e))
    graph_connected(edge_links)
    for e, link in edge_links.items():
        cycle_or_interval(link, 2 if e in outer_edges else 0)
    # The edge checks make each vertex link a surface. Check the sphere
    # or disk by connectedness, boundary components and Euler characteristic.
    for v, link in vertex_links.items():
        edges = Counter(e for f in link for e in combinations(f, 2))
        graph_connected(edges)
        vertices = {w for e in edges for w in e}
        assert len(vertices) - len(edges) + len(link) == (1 if v in outer_vertices else 2)
        rim = [e for e, k in edges.items() if k == 1]
        if v in outer_vertices:
            cycle_or_interval(rim, 0)
        else:
            assert not rim
    faces = {f for t in tets for f in combinations(t, 3)}
    assert len(vertex_links) - len(edge_links) + len(faces) - len(tets) == chi
    return max(map(len, vertex_links.values()))


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    data = patch()
    mesh = published("dense-loops/mesh.py")
    blocks, pieces = sectors(), data["sectors"]
    assert list(map(len, blocks)) == [40, 80, 40]
    ids = {v: i for i, v in enumerate(data["old_simplices"])}
    surfaces = [old_surface(block, mesh, ids) for block in blocks]
    poles = data["positive_cycle"]
    assert poles[:3] == [ids[vertex(v)] for v in POLES] and poles[0] == poles[-1]
    assert len(set(poles)) == 3
    for i, (a, b) in enumerate(zip(poles, poles[1:])):
        tets = pieces[i]
        check_mesh(tets, surfaces[i], 1)
        assert all(a in t for t in tets)
        assert any(b in t for t in tets)
        assert not any({a, b} <= set(f) for f in surfaces[i])
        shared = surfaces[i-1] & surfaces[i]
        assert a in {v for f in shared for v in f}
        assert b not in {v for f in shared for v in f}
        # Intersection as abstract simplicial complexes, including lower faces.
        for size in (1, 2, 3):
            left, right = ({s for t in piece for s in combinations(t, size)}
                           for piece in (pieces[i-1], tets))
            assert left & right == {s for f in shared for s in combinations(f, size)}
    all_tets = [t for piece in pieces for t in piece]
    outer = set(data["outer"])
    assert outer == old_surface(set.union(*blocks), mesh, ids)
    assert not any(set(poles) <= set(t) for t in all_tets)
    assert not set(poles).intersection(v for f in outer for v in f)
    max_star = check_mesh(all_tets, outer, 0)
    print("vertices", len(ids), "outer", len(outer), "tets", len(all_tets),
          "max patch star", max_star)
    print("balls", list(map(len, pieces)), "edge loop", poles)


if __name__ == "__main__":
    run()
