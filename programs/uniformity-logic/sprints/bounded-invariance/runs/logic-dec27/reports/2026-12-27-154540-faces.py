"""Cutoff controls for induced balls after two deletions. Requires NetworkX 3.5."""
from collections import Counter
from itertools import combinations, permutations
import networkx as nx

counts = Counter()


def ball(g, z, r):
    return set(nx.single_source_shortest_path_length(g, z, cutoff=r))


def connected_without(adj, removed):
    start = next(x for x in adj if x not in removed)
    seen = {start, *removed}
    todo = [start]
    while todo:
        v = todo.pop()
        for u in adj[v]:
            if u not in seen:
                seen.add(u)
                todo.append(u)
    return len(seen) == len(adj)


def certify(g, bip):
    assert len(g) >= 4 and not g.is_multigraph() and not nx.number_of_selfloops(g)
    assert all(g.degree(x) == 3 for x in g)
    if bip:
        assert nx.is_bipartite(g)
    ok, rotation = nx.check_planarity(g)
    assert ok
    adj = {v: tuple(g[v]) for v in g}
    for j in range(3):
        for cut in combinations(adj, j):
            assert connected_without(adj, cut)
            counts["vertex sets deleted"] += 1
    return rotation


def missing(rot, old):
    # Restrict the rotation, retaining the order of skipped incidences.
    darts = {(a, b) for a in old for b in rot[a] if b in old}
    groups = []
    while darts:
        first = dart = min(darts)
        ends = []
        while True:
            darts.remove(dart)
            a, b = dart
            row = list(rot.neighbors_cw_order(b))
            i = row.index(a)
            for j in range(1, 4):
                c = row[(i+j) % 3]
                if c in old:
                    dart = b, c
                    break
                ends.append(b)
            if dart == first:
                break
        if ends:
            groups.append(ends)
    return groups


def patch(h, ends, bip):
    s = len(ends)
    assert s >= 3
    first = max(h) + 1
    ring = list(range(first, first + (2 if bip else 1) * s))
    nx.add_cycle(h, ring)
    if bip:
        assert s % 3 == 0
        for i in range(s):
            h.add_edge(ring[2*i+1], first + 2*s + i//3)
    h.add_edges_from(zip(ends, ring[::2] if bip else ring, strict=True))


def join(g, x, h, y, order=(0, 1, 2)):
    shift = max(g) + 1
    c = nx.compose(g, nx.relabel_nodes(h, lambda v: v + shift))
    a, b = sorted(g[x]), sorted(h[y])
    c.remove_nodes_from([x, y+shift])
    c.add_edges_from((a[i], b[j]+shift) for i, j in enumerate(order))
    assert len(c) == len(g) + len(h) - 2
    return c, shift


def filler(n):
    assert n >= 12 and n % 2 == 0
    if n % 4 == 0:
        return nx.circular_ladder_graph(n//2)
    f, _ = join(nx.cubical_graph(), 0, nx.circular_ladder_graph((n-6)//2), 0)
    return nx.convert_node_labels_to_integers(f)


def preserved(g, z, h, offset, r):
    a = ball(g, z, r)
    assert {x+offset for x in a} == ball(h, z+offset, r)
    assert all(g.has_edge(x,y) == h.has_edge(x+offset,y+offset)
               for x,y in combinations(sorted(a), 2))
    # Simultaneous unary refinement using equality, adjacency and nonadjacency.
    if len(g) - len(ball(g,z,r-1)) < 5:
        return
    assert len(h) - len(ball(h,z+offset,r-1)) >= 5
    colors = [{x:int(x == root) for x in graph}
              for graph,root in [(g,z), (h,z+offset)]]
    for _ in range(r-1):
        shared = {}
        new = []
        for graph, col in zip((g,h), colors):
            labels = {}
            for x in graph:
                key = (col[x], frozenset(col[y] for y in graph[x]),
                       frozenset(col[y] for y in graph if y != x and y not in graph[x]))
                labels[x] = shared.setdefault(key, len(shared))
            new.append(labels)
        colors = new
    assert colors[0][z] == colors[1][z+offset]
    counts["root comparisons"] += 1


def test(g, bip):
    rot = certify(g, bip)
    for z in sorted(g)[:5]:
        for r in range(1, 5):
            a = ball(g,z,r)
            if len(a) == len(g):
                continue
            h = g.subgraph(a).copy()
            groups = missing(rot, a)
            assert sum(map(len, groups)) == nx.cut_size(g,a) <= len(a)+2
            counts["multiple occupied faces"] += int(len(groups)>1)
            for face in groups:
                assert len(set(face)) >= 3
                counts["repeated-end faces"] += int(len(set(face)) < len(face))
                patch(h, face, bip)
            assert len(h) <= (10 if bip else 6) * 2**r - 2
            certify(h, bip)
            preserved(g,z,h,0,r)
            counts["bipartite" if bip else "plain"] += 1
            if z != min(g) or r > 3:
                continue
            x, y = sorted(set(h)-a)[:2]
            for perm in permutations(range(3)):
                c, shift = join(h, x, h, x, perm)
                # Delete a second exterior vertex, possibly incident with the join.
                c, _ = join(c, y, filler(14), 0)
                assert len(c) == 2*len(h) + 10
                certify(c, bip)
                preserved(g,z,c,0,r)
                preserved(g,z,c,shift,r)
                counts["double joins"] += 1


def adverse():
    # The radius-one ball in the cube has cyclic ends a,a,b,b,c,c.
    ends = [1,1,2,2,3,3]
    h = nx.star_graph(3)
    for triple in [ends[:3], ends[3:]]:
        patch(h, triple, True)
    assert nx.check_planarity(h)[0] and nx.is_bipartite(h)
    assert all(h.degree(x)==3 for x in h)
    assert not connected_without(dict(h.adj), (0,2))
    w = nx.star_graph(3)
    patch(w, ends, True)
    certify(w, True)
    assert len(w) == len(h) == 18
    counts["split face broken"] += 1


if __name__ == "__main__":
    adverse()
    for n in range(12, 45, 2):
        f = filler(n)
        assert len(f) == n
        certify(f, True)
        counts["fillers"] += 1
    for g in [nx.circular_ladder_graph(i) for i in (4,6,8,10)] + [filler(14),filler(22)]:
        test(g, True)
    for g in [nx.circular_ladder_graph(i) for i in (3,5,7,9)] + [
            nx.dodecahedral_graph(), nx.truncated_tetrahedron_graph(), nx.truncated_cube_graph()]:
        test(g, False)
    # At radius three from 1 there are two occupied faces with 6 and 3 ends.
    cube = nx.circular_ladder_graph(4)
    pair, _ = join(cube, 0, cube, 0)
    triple, _ = join(pair, 6, cube, 0)
    disks = missing(nx.check_planarity(triple)[1], ball(triple,1,3))
    assert sorted(map(len,disks)) == [3,6]
    for bip in (True, False):
        test(triple, bip)
    print(dict(counts))
