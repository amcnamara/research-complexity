"""Finite stress test of the rank-only branch obstruction. No lift is used."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb, prod

p, t, r, k, cap = 2, 3, 6, 2, 2
symbols = list(product(range(2), repeat=p))
tags = set(product(range(1, 5), repeat=p))
leaves = list(product(symbols, repeat=t))
nodes = {}
slots = {}
pool_size = Counter()
table = {}


def block(pool, event):
    if (pool, event) not in slots:
        # All blocks in a pool meet on one row. The rest have distinct names.
        start = pool_size[pool] + 2
        slots[pool, event] = frozenset([1, *range(start, start+2*r-1)])
        pool_size[pool] += 2*r-1
    return slots[pool, event]


def descend(prefix, loads, active, exposures):
    h = len(prefix)
    if h == t:
        table[prefix] = (active, exposures)
        return
    for x in symbols:
        pair = ()
        if any(x):
            for z in sorted(tags):
                other = tuple(a+b for a,b in zip(z,x))
                if other in tags and max(loads[z], loads[other]) < cap:
                    pair = (z, other)
                    break
            assert pair
        event = (h, x, pair)
        node = prefix+(x,)
        nodes[node] = event
        child = active.copy()
        for pool in (h, *pair):
            child[pool] = child.get(pool, frozenset()) | block(pool, event)
        descend(node, loads + Counter(pair), child, exposures + (event,))


descend((), Counter(), {}, ())
assert len(leaves) == len(table)
assert any(len(s) == 4*r-1 for a, _ in table.values() for s in a.values())
count = different = 0
for s, t_leaf in combinations_with_replacement(leaves, k):
    # The two copies in the special pool interpolate the same constant one.
    u, v = leaves.index(s)+1, leaves.index(t_leaf)+1
    for theta in (u, v):
        assert (u+v)*theta - theta**2 == u*v
    for node, event in nodes.items():
        h, x, pair = event
        chosen = {}
        for pool in (h, *pair):
            available = set(block(pool, event))
            for j in range(1, len(node)):
                past = nodes[node[:j]]
                if pool in past[2]:
                    available.difference_update(block(pool, past))
            for leaf in (s, t_leaf):
                active, recorded = table[leaf]
                if recorded[h] != event:
                    available.difference_update(active.get(pool, ()))
            assert len(available) >= r
            basis = sorted(available)[:r]
            assert prod(b-a for j, b in enumerate(basis) for a in basis[:j])
            chosen[pool] = basis
        for leaf in (s, t_leaf):
            active, recorded = table[leaf]
            erased = recorded[h] == event
            for pool in chosen:
                assert all((i in active.get(pool, ())) == erased for i in chosen[pool])
            y = leaf[h]
            if y == x and not erased:
                different += 1
            value = [0]*p if erased else list(y)
            if pair and not erased:
                for j in range(p):
                    value[j] += pair[0][j]-pair[1][j]
            assert value == [b-a for a,b in zip(x,y)]
        count += 1
assert different > 0
# Three distinct first-rectangle identifiers cannot all solve the quadratic test.
assert prod(b-a for b in (1,2,3) for a in range(b)) != 0
for m in (2, 3, 5, 9, 14):
    assert (4*m-1)**m >= 3*(4*m)**m//4
    for d in (1, 2, 3, 10, 100):
        width = 20*d
        j = width//d+1
        assert comb(2*width, j)*(2*width)**j*2**j <= (32*d*width)**j
print(len(leaves), 'leaves,', len(nodes), 'prefixes,', count, 'list checks,',
      different, 'matching symbols with different tags')
