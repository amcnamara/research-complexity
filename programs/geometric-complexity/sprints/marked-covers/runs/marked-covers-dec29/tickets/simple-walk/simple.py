"""Print a simplicial three-manifold with an oriented simple edge cycle.

Read one JSON object with "tetrahedra" (quadruples) and "walk" (closed
vertex list). See construction.md for the input promise and PL proof.
"""

from collections import defaultdict
from itertools import combinations, permutations
import json
import sys

from cells import Mesh, fan, forward, oriented, path, reverse
from network import compile_walk, edge
from routeball import Ball


def circuit(edges):
    adj = defaultdict(list)
    for x, y in edges:
        adj[x].append(y)
        adj[y].append(x)
    assert all(len(vs) == 2 for vs in adj.values())
    out = [min(adj)]
    out.append(min(adj[out[0]]))
    while len(out) < len(adj):
        x, y = adj[out[-1]]
        out.append(y if out[-2] == x else x)
    assert out[0] in adj[out[-1]]
    return out


class Outside:
    """Cut off all vertices, then cut out disjoint used-edge tubes."""
    def __init__(self, m, tets, used):
        self.link = defaultdict(list)
        self.side = defaultdict(list)
        self.order = defaultdict(list)
        self.point = defaultdict(m.fresh)
        centers = defaultdict(m.fresh)
        for tet in tets:
            panels = defaultdict(set)
            for a, b in permutations(tet, 2):
                m.anchor = a
                e = edge(a, b)
                if e in used:
                    for c in sorted(set(tet)-{a, b}):
                        p = self.point[a, b, c]
                        panels['edge', e].add(p)
                        panels['link', a].add(p)
                        d, = set(tet)-{a, b, c}
                        panels['face', d].add(p)
                else:
                    p = self.point[a, b]
                    panels['link', a].add(p)
                    for d in set(tet)-{a, b}:
                        panels['face', d].add(p)
            tris = []
            for (kind, name), vs in panels.items():
                if kind == 'face':
                    m.anchor = min(set(tet)-{name})
                elif kind == 'link':
                    m.anchor = name
                else:
                    m.anchor = name[0]
                common = [vs & other for other in panels.values() if other is not vs]
                ring = circuit(tuple(sorted(both)) for both in common if len(both) == 2)
                assert len(vs) == len(ring)
                faces = fan(centers[tuple(sorted(ring))], ring)
                if kind == 'edge':
                    self.side[name].extend(faces)
                    self.order[name].append(tuple(sorted(set(tet)-set(name))))
                if kind == 'link':
                    self.link[name].extend(faces)
                tris.extend(faces)
            m.cone(tris)
        if used != set(self.side):
            raise ValueError("walk outside the triangulation")
        self.orders = {e: circuit(edges) for e, edges in self.order.items()}

    def rim(self, v, w):
        return [self.point[v, w, a] for a in self.orders[edge(v, w)]]


def align(annulus, p, r):
    rim = oriented(annulus)
    return reverse(r) if forward(p, rim) == forward(r, rim) else r


def sleeve(m, left, right, p, q, wall, r, s, ports=()):
    """One station or the inner/outer adapter, extending the given wall."""
    r = align(left, p, r)
    s = align(right, q, s)
    inner = m.strip(r, s)
    x = path(left, p[0], r[0], ports)
    y = path(right, q[0], s[0], ports)
    track = m.handle(left+right+wall+inner, [x+y[::-1]], ports)
    return r, s, inner, track


def build(tets, walk, emit, projection=None, *, force_network=False):
    """Emit tetrahedra through a callback. Return the closed simple cycle."""
    steps, arms, turns = compile_walk(walk)
    if not steps:
        for tet in tets:
            emit(tuple(tet))
            if projection is not None:
                projection.update((x, x) for x in tet)
        tri = next([v]+[x for x in t if x != v][:2]+[v]
                   for v in walk[:1] for t in tets if v in t)
        return tri
    used = {edge(a, b) for a, b in steps}
    m = Mesh(emit, projection)
    outside = Outside(m, tets, used)
    stacks = {}
    turn = {}
    for v, link in sorted(outside.link.items()):
        m.anchor = v
        if v not in arms:
            m.cone(link)
            continue
        openings = sorted(arms[v])
        rings = [[m.fresh() for _ in range(4)] for _ in openings]
        outer = [m.strip(outside.rim(v, w), r) for w, r in zip(openings, rings)]
        data = m.contour(link+sum(outer, []), rings)
        ball = Ball(m, arms[v], turns[v], [openings[j] for j in data[3]],
                    force_network=force_network)
        for i, j in turns[v]:
            turn[j] = ball.passage(i, j)
        holes = [ball.stations[w][0] for w in openings]
        joined = m.join(data, ball.hub, holes)
        for w, r, a, h, c in zip(openings, rings, outer, holes, joined):
            stacks[v, w] = [(None, a, r, None), (None, c, h, None)]+ball.stations[w][1]
        del ball

    trip = {}
    for a, b in sorted(used):
        m.anchor = a
        p, q = outside.rim(a, b), outside.rim(b, a)
        wall = outside.side[a, b]
        for x, y in zip(stacks[a, b], stacks[b, a], strict=True):
            i, f, r, u = x
            j, g, s, v = y
            assert i == j and (r is None) == (s is None)
            ports = () if i is None else (u, v)
            if r is None:
                center = m.cone(f+g+wall)
                strand = [u, center, v]
            else:
                p, q, wall, strand = sleeve(m, f, g, p, q, wall, r, s, ports)
            if i is not None:
                trip[i] = strand if steps[i] == (a, b) else strand[::-1]
    result = [trip[0][0]]
    for i in range(len(steps)):
        for part in (trip[i], turn[(i+1) % len(steps)]):
            assert part[0] == result[-1]
            result.extend(part[1:])
    assert result[0] == result[-1]
    assert len(set(result)) == len(result)-1 == 8*len(steps)-2*len(used)
    return result


def print_json(data, out):
    out.write('{"tetrahedra":[')
    first = True

    def sink(tet):
        nonlocal first
        if not first:
            out.write(",\n")
        first = False
        out.write("[%d,%d,%d,%d]" % tet)

    projection = {}
    mark = build(data["tetrahedra"], data["walk"], sink, projection)
    out.write('],"cycle":'+json.dumps(mark)+',"projection":')
    json.dump(list(projection.items()), out, separators=(",", ":"))
    out.write('}\n')


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print_json(json.load(sys.stdin), sys.stdout)
