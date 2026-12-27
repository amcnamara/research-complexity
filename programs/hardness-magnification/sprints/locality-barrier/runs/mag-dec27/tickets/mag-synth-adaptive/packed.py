"""Finite checks of the higher-arity guard, independent of a decision language."""

from itertools import combinations
from math import comb, isqrt


def trees(a, b):
    """Internal nodes in the tree of successive batches of up to b children."""
    assert a > 0 and b >= 2
    return (a - 1 + b - 2) // (b - 1)


def packed_guard(t, b, chunks, sizes):
    width = b // 2
    groups = t * chunks * width
    assert chunks >= 2 and b >= 2 and len(sizes) == groups and min(sizes) > 0
    N = sum(sizes)
    probes, flags, activities, label, bucket = [], [], [], [], []

    def gate(threshold, children):
        wire = N + len(probes)
        assert 2 <= len(children) <= b and all(k < wire for k in children)
        probes.append((threshold, children))
        return wire

    def tree(wires, group):
        while len(wires) > 1:
            layer = []
            for i in range(0, len(wires), b):
                children = wires[i:i+b]
                if len(children) < b and len(wires) > b:
                    layer.extend(children)
                    continue
                layer.append(gate(1, children))
                if group:
                    flags.append(gate(2, children))
            wires = layer
        return wires[0]

    begin = 0
    for a in sizes:
        raw = list(range(begin, begin+a))
        label.append(sum(1 << i for i in raw))
        activities.append(tree(raw, True))
        begin += a
    bucket_size = chunks * width
    for i in range(0, groups, bucket_size):
        bucket.append(sum(label[i:i+bucket_size]))
        blocks = [activities[j:j+width] for j in range(i, i+bucket_size, width)]
        for L, R in combinations(blocks, 2):
            flags.append(gate(2, L+R))
    guard = tree(flags, False)
    internal = sum(trees(a, b) for a in sizes)
    pairs = t * comb(chunks, 2)
    assert len(flags) == internal + pairs
    assert len(probes) == 2*internal + pairs + trees(internal + pairs, b)

    def trace(x):
        wires = [x >> i & 1 for i in range(N)]
        for d, children in probes:
            wires.append(int(sum(wires[i] for i in children) >= d))
        return wires

    z = trace(0)
    cols = zip(*(trace(1 << i) for i in range(N)))
    change = [sum((bit != z[j]) << i for i, bit in enumerate(col)) for j, col in enumerate(cols)]
    assert [change[j] for j in activities] == label
    assert all(sum(bool(m & c) for c in label) <= 1 for m in change)
    assert all((a & d) in (0, a, d) for a, d in combinations(change, 2))
    for x in range(1 << N):
        allowed = all((x & m).bit_count() <= 1 for m in bucket)
        values = trace(x)
        assert values[guard] == (not allowed)
        if allowed:
            assert values == [bit ^ bool(x & c) for bit, c in zip(z, change)]
    return N, groups, len(probes), sum(len(p) for _, p in probes)


def budgets():
    for n in range(256, 2049):
        N, s = 1 << n, n*n
        log = n.bit_length()-1
        h = (n+log-1)//log
        t = (s-4*h*(1 << log))//h
        step = 1 << (s.bit_length()-1)
        b = step**3
        layer, nodes = N//b, 0
        while layer > 1:
            nodes += layer
            layer = (layer+step-1)//step
        # Number of nonroot nodes in the packed tree.
        for width in (1+s+(n+s)+s*(3+2*(n+s)),
                      1+(s+1)*(2*(n+s).bit_length()+3)):
            Q = width * nodes + 1
            c = isqrt(Q//t)
            groups = t*c*(b//2)
            assert c >= 2 and groups <= N//b
            assert groups*groups*16 >= b*b*t*Q
            assert width*step <= 12*b
            # Sum of the internal-node bounds over all groups.
            internal = N//(b-1) + groups
            pairs = t*comb(c, 2)
            assert 2*internal + pairs + trees(internal+pairs, b) <= 4*Q


if __name__ == "__main__":
    budgets()
    print("both widths, dimensions 256 to 2048 passed")
    for layout in ((1, 2, 3, [2, 1, 4]), (1, 4, 2, [6, 2, 1, 1]),
                   (1, 5, 3, [1, 2, 1, 3, 1, 1]), (2, 4, 2, [1, 2]*4)):
        print("N, groups, queries, data pins", packed_guard(*layout))
