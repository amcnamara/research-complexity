"""Choose the switches and signed closures for a simplicial padded manifold.

Input on stdin (JSON): tetrahedra as 4-tuples of integer labels, tree as pairs,
root as a vertex label and weights as triples [u, v, signed integer]. Edges
are undirected. A missing weight is zero. Optional gap is in range(8).
Assumes the specified closed connected simplicial 3-manifold and spanning tree.
Output: root disk, contact indices for tree switches, and [u,v,ball,direction,
closure linking] for every chord u<v. Use zero for all other non-tree balls.
"""
from collections import defaultdict
from itertools import combinations, permutations
import json
import sys


class Forest:
    def __init__(self):
        self.parents = {}

    def root(self, v):
        parent = self.parents
        parent.setdefault(v, v)
        while v != parent[v]:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    def join(self, v, w):
        a, b = self.root(v), self.root(w)
        if a == b:
            return False
        self.parents[a] = b
        return True


def edge(a, b):
    return tuple(sorted((a, b)))


def left(p, a, b):
    return (0, p, (a, b))


def right(triangle, tetra):
    return (1, triangle, tetra)


def balls(tetrahedra):
    """Number tetrahedra in nested barycentric subdivision order, from zero."""
    for tetra in tetrahedra:
        for perm in permutations(tetra):
            flag = tuple(tuple(sorted(perm[:j])) for j in range(1, 5))
            for p in permutations(flag):
                yield (left(p[0], *sorted(p[:2], key=len)),
                       right(tuple(sorted(p[:3], key=len)), flag))


def crossing(e, face, t0, t1):
    """The first four steps from either port arrive at the common midpoint."""
    def half(v):
        triangle = (v, e, face)
        return [left(v, v, e), right(triangle, triangle + (t0,)),
                left(e, v, e), right(triangle, triangle + (t1,)),
                left(e, e, face)]
    u, w = ((x,) for x in e)
    return half(u) + half(w)[-2::-1]


def select(tetrahedra, tree, root, weights, gap=0):
    tetrahedra = [tuple(t) for t in tetrahedra]
    tree = {edge(a, b) for a, b in tree}
    weights = {edge(a, b): w for a, b, w in weights}
    if gap not in range(8):
        raise ValueError("gap must select one of the eight steps")
    cofaces, faces = defaultdict(list), defaultdict(set)
    for t in sorted(tuple(sorted(t)) for t in tetrahedra):
        for f in combinations(t, 3):
            cofaces[f].append(t)
            for e in combinations(f, 2):
                faces[e].add(f)
    original = Forest()
    if any(e not in faces or not original.join(*e) for e in sorted(tree)):
        raise ValueError("tree contains a missing edge or cycle")
    if any(original.root(x) != original.root(root) for e in faces for x in e):
        raise ValueError("tree must span the original graph from the root")
    if not weights.keys() <= faces.keys() - tree:
        raise ValueError("only chords may receive a weight")

    # Intern the two parts by their flag data. A full flag is a unique edge.
    index = {pair: i for i, pair in enumerate(balls(tetrahedra))}
    assert len(index) == 576 * len(tetrahedra)
    forest, switches, reserved = Forest(), set(), []

    def number(a, b):
        return index[(a, b) if a[0] == 0 else (b, a)]

    def take(a, b):
        if not forest.join(a, b):
            raise ValueError("cycle in the selected model")
        switches.add(number(a, b))

    # At each vertex choose a tree on face-tetrahedron incidences.
    for f, ts in sorted(cofaces.items()):
        if len(ts) != 2 or ts[0] == ts[1]:
            raise ValueError("closed simplicial manifold required")
        for x in f:
            v = (x,)
            e = edge(x, next(y for y in f if y != x))
            for t in ts:
                a, b = left(v, v, f), left(v, v, t)
                if forest.root(a) != forest.root(b):
                    m = right((v, f, t), (v, e, f, t))
                    take(a, m)
                    take(m, b)
    anchors = {}
    for e, fs in sorted(faces.items()):
        f = min(fs)
        t = cofaces[f][0]
        for x in e:
            v = (x,)
            port = left(v, v, e)
            m = right((v, e, t), (v, e, f, t))
            take(port, m)
            take(m, left(v, v, t))
            anchors.setdefault(x, port)
            assert forest.root(anchors[x]) == forest.root(port)

    used = set()
    for e in sorted(faces, key=lambda e: (e not in tree, e)):
        f = min(faces[e])
        path = crossing(e, f, *cofaces[f])
        assert len(set(path)) == 9 and used.isdisjoint(path)
        used.update(path)
        for j, (a, b) in enumerate(zip(path, path[1:])):
            if e not in tree and j == gap:
                reserved.append([*e, number(a, b), 1 if a[0] == 0 else -1,
                                 -weights.get(e, 0)])
            else:
                take(a, b)
    hub = anchors[root]
    assert all(forest.root(v) == forest.root(hub) for v in used)

    # Extend without changing the unique paths already on the model.
    for (a, b), i in index.items():
        if forest.join(a, b):
            switches.add(i)
    assert len(switches) + 1 == len(forest.parents)
    assert len({r[2] for r in reserved}) == len(reserved)
    assert all(r[2] not in switches for r in reserved)
    return {"root_disk": hub, "switches": sorted(switches), "reserved": reserved}


if __name__ == "__main__":
    print(json.dumps(select(**json.load(sys.stdin)), separators=(",", ":")))
