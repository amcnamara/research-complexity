"""Exact order of observed profiles under one-edge additions on small cubes."""
from itertools import combinations


def tails(v, pairs, graph):
    adj = [0]*v
    for i, (a, b) in enumerate(pairs):
        if graph >> i & 1:
            adj[a] |= 1 << b
            adj[b] |= 1 << a
    deg = list(map(int.bit_count, adj))
    L, R = adj[0] & ~3, adj[1] & ~3
    counts, edges = [graph & 1], []
    for t in range(v):
        high = sum(1 << x for x in range(2, v) if deg[x] >= t)
        both = L & R & high
        counts.extend((w & high).bit_count() for w in (L, R, L & R, L | R))
        edges.append(sum((adj[x] & both).bit_count() for x in range(2, v)
                         if both >> x & 1)//2)
    return tuple(counts), tuple(edges)


def relation(profiles):
    # A single fixed pair. A path can reset the realizing graph at each
    # equal profile. Upward closed subsets are exactly the monotone cuts.
    ids = {}
    for t in profiles:
        ids.setdefault(t, len(ids))
    values = list(ids)
    n = len(ids)
    nxt = [set() for _ in range(n)]
    for g, t in enumerate(profiles):
        h = g
        while h:
            bit = h & -h
            prev = ids[profiles[g ^ bit]]
            if prev != ids[t]:
                nxt[prev].add(ids[t])
            h -= bit
    reach = [0]*n
    for i in sorted(range(n), key=lambda i: sum(values[i]), reverse=True):
        reach[i] = 1 << i
        for j in nxt[i]:
            assert reach[j] and all(a <= b for a, b in zip(values[i], values[j]))
            reach[i] |= reach[j]

    upper = [(1 << n)-1]*n
    for column in zip(*values):
        exact = [0]*(max(column)+1)
        for i, x in enumerate(column):
            exact[x] |= 1 << i
        for x in range(len(exact)-1, 0, -1):
            exact[x-1] |= exact[x]
        for i, x in enumerate(column):
            upper[i] &= exact[x]
    assert all(a & ~b == 0 for a, b in zip(reach, upper))
    return values, ids, reach, upper



def small(v):
    pairs = list(combinations(range(v), 2))
    data = [tails(v, pairs, g) for g in range(1 << len(pairs))]
    old = [row+(js[0],) for row, js in data]
    new = [row+js for row, js in data]
    items, _, reach, upper = relation(new)
    count = sum(map(int.bit_count, reach))
    assert len(items) == len(set(old))
    print("v, graphs, distinct old = new, forced, extra coordinate comparisons",
          v, len(new), len(items), count, sum(map(int.bit_count, upper))-count)


def seven():
    """Evaluate each positive wire simultaneously on all 2^21 graphs."""
    v = 7
    pairs = list(combinations(range(v), 2))
    third = range(2, v)
    length = 1 << len(pairs)
    ones = (1 << length)-1
    x = {}
    for i, (a, b) in enumerate(pairs):
        block = 1 << i
        word = ((1 << block)-1) << block
        width = 2*block
        while width < length:
            word |= word << width
            width *= 2
        x[a, b] = x[b, a] = word

    def ge(bits, k):
        thresholds = [ones]+[0]*k
        for i, bit in enumerate(bits):
            for j in range(min(k, i+1), 0, -1):
                thresholds[j] |= bit & thresholds[j-1]
        return thresholds[k]

    entries = {(0, 1): x[0, 1]}
    for u in third:
        active = x[0, u] | x[1, u]
        for w in range(v):
            if w != u:
                entries[u, w] = active & x[u, w]
    assert len(entries) == 31
    at11 = ge(entries.values(), 11)
    at12 = ge(entries.values(), 12)
    # The circuit uses only positive wires. Each absent incidence on
    # the tie is detected by a threshold excluding that incidence.
    neg = {e: ge([val for k, val in entries.items() if k != e], 11) for e in entries}
    inactive = {u: neg[u, 0] | neg[u, 1] |
                ge([neg[u, w] for w in range(v) if w != u], 3) for u in third}
    none = ones
    for u, w in combinations(third, 2):
        none &= inactive[u] | inactive[w] | neg[u, w]
    circuit = at12 | (at11 & none)

    # Reference truth table on the raw degrees and raw common edges.
    high = {u: x[0, u] & x[1, u] &
            ge([x[u, w] for w in range(v) if w != u], 4) for u in third}
    hit = 0
    for u, w in combinations(third, 2):
        hit |= high[u] & high[w] & x[u, w]
    assert circuit == at12 | (at11 & ~hit)
    for i, e in enumerate(pairs):
        assert not ((circuit & ~x[e]) << (1 << i)) & ~circuit

    base = [(i, j) for i in [0, 1] for j in [2, 3, 4]]
    def number(edges):
        return sum(1 << pairs.index(p) for p in base+edges)
    a = number([(2, 3), (3, 5), (4, 5), (4, 6)])
    b = number([(3, 4), (2, 5), (3, 5), (4, 6)])
    row_a, ja = tails(v, pairs, a)
    row_b, jb = tails(v, pairs, b)
    assert row_a == row_b and ja[0] == jb[0] == 1
    assert [t for t in range(v) if ja[t] != jb[t]] == [4]
    assert ja[4] == 0 and jb[4] == 1
    assert (circuit >> a) & 1 and not (circuit >> b) & 1
    print("v, graphs, accepted, tested additions, two masks", v, length,
          circuit.bit_count(), length//2*len(pairs), a, b)


if __name__ == "__main__":
    for v in range(3, 7):
        small(v)
    seven()
