"""Test moving many defects after releasing entire logical stars.

Contract the inside of each free connection to one address node. An
interior hit can reach this node by an edge path in the same tree.
"""
from collections import Counter, defaultdict
from itertools import combinations, product

V = set(range(8))
edges = [(i,(i+1)%8) for i in range(8)]+[(i,i+4) for i in range(4)]
E = set(range(12))
star = {v: sorted(i for i,(a,b) in enumerate(edges) if v in (a,b)) for v in V}
tuples = list(product(range(2), repeat=3))

def giant(active):
    left = V.copy()
    while left:
        side = {left.pop()}
        for _ in range(8):
            for i in active:
                if side.intersection(edges[i]):
                    side.update(edges[i])
        left -= side
        if len(side) > 4:
            return side
    return set()

def test(removed, selected, stats):
    kept = E-set(removed)
    dropped = {i for i in kept if set(edges[i]).intersection(selected)}
    after = giant(kept-dropped)
    if not after:
        stats['no_giant'] += 1
        return
    stats['sets'] += 1
    final = {i for i in kept-dropped if set(edges[i]) <= after}
    free = kept-final
    stats['extra'] += len(free-dropped)
    g = defaultdict(set)
    for i in free:
        for v in edges[i]:
            pos = star[v].index(i)
            for a in tuples:
                address_node = i,a[pos]
                g[v,a].add(address_node)
                g[address_node].add((v,a))
    while g:
        start = next(iter(g))
        part = {start}
        stack = [start]
        while stack:
            for v in g.pop(stack.pop()):
                if v not in part:
                    part.add(v)
                    stack.append(v)
        hit = {(i,j) for i,j in part if isinstance(j,int) and i in dropped}
        if not hit:
            continue
        for i,j in hit:
            assert (i,1-j) in part
        all_goals = [w for w in after if all((w,a) in part for a in tuples)]
        assert all_goals
        stats['free_components'] += 1
        stats['address_hits'] += len(hit)
        stats['goal_tuples'] += len(all_goals)*len(tuples)

s = Counter()
for n in range(5):
    for dead in combinations(E,n):
        before = giant(E-set(dead))
        if before != V:
            continue
        # Only select stars with at least two intact incidences.
        candidates = sorted(v for v in before if len(set(star[v])-set(dead)) >= 2)
        assert all(set(edges[i]).intersection(candidates) for i in E-set(dead))
        for t in (1,2,3):
            for choice in combinations(candidates,t):
                test(dead,choice,s)
assert s['extra'] and s['no_giant'] and s['address_hits']
print(dict(sorted(s.items())))

# If only one incident connection family is released, the letters
# can remain separated. Changing the selected dummy at one end alone
# does not join the different address nodes.
fibers = [{a for a in tuples if a[0] == j} for j in range(2)]
assert not fibers[0].intersection(fibers[1])
print('one-family control',list(map(len,fibers)))
