"""Finite checks for the local T-join changes, in twelfths.

These only verify the incidence and weight identities in joins.md.
"""
from collections import Counter
from itertools import combinations, product

# A radius-five tree about the central T vertex. Its three Z neighbors
# are (0,), (1,) and (2,). Final leaves are beyond all modified edges.
vertices = {()}
neighbors = {(): set()}
edges = set()
for level in range(5):
    for u in [v for v in vertices if len(v) == level]:
        for i in range(2 if level else 3):
            v = u + (i,)
            vertices.add(v)
            neighbors[u].add(v)
            neighbors[v] = {u}
            edges.add((u, v))

def edge(u, v):
    return (u, v) if len(u) < len(v) else (v, u)

def update(assignment, u, v, weight):
    key = edge(u, v)
    assert key in edges
    assignment[key] = weight

def cut(nodes, allowed):
    return {(u, v) for u, v in allowed if (u in nodes) != (v in nodes)}

def test_patch(i, j):
    third = 3-i-j
    center = ()
    x = {e: 4 for e in edges}
    removed = {center}
    path = {center, (i,), (j,)}
    for a in [i, j]:
        u = (a,)
        removed.add(u)
        update(x, u, center, 0)
        for v in neighbors[u] - {center}:
            removed.add(v)
            update(x, u, v, 12)
            for w in neighbors[v] - {u}:
                update(x, v, w, 0)
    z = (third,)
    update(x, center, z, 12)
    for v in neighbors[z] - {center}:
        update(x, z, v, 6)
        for w in neighbors[v] - {z}:
            update(x, v, w, 3)
    fixed = {(u, v) for u, v in edges if u in removed or v in removed}
    assert len(removed) == 7 and len(fixed) == 15
    assert len(cut(removed, edges)) == 9
    assert all(x[e] in (0, 12) for e in fixed)
    assert all(x[e] == 12 for e in cut(path, edges))
    assert x[center, (i,)] == x[center, (j,)] == 0
    assert sum(x.values()) == 4*len(edges)
    t = {v for v in vertices if len(v) % 2 == 0}
    for v in removed:
        degree = sum(x[e]//12 for e in cut({v}, fixed))
        assert degree % 2 == (v in t)
    marked = t - removed
    for v in vertices - removed:
        if sum(x[e]//12 for e in cut({v}, fixed)) % 2:
            marked ^= {v}
    assert marked == t - removed | {z}
    rest = edges - fixed
    assert min(x[e] for e in rest) == 3
    test = {v for v in vertices - removed if len(v) < 5}
    deficient = {v for v in test if len(cut({v}, rest)) < 3}
    assert len(deficient) == 9
    assert all(len(cut({v}, rest)) == 2 for v in deficient)
    assert deficient & marked == {z}
    stats = Counter()
    for count in (1, 2, 3):
        for vs in combinations(test, count):
            nodes = set(vs)
            if sum(len(neighbors[v] & nodes) for v in vs) != 2*(count-1):
                continue  # induced connected subsets of a tree
            boundary = cut(nodes, rest)
            assert len(boundary) >= 2
            if len(boundary) <= 3:
                assert count <= 2
                stats['small'] += 1
                if len(nodes & marked) % 2:
                    stats['odd'] += 1
                    assert sum(x[e] for e in boundary) >= 12
    return stats

# The two elementary changes. Weight a vertex in Z by one, one in T
# by zero. A T singleton needs at least twelve twelfths of cut value.
for a, b in product((0, 1), repeat=2):
    if a == b == 1:  # Z--Z
        assert (a+b)*3 == (a+b)*4 - 2
    if a == 1 and b == 0:  # Z--T--T
        assert (a+b)*3 + 0*5 == (a+b)*4 + 0*4 - 1
        assert 3+5+4 == 12 and 5+4+4 >= 12
print('three patches', [dict(test_patch(i, j)) for i, j in combinations(range(3), 2)])

# The surplus identity for every subset of edges of the cube.
vs = range(8)
cube = [(u, v) for u, v in combinations(vs, 2) if (u ^ v).bit_count() == 1]
masks = [sum(1 << i for i, e in enumerate(cube) if v in e) for v in vs]
for f in range(1 << len(cube)):
    degrees = [(s & f).bit_count() for s in masks]
    zeros = sum(d % 2 == 0 for d in degrees)
    cost = sum(d for d in degrees if d % 2 == 0)
    excess = len(cube) - f.bit_count() - (len(vs) - degrees.count(3))
    assert 2*excess == zeros-cost
print('cube surplus identities', 1 << len(cube))
