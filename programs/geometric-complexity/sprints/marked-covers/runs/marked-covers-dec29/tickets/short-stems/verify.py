"""Adverse checks for the short stems. Run with python3 -B verify.py."""

from collections import Counter, defaultdict, deque
from io import StringIO
from itertools import combinations, pairwise
import json
from types import SimpleNamespace

import stems
from stems import Ball, Routes, key, mesh, transport
from check import sphere
import actions

linear, r = actions.linear, actions.r


def boundary(ball):
    """Compare actual outer fans by vertex name. Test full subcomplex."""
    def exposed(tris):
        counts = Counter(map(key, tris))
        assert set(counts.values()) == {1, 2}
        return {t for t, k in counts.items() if k == 1}

    old = exposed(t for _, panels in ball.boxes for t in ball.old.triangles(panels))
    sphere(list(old))
    outside = {v for t in old for v in t}
    legal = {e for t in old for n in (2, 3) for e in combinations(t, n)}

    def bases():
        for apex, tris in ball.blocks():
            assert apex not in outside
            for tri in tris:
                face = key(outside.intersection(tri))
                assert len(face) < 2 or face in legal
                yield tri

    assert old == exposed(bases())
    return len(old)


def oriented(tets):
    """Two tetrahedra per face, connected dual and compatible orientations."""
    side = {}
    adj = defaultdict(list)
    for i, t in enumerate(tets):
        for j in range(4):
            face = t[:j]+t[j+1:]
            if face not in side:
                side[face] = (i, j)
            else:
                k, l = side[face]
                side[face] = None
                flip = (j+l+1) % 2
                adj[i].append((k, flip))
                adj[k].append((i, flip))
    assert all(x is None for x in side.values())
    parity = {0: 0}
    queue = deque([0])
    while queue:
        i = queue.popleft()
        for j, flip in adj[i]:
            if j not in parity:
                parity[j] = parity[i] ^ flip
                queue.append(j)
            assert parity[j] == parity[i] ^ flip
    assert len(parity) == len(tets)


def depths(parent, root=5):
    children = defaultdict(list)
    for v, a in parent.items():
        if a is not None:
            children[a].append(v)
    dist = {root: 0}
    queue = deque([root])
    while queue:
        v = queue.popleft()
        for w in children[v]:
            dist[w] = dist[v]+1
            queue.append(w)
    assert set(dist) == set(parent)
    return dist


def bounds(sizes):
    assert sum(sizes) <= 10*sizes[0] and sizes[-1] <= 2
    assert len(sizes)-1 <= 7*(sizes[0]-1).bit_length()
    return 4*(len(sizes)-1)+14


def closed(data):
    buf, alt = StringIO(), StringIO()
    stems.emit(data, buf)
    stems.emit(dict(data, marks=[[3, -1]], scores=[99], actions=[1, 2]), alt)
    assert buf.getvalue() == alt.getvalue()
    out = json.loads(buf.getvalue())
    p = mesh.Page(data)
    boundary_count = boundary(Ball(p))
    routes = Routes(out)
    tets = list(map(key, out.pop("tetrahedra")))
    assert len(tets) == len(set(tets))
    oriented(tets)
    edges = {e for t in tets for e in combinations(t, 2)}
    links = defaultdict(list)
    for tet in tets:
        assert len(set(tet)) == 4
        for i, v in enumerate(tet):
            links[v].append(tet[:i]+tet[i+1:])
    assert set(links) == set(range(len(links)))
    for triangles in links.values():
        sphere(triangles)
    assert len(links)+len(tets) == len(edges)
    peak = max(map(len, links.values()))
    assert peak <= 2080
    assert len(tets) <= 2560*len(p.cells)+64+64*len(p.rims)+192*(15+abs(p.writhe))
    assert all(key((a, b)) in edges for a, b in routes.parent.items() if b is not None)
    used = set()
    for tag, i in p.ports.items():
        ring = out["rims"][i]
        assert len(set(ring)) == 4 and used.isdisjoint(ring)
        used.update(ring)
        w = routes.geometric(tag)
        assert w[0] == w[-1] == out["base"] == 5
        assert all(key(e) in edges for e in pairwise(w))
        n = p.numbers[tag]
        assert routes.edge_walk([n, -n]) == w + w[-2::-1]
    print("sphere triangles, links, tets, max star, ports",
          boundary_count, len(links), len(tets), peak, len(p.ports))


def stress(data):
    p = mesh.Page(data)
    ball = Ball(p)
    out = ball.header()
    routes = Routes(out)
    dist = depths(routes.parent)
    old = depths(p.front, 0)
    limit = bounds(ball.sizes)
    assert max(dist[6*v+5] for v in range(p.vertices)) <= limit-4
    before, now = [], []
    for tag, i in p.ports.items():
        tip = p.rims[i][0]
        v, z = divmod(tip, 6)
        before.append(old[v]+5-z)
        stem = routes.stem(tag)
        assert stem[0] == 5 and stem[-1] == tip
        assert stem[-(6-z):] == list(range(6*v+5, tip-1, -1))
        now.append(len(stem)-1)
    assert max(now) <= limit
    print("C b F largest-face depth sum old new", len(data["crossings"]),
          data["strands"]//2, len(p.cells), max(p.lengths), len(ball.sizes)-1,
          sum(ball.sizes), max(before), max(now))
    return out


