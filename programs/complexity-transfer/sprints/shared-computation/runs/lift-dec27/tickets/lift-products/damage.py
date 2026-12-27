"""First hits after deleting logical connections, at M=2 on H_1.

Each address tree has tuple vertices as its actual leaves. Subdivide
every wire once to include interior hits. Enumerate local address
choices, which suffice because the map is linear in every table bit.
"""
from collections import Counter, defaultdict
from itertools import combinations, count, product

m = 2
vertices = set(range(8))
edge = [(v, (v+1) % 8) for v in range(8)] + [(v, v+4) for v in range(4)]
all_edges = set(range(len(edge)))
star = {v: [e for e in all_edges if v in edge[e]] for v in vertices}
ids = count()
tuples = {(v, a): next(ids) for v in sorted(vertices) for a in product(range(m), repeat=3)}
trees = defaultdict(list)

def branch(leaves, key):
    if len(leaves) == 1:
        return leaves[0]
    root = next(ids)
    mid = len(leaves)//2
    for part in leaves[:mid], leaves[mid:]:
        trees[key].append((root, branch(part, key)))
    return root

for e in sorted(all_edges):
    for j in range(m):
        key = e, j
        ends = []
        for v in edge[e]:
            leaves = [z for (u,a), z in tuples.items() if u == v and a[star[v].index(e)] == j]
            ends.append(branch(leaves, key))
        trees[key].append(tuple(ends))
n = len({v for links in trees.values() for pair in links for v in pair})
assert n == 8*(4*m**3-3*m)
wire_count = sum(map(len, trees.values()))
assert wire_count == 3*n//2
assert wire_count-4*m == 48*m**3-40*m

adj = {}
seen_wires = set()
for key, links in trees.items():
    g = defaultdict(set)
    for u, v in links:
        assert u != v
        mid = next(ids)
        for end in u,v:
            assert (end,mid) not in seen_wires
            seen_wires.add((end,mid))
            g[mid].add(end)
            g[end].add(mid)
    assert len(g) == 2*len(links)+1
    assert {v for v in g if len(g[v]) == 1} <= set(tuples.values())
    adj[key] = g
for a, b in combinations(adj, 2):
    assert set(adj[a]) & set(adj[b]) <= set(tuples.values())

# For each goal tuple tabulate endpoint incidence along every path to it.
def boundaries(g, goal):
    mask = {}
    stack = [(goal, -1, 0)]
    while stack:
        v, p, z = stack.pop()
        assert v not in mask
        mask[v] = z
        stack.extend((w, v, z ^ (1<<v) ^ (1<<w)) for w in g[v] if w != p)
    assert len(mask) == len(g)
    return mask

paths = {(key,goal): boundaries(g, goal) for key,g in adj.items()
         for goal in g if goal in tuples.values()}

def giant(kept):
    unseen = vertices.copy()
    while unseen:
        part = {unseen.pop()}
        for _ in range(7):
            for i in kept:
                if part.intersection(edge[i]):
                    part.update(edge[i])
        if len(part) > 4:
            return part
        unseen -= part
    return set()

def center(v, addresses):
    return tuples[v, tuple(addresses.get(f, 0) for f in star[v])]

stats = Counter()
for count_lost in range(4):
    for lost in combinations(all_edges, count_lost):
        stats['initial'] += 1
        kept = all_edges.difference(lost)
        before = giant(kept)
        assert before
        candidates = {i for i in kept if set(edge[i]) <= before}
        for e in candidates:
            after = giant(kept-{e})
            if not after:
                assert count_lost == 3
                stats['no_strict_giant'] += 1
                continue
            assert after <= before
            targets = set(edge[e]) & after
            assert targets
            stats['bridge' if len(targets) == 1 else 'both'] += 1
            live = {i for i in candidates-{e} if set(edge[i]) <= after}
            for j in range(m):
                for w in targets:
                    vary = sorted(live.intersection(star[w]))
                    for values in product(range(m), repeat=len(vary)):
                        address = dict(zip(vary,values))
                        address[e] = j
                        goal = center(w, address)
                        for hit, delta in paths[(e,j),goal].items():
                            assert ((1<<hit) ^ delta) == 1<<goal
                            stats['charge'] += 1
                            stats['empty'] += (hit == goal)
                            stats['other_tuple'] += hit in tuples.values() and hit != goal
                # Check each possible supporting pair of selected centers.
                for f in live:
                    u,v = edge[f]
                    vary = sorted(live.intersection(star[u]+star[v]))
                    for values in product(range(m), repeat=len(vary)):
                        address = dict(zip(vary,values))
                        address[e] = j
                        a, b = center(u,address), center(v,address)
                        delta = paths[(f,address[f]),a][b]
                        assert delta == (1<<a) ^ (1<<b)
                        stats['data'] += 1
assert all(stats[name] for name in ['bridge','other_tuple','empty','no_strict_giant'])
print('tuple network vertices, wires',n,wire_count)
print(dict(sorted(stats.items())))
