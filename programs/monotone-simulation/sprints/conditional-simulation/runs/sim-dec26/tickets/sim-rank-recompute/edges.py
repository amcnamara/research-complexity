"""Capacity checks for the first codegree pass and exact induced counts
on the guaranteed subgraph of its output. All tests are on fixed examples.
"""
from itertools import combinations_with_replacement
from math import comb


def upper(d):
    # a main, r remainder, f core prefix, c core cyclic, z stationary
    # or dummy, p and q matching endpoints, g matching prefix, l matching
    # private lists and singletons, b all private low/high sets, u/v supplies.
    H = 66*d
    size = dict(a=2*d, r=64*d, f=32*d, c=18*d, z=H-2, p=d, q=d,
                g=32*d, l=16*d+2, b=8*256*d, u=512*d, v=512*d)
    assert sum(size.values()) == 3304*d
    caps = {(i, j): 0 for i in size for j in size}
    for ij in ("aa ar af ac rr rf rc ff fc zz zp zq pq zg pg qg gg pl ql "
               "ba bp bq bf uf ug uv vr vc vz vl vb").split():
        i, j = ij
        caps[i, j] = size[j]-(i == j)
        caps[j, i] = size[i]-(i == j)
    caps["c", "r"] = caps["f", "r"] = 48*d
    caps["f", "f"] = 6*d-1
    caps["g", "g"] = 6*d-1+d//4
    caps["g", "z"] = 50*d-2
    caps["b", "f"] = 4*d

    def common(i, j):
        return sum(min(size[k]-(k == i)-(k == j),
                       caps[i, k]-(j == k), caps[j, k]-(i == k))
                   for k in size)

    # Overestimate which active edges survive T. Give them all S labels.
    kept = {(i, j) for i in size for j in size
            if caps[i, j] and common(i, j) >= H-2}
    large = {i for i in size if sum(caps[i, j] for j in size
                                   if (i, j) in kept) >= H-1}
    assert large == set("arzpq")
    assert all({i, j} <= set("ar") or {i, j} <= set("zpq")
               for i, j in kept if i in large and j in large)
    assert {i for i in size if ("p", i) in kept and ("q", i) in kept} == {"z"}
    # For the intended S-Z, S-P/Q, Z-Z and Z-P/Q edges, use h-1
    # vertices missing at most the hole and ten partner edges.
    assert d//4 >= 5 and H-2 >= 11


def edge_count(pop, rows):
    total = 0
    for i, w in enumerate(pop):
        if w:
            total += w*(sum(pop[j] for j in rows[i])-int(i in rows[i]))
    assert total % 2 == 0
    return total//2


def induced_step(h, pop, rows):
    # Vertices of each class are interchangeable. A self-neighbor class
    # means a clique, with the individual diagonal excluded.
    out = [set() for _ in rows]
    memo = {}
    for i, row in enumerate(rows):
        for j in row:
            if j < i:
                continue
            common = frozenset(row & rows[j])
            drop = tuple(x for x in (i, j) if x in common)
            key = common, drop
            if key not in memo:
                sub = [x if k in common else 0 for k, x in enumerate(pop)]
                for k in drop:
                    sub[k] -= 1
                assert min(sub) >= 0
                memo[key] = edge_count(sub, rows)
            if memo[key] >= comb(h-2, 2):
                out[i].add(j)
                out[j].add(i)
    return out


def lower(d, odd, r, moved):
    # Guaranteed edges after the first pass on an intact example.
    # Groups are S, C, bulk of Z, the two nonadjacent dummies, then
    # individual P and Q vertices with their actual moving partners.
    h, z = 8192*d+odd, 66*d-2
    s = h-66*d
    pop = [s, 66*d, z-2, 2]+[1]*(2*d)
    rows = [set() for _ in pop]

    def join(i, j):
        rows[i].add(j)
        rows[j].add(i)

    for i, j in combinations_with_replacement([0, 1], 2):
        join(i, j)
    for i, j in combinations_with_replacement([0, 2, 3], 2):
        if i != 3 or j != 3:
            join(i, j)
    for p in range(4, len(pop)):
        for i in [0, 2, 3]:
            join(i, p)
    want = [r.copy() for r in rows]
    for p in range(d):
        for i in range(r+(p in moved)):
            join(4+p, 4+d+(p+i) % d)
    second = induced_step(h, pop, rows)
    assert second == want
    target = comb(h, 2)+s*z+comb(z, 2)-1+2*d*(s+z)
    assert edge_count(pop, second) == target
    third = induced_step(h, pop, second)
    assert all(not row for row in third[4:])
    fourth = induced_step(h, pop, third)
    assert fourth[:2] == [{0, 1}, {0, 1}] and all(not row for row in fourth[2:])
    assert edge_count(pop, fourth) == comb(h, 2) < target
    return target


if __name__ == "__main__":
    tested = 0
    for d in range(48, 24*41, 24):
        upper(d)
    for d in (48, 72, 96, 144):
        for odd in [0, 1]:
            targets = set()
            for r in [d//4, 7*d//24]:
                p = 3*d//8
                for spent in (set(), {p-r, p, p+r}, set(range(d))):
                    targets.add(lower(d, odd, r, spent))
                    tested += 1
            assert len(targets) == 1
    print("first-pass bounds", 39, "second to fourth passes", tested)
    for m in (3, 4, 12, 2**17):
        h = 4*m
        pop = [m]*8
        rows = [set(range(8))-{i} for i in range(8)]
        assert h > 8 and edge_count(pop, rows) == 28*m*m
        assert induced_step(h, pop, rows) == rows
        assert induced_step(h, [h], [{0}]) == [{0}]
        d = 24*((8*m)//(24*16384))
        if d >= 48:
            assert comb(h+68*d-2, 2) < edge_count(pop, rows)
    print("multipartite false positives and preserved isolated cliques", 4)
