"""Edge transports on the local re-triangulation and a based loop check.

Input edge label maps have key (u,v), u < v, and store transport from u
to v. These transports are in arbitrary vertex coordinates.
"""

from collections import Counter, defaultdict
from itertools import combinations, pairwise, permutations

from actions import ONE, Y, Z, inv, mul
from layout import rectangle
from triangle import patch, vertex


def value(labels, a, b):
    return labels[a, b] if a < b else inv(labels[b, a])


def path(labels, walk):
    g = ONE
    for a, b in pairwise(walk):
        g = mul(g, value(labels, a, b))
    return g


def rim_edges(tets):
    count = Counter(f for t in tets for f in combinations(t, 3))
    return {e for f, k in count.items() if k == 1 for e in combinations(f, 2)}


def potentials(rim, labels):
    """Integrate along the sphere starting at its least vertex."""
    adj = defaultdict(set)
    for a, b in rim:
        adj[a].add(b)
        adj[b].add(a)
    start = min(adj)
    u, todo = {start: ONE}, [start]
    while todo:
        a = todo.pop()
        for b in adj[a]:
            target = mul(u[a], value(labels, a, b))
            if b not in u:
                u[b] = target
                todo.append(b)
            elif u[b] != target:
                raise ValueError("nontrivial holonomy along a sector boundary")
    if len(u) != len(adj):
        raise ValueError("disconnected sphere data")
    return u


def extend(pieces, labels):
    """Fill old or new sector balls after restricting to their common spheres."""
    result = {}
    for tets in pieces:
        u = potentials(rim_edges(tets), labels)
        # Interior vertices in an old sector may choose arbitrary coordinates.
        for t in tets:
            for a, b in combinations(t, 2):
                g = mul(inv(u.get(a, ONE)), u.get(b, ONE))
                if result.setdefault((a, b), g) != g:
                    raise ValueError("inconsistent transports across a cut disk")
    return result


def old_path(data):
    """Path from p0 to the original back midpoint, around and back to p0."""
    ids = {v: i for i, v in enumerate(data["old_simplices"])}
    pole = (0, 0, -3)
    way = [pole, *rectangle(1), pole]
    walk = [ids[vertex(pole)]]
    for a, b in pairwise(way):
        edge = tuple(sorted(vertex(a) + vertex(b)))
        walk.extend((ids[edge], ids[vertex(b)]))
    assert len(walk)-1 == 2 + 64 + 2
    return walk


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    data = patch()
    pieces, poles = data["sectors"], data["positive_cycle"]
    rims = [rim_edges(tets) for tets in pieces]
    shared = {x for e in rims[0] & rims[-1] for x in e}
    walk = old_path(data)
    sym = list(permutations(ONE))
    # Vary the vertex coordinates. The drift between the two charts on
    # D0 is g, so we prescribe holonomy g up to the basepoint relabeling.
    for g in (ONE, mul(Z, Y), (1, 2, 3, 4, 0)):
        labels = {}
        for i, rim in enumerate(rims):
            u = {v: mul(g if i == 2 and v in shared else ONE, sym[v % 120])
                 for e in rim for v in e}
            for a, b in rim:
                t = mul(inv(u[a]), u[b])
                assert labels.setdefault((a, b), t) == t
        result = extend(pieces, labels)
        assert all(result[e] == a for e, a in labels.items())
        for tets in pieces:
            for t in tets:
                for a, b, c in combinations(t, 3):
                    assert mul(result[a, b], result[b, c]) == result[a, c]
        p = sym[poles[0] % 120]
        expected = mul(mul(inv(p), g), p)
        assert path(labels, walk) == path(result, poles) == expected
        assert path(labels, walk[::-1]) == path(result, poles[::-1]) == inv(expected)
        print("old and new", expected, "boundary edges", len(labels), "patch edges", len(result))
    e = min(labels)
    labels[e] = mul(labels[e], (1, 0, 2, 3, 4))
    try:
        extend(pieces, labels)
    except ValueError:
        print("rejected a changed sphere label")
        return
    raise AssertionError("accepted inconsistent boundary data")


if __name__ == "__main__":
    run()
