"""Local checks of the six-state obstruction and simultaneous arc releases."""
from itertools import product, combinations
from collections import Counter
from math import prod

labels = range(3)
pairs = list(combinations(labels, 2))
steps = [(a, i) for a in pairs for i in a]
# For each pair output one of its sides. A triple picks the isolated label
# or both remaining labels. Count actual decreases on shared arguments.
changes = Counter()
for bits in product((0, 1), repeat=6):
    old = {a: {a[b]} for a, b in zip(pairs, bits)}
    new = {i: {i} if bits[3+i] else set(labels) - {i} for i in labels}
    changes[sum(bool(old[a] - new[i]) for a, i in steps)] += 1
assert min(changes) == 1 and sum(changes.values()) == 64
print("six-state drop counts:", sorted(changes.items()))


def local_tables(state, c):
    # Both incident cycle edges have the same state. A link stays full.
    return {(u, v, z) for u in labels for v in labels for z in labels
            if state[u] >= 0 and state[v] >= 0 and state[u] ^ state[v] ^ (z != 0) == c}


for a, i in steps:
    pair = tuple(a.index(z) if z in a else -1 for z in labels)
    triple = tuple(int(z == i) for z in labels)
    for c in range(2):
        assert local_tables(pair, c) < local_tables(triple, c)
        assert local_tables(triple, c) == local_tables(tuple(1 - x for x in triple), c)


# Triangle of owners, four sockets each. The reserved socket 1 is interior
# to the two-edge arc from 0 to 2. The complement goes through socket 3.
edges = []
for v in range(3):
    edges.extend([(4*v + j, 4*v + (j+1) % 4) for j in range(4)])
edges.extend([(4*v + 2, 4*((v+1) % 3)) for v in range(3)])
stars = [[e for e, ends in enumerate(edges) if v in ends] for v in range(12)]


def records(released):
    domains = [{0, 1} if e >= 12 or e % 4 >= 2 or released[e // 4] else {0}
               for e in range(15)]
    records = []
    for v, star in enumerate(stars):
        pts = {a for a in product(*(domains[e] for e in star)) if sum(a) % 2 == (v == 0)}
        assert pts
        for j, e in enumerate(star):
            assert {a[j] for a in pts} == domains[e]
        relative = int(any(len(domains[e]) == 2 for e in star))
        assert len(pts) * (1 + relative) == prod(len(domains[e]) for e in star)
        records.append(pts)
    # Enumerate the support of a relative odd witness, suppressing
    # isolated sockets which have no effective incidence.
    active = [v for v, l in enumerate(stars) if any(len(domains[e]) == 2 for e in l)]
    witnesses = []
    for bits in product((0, 1), repeat=len(active)):
        signs = dict(zip(active, bits))
        if not signs[0]:
            continue
        if all(len(domains[e]) == 1 or signs[x] == signs[y] for e, (x, y) in enumerate(edges)):
            witnesses.append(bits)
    assert witnesses == [(1,) * len(active)]
    return records


cube = {b: records(b) for b in product((0, 1), repeat=3)}
moves = 0
for b, y in product(cube, repeat=2):
    if sum(y) != sum(b)+1 or not all(i <= j for i, j in zip(b, y)):
        continue
    assert all(x <= z for x, z in zip(cube[b], cube[y]))
    i = next(i for i in range(3) if y[i] > b[i])
    assert cube[b][4*i+1] == {(0, 0)} and cube[y][4*i+1] == {(0, 0), (1, 1)}
    moves += 1
print("matched releases:", len(cube), "configurations,", moves, "simultaneous moves")
