"""Synthetic checks for the optional orientation-preserving construction."""

from collections import Counter
from itertools import product

K = 36
pairs = [(i, j) for i in range(4) for j in range(4)]
order = [None, *range(4)]
for i, j in pairs:
    order.extend((i, j))
assert len(order) == K+1
red = {t for t, g in enumerate(order) if g in (1, 2)}
ones = {t for t, g in enumerate(order) if g in (2, 3)}


def split(times):
    if times[0] == 0:
        return [times[:1], times[1:]]
    gaps = [i for i in range(1, len(times)) if times[i] != times[i-1]+1]
    if not gaps:
        return [times]
    cut = gaps[len(gaps)//2]
    return [times[:cut], times[cut:]]


def wave(times):
    """Build both rows for each new coordinate, counting fresh taps by layer."""
    taps, rows = [], []

    def tap(i, neg=False):
        assert 1 <= i <= K
        taps.append(i)
        return ('layer', len(taps)-1, neg)

    def build(a):
        assert a and tuple(sorted(set(a))) == a and a[0] >= 1 and a[-1] <= K
        if a[-1]-a[0]+1 == len(a):
            i, j = a[0], a[-1]
            f = ([tap(i-1)] if i > 1 else []) + [tap(j, True)]
            g = ([tap(i+1)] if i < K else []) + ([tap(j+2, True)] if j+1 < K else [])
            gate = 'interval'
        else:
            def children(shifted):
                out = []
                for b in split(shifted):
                    assert 1 <= len(b) < len(a)
                    out.append(tap(1, True) if b == (0,) else build(b))
                return out
            f = children(tuple(i-1 for i in a))
            g = children(tuple(i+1 for i in a if i < K))
            gate = 'union'
        assert len(f) <= 2 and len(g) <= 2
        rows.append((a, gate, f, g))
        return ('node', len(rows)-1, False)

    _, root, _ = build(tuple(sorted(times)))
    reads = Counter((kind, i) for _, _, f, g in rows for kind, i, _ in f+g)
    assert set(reads.values()) == {1} and ('node', root) not in reads
    assert len(reads) == len(taps)+len(rows)-1

    def evaluate(row, gate, t, low):
        bits = [(bool(t >= taps[i]) if kind == 'layer' else low[i]) ^ neg
                for kind, i, neg in row]
        if gate == 'interval':
            return bool(bits) and all(bits)
        return any(bits)

    for t in range(K):
        tail, head = [], []
        for a, gate, f, g in rows:
            head.append(evaluate(f, gate, t, tail))
            tail.append(evaluate(g, gate, t+1, head))
            assert head[-1] == (t+1 in a) and tail[-1] == (t in a)
            assert not evaluate(g, gate, 0, [False]*len(head))
        assert head[root] == (t+1 in times) and tail[root] == (t in times)
    return sum(len(r[2]) for r in rows), sum(len(r[3]) for r in rows), max(Counter(taps).values()), len(rows)


def schedule(sources, sinks):
    d = min(sinks)
    keep = set(range(1+d))
    for i in sources:
        for j in sinks:
            keep.add(5+2*(4*i+j))
    heads = {t+1 for t in keep}
    outgoing = keep - heads - {0}
    incoming = heads - keep
    assert 0 in keep and 1+d in incoming and 4 not in keep and K not in keep
    assert len(outgoing) == len(sources)*len(sinks) == len(incoming)-1
    assert {order[t] for t in outgoing} == sources
    assert {order[t] for t in incoming} == sinks
    assert {(order[t], order[t+1]) for t in outgoing} == set(product(sources, sinks))
    return outgoing, incoming


def old_edges(m, forward, backward):
    zero = (0,)*m
    assert forward(zero) != zero and backward(zero) == backward(forward(zero)) == zero
    return {(x, forward(x)) for x in product((0, 1), repeat=m)
            if backward(forward(x)) == x}


def controls():
    # Both colours, with a detached component.
    mixed = old_edges(3, lambda x: (x[0], 1, x[1]), lambda x: (x[0], x[2], 0))
    tails = {x for x, _ in mixed}
    heads = {y for _, y in mixed}
    assert tails - heads == {(0, 0, 0), (1, 0, 0)}
    assert heads - tails == {(0, 1, 1), (1, 1, 1)}
    assert schedule({1}, {2, 3}) == ({17, 19}, {3, 18, 20})

    # A single red sink.
    assert old_edges(2, lambda x: (1, x[0]), lambda x: (x[1], 0)) == {
        ((0, 0), (1, 0)), ((1, 0), (1, 1))}
    assert schedule(set(), {2}) == (set(), {3})

    # Eight-stage first exit with an illegal surviving tail.
    blue = old_edges(8, lambda x: (0, 1, x[1])+(0,)*5,
                     lambda x: (0, x[2])+(0,)*6)
    heads = {y for _, y in blue}
    sinks = heads - {x for x, _ in blue}
    assert sinks == {(0, 1, 1)+(0,)*5}
    naive = set(range(8)) - {1}
    assert {t+1 for t in naive} - naive == {1, 8}
    assert sum(a != b for a, b in zip(next(iter(sinks)), (0,)+(1,)*7)) == 5


if __name__ == '__main__':
    for name, a in [('colour', red), ('tail', ones)]:
        u, v, d, n = wave(a)
        print(name, 'reads F G', u, v, 'max layer taps', d, 'nodes', n)
    subsets = [{i for i in range(4) if mask >> i & 1} for mask in range(16)]
    count = 0
    for s, t in product(subsets, repeat=2):
        if t and (s or len(t) == 1):
            schedule(s, t)
            count += 1
    assert count == 229
    controls()
    print('oriented patterns', count, 'old controls', 3)
