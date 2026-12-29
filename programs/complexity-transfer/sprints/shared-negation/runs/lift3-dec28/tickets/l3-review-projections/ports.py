"""Small raw-port tests. There is no expansion claim for the path used here."""
from collections import Counter
from itertools import product

N = 5
verts = range(N)
edges = range(N-1)
# An incidence is the index of the edge between consecutive vertices.
inc = [[e for e in edges if e <= v <= e+1] for v in verts]
ports = [(v, sum(1 << e for e, bit in zip(inc[v], bits) if bit))
         for v in verts for bits in product((0, 1), repeat=len(inc[v]))]
P = len(ports)
assert P == 16
regions = [tuple(range(s, s+3)) for s in range(N-2)]


def touch(v):
    return sum(1 << e for e in inc[v])


def internal(w):
    return sum(1 << e for e in edges if e in w and e+1 in w)


def row(x):
    return sum(1 << j for j, (v, z) in enumerate(ports) if x & touch(v) == z)


def column(y):
    word = 0
    for j, (v, z) in enumerate(ports):
        if sum((y >> (2*e + (z >> e & 1))) & 1 for e in inc[v]) % 2 == (v == 0):
            word |= 1 << j
    return word


def closure(seeds, up):
    flags = bytearray(1 << P)
    for x in seeds:
        flags[x] = 1
    for j in range(P):
        b = 1 << j
        for x in range(1 << P):
            if bool(x & b) == up:
                flags[x] |= flags[x ^ b]
    return flags


def partitions(start):
    if start == N:
        yield []
    for end in range(start+1, min(start+3, N)+1):
        for tail in partitions(end):
            yield [tuple(range(start, end))] + tail


def submasks(mask):
    x = mask
    while x:
        yield x
        x = (x-1) & mask
    yield 0


def supported():
    # Permit arbitrary local lists with at most one absent zero per block.
    # Singletons can be unused. Every cut incidence is forced to zero.
    words = set()
    mixed = set()
    for blocks in partitions(0):
        supports = {v: internal(w) for w in blocks for v in w}
        mask = sum(1 << j for j, (v, z) in enumerate(ports) if z & ~supports[v] == 0)
        for x in submasks(mask):
            missing = {v for j, (v, z) in enumerate(ports) if not z and not x >> j & 1}
            if all(len(missing.intersection(w)) <= 1 for w in blocks):
                words.add(x)
                if sorted(map(len, blocks)) == [2, 3]:
                    mixed.add(x)
    return words, mixed


def table(w, v=None):
    # Independent finite sumset computation. Dropping the crossing rows
    # is permitted only for the joint target, never for a single unit.
    mask = internal(w) if v is None else (1 << len(edges))-1
    ids = tuple(j for j, (u, _) in enumerate(ports) if u in w)
    goal = sum(1 << u for u in w) if v is None else 1 << v
    cols = [(1 << u) | ((z & mask) << N) for u, z in (ports[j] for j in ids)]
    out = []
    for x in range(1 << len(cols)):
        sums = {0}
        for i, a in enumerate(cols):
            if x >> i & 1:
                sums |= {s ^ a for s in sums}
        out.append(goal in sums)
    return ids, out


def local(test, x):
    ids, out = test
    return out[sum(((x >> j) & 1) << i for i, j in enumerate(ids))]


def check_closures():
    U = closure((row(a) for a in range(1 << len(edges))), True)
    V = closure((column(b) for b in range(1 << (2*len(edges)))), False)
    Q, mixed = supported()
    pos = closure((x for x in Q if U[x]), True)
    neg = closure((x for x in Q if V[x]), False)
    free = [table(w) for w in regions]
    unit = [[table(w, v) for w in regions if v in w] for v in verts]
    stats = Counter()
    for x in range(1 << P):
        a = all(local(t, x) for t in free)
        b = all(any(local(t, x) for t in tests) for tests in unit)
        assert not U[x] or a
        assert not neg[x] or not a
        assert not pos[x] or b
        assert not V[x] or not b
        assert not (U[x] and V[x])
        stats['positive adds'] += pos[x] and x not in Q
        stats['negative erasures'] += neg[x] and x not in Q
        stats['free accepts some full negatives'] += a and V[x]
        stats['unit misses some full positives'] += not b and U[x]
        stats['different-sized neighbors, positive'] += x in mixed and U[x]
        stats['different-sized neighbors, negative'] += x in mixed and V[x]
    assert min(stats.values()) > 0
    # Two absent zero stars in the SAME piece break the second implication.
    two = row(1)
    assert U[two] and two not in Q and not any(local(t, two) for t in unit[0])
    print('raw cube', 1 << P, 'supported', len(Q), 'up', sum(pos), 'down', sum(neg))
    print(dict(stats))
    return free + sum(unit, [])


if __name__ == '__main__':
    check_closures()