def belt(length):
    """Disk with length many nested 3-cycles. Check only its empty ball.

    No drilled passages. A dummy cycle count reserves unused cap indices.
    Every path from outside to the last ring in the page uses >= length edges.
    """
    cells = [(a, b, b+3, a+3) for i in range(length)
             for a, b in mesh.cycle([3*i, 3*i+1, 3*i+2])]
    cells.append(tuple(range(3*length, 3*length+3)))
    p = SimpleNamespace(cells=cells, vertices=3*length+3, boundary={0, 1, 2},
                        bands={}, walls={}, cuts={}, rims=[None]*4, writhe=0)
    ball = Ball(p)
    triangles = boundary(ball)
    dist = depths(ball.parents)
    assert max(dist[6*i+5] for i in range(p.vertices)) <= bounds(ball.sizes)-4
    print("nested cuts, boundary, layers, innermost path",
          length, triangles, len(ball.sizes)-1, dist[18*length+5])


def dictionaries():
    """Full raw edge table, normalized labels, and nontrivial fixed action."""
    data = dict(strands=6, crossings=r.expand(r.six(2, 3, 5)))
    p = mesh.Page(data)
    routes = Routes(Ball(p).header())
    g = actions.Group
    geom = actions.propagate(data, r.pairs(r.A, r.M, r.B))
    _, h, mu = transport.Transport(p, g, geom).boundary_values()
    assert h != g.one and g.mul(mu, r.power(h, 15)) == g.one
    table = stems.edge_table(p, g, geom, normalize_tree=False)
    assert stems.recover(routes, g, table) == geom
    assert transport.recover(p, g, table) == geom  # old front paths still present
    words = stems.literal(p)
    assert words.keys() == table.keys()
    alphabet = [geom[tag] for tag in routes.names]
    for e, word in words.items():
        assert r.read(alphabet, word) == table[e]
    longest = max(map(len, words.values()))
    del words
    parent = transport.normalize(g, table)
    assert stems.recover(routes, g, table) == geom
    assert transport.recover(p, g, table) == geom
    assert all(transport.directed(g, table, a, b) == g.one
               for b, a in parent.items() if a is not None)
    walk = [1, -22, 8, 10, -2, -1]
    assert transport.evaluate(g, table, routes.edge_walk(walk)) == r.read(alphabet, walk)
    count = 0
    for t in stems.tetrahedra(p):
        count += 1
        for a, b, c in combinations(sorted(t), 3):
            assert g.mul(table[a, b], table[b, c]) == table[a, c]
    assert len(table) == count + len(parent)
    print("S5 edges, max raw word, tetrahedra, based ports",
          len(table), longest, count, len(geom))


def slots():
    source = dict(strands=6, crossings=r.expand(r.six(30, 3, 5)))
    top = r.pairs(r.A, r.M, r.B)
    data = linear.replace(source, 60)
    out = json.loads(json.dumps(stress(data)))
    routes = Routes(out)
    values = actions.propagate(data, top)
    state = list(top)
    tested, active = 0, set()
    for j, a in enumerate(source["crossings"]):
        i = abs(a)-1
        for after in (False, True):
            if after:
                x, y = state[i:i+2]
                state[i:i+2] = (y, r.frame(x, y)) if a > 0 else (r.frame(y, r.inv(x)), x)
            for k, color in enumerate(state):
                tag = stems.original_port(out, j, k+1, after=after)
                assert values[tag] == color
                if k in (i, i+1):
                    assert tag not in active
                    active.add(tag)
                assert routes.geometric(tag)[0] == routes.geometric(tag)[-1] == 5
                tested += 1
    print("original cut readings, distinct active ends", tested, len(active))
    # On the expanded plat retain only the raw edges used by either family
    # of based loops. Cross-check their presence in the printed mesh as well.
    page = mesh.Page(data)
    needed = {key(e) for tag in page.ports for path in (routes.geometric, page.based)
              for e in pairwise(path(tag))}
    table = stems.edge_table(page, actions.Group, values, normalize_tree=False, retain=needed)
    assert table.keys() == needed
    assert stems.recover(routes, actions.Group, table) == values
    assert transport.recover(page, actions.Group, table) == values
    missing = needed.copy()
    count = 0
    for t in stems.tetrahedra(page):
        count += 1
        for e in combinations(sorted(t), 2):
            missing.discard(e)
    assert not missing
    print("expanded tets, used edges, S5 port labels", count, len(needed), len(values))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    closed(dict(strands=4, crossings=[2]))
    closed(linear.replace(dict(strands=2, crossings=[], start_down=2), 2))
    dictionaries()
    belt(1024)
    stress(dict(strands=4, crossings=[2]*501))
    for n, word in ((4, [2]*501), (6, [2, 4]+[-5]*500),
                    (64, list(range(2, 64, 2))+[2]*300)):
        stress(linear.replace(dict(strands=n, crossings=word, start_down=n), 2))
    slots()
