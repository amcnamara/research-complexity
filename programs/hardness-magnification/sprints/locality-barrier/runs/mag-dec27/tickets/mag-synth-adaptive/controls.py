"""Finite trace and counting controls. No MCSP decision procedure."""

from itertools import combinations, product
from math import comb, isqrt


def network(buckets):
    """Bucket sizes are lists of group sizes. Wires 0 to N-1 are raw."""
    t, q = len(buckets), len(buckets[0])
    N = sum(map(sum, buckets))
    assert t and q >= 2 and all(len(row) == q and min(row) > 0 for row in buckets)
    gates, conflicts, groups, by_bucket, labels = [], [], [], [], []

    def add(op, u, v):
        w = N + len(gates)
        assert u < w and v < w
        gates.append((op, u, v))
        return w

    def reduce_or(pins, group=False):
        while len(pins) > 1:
            keep = []
            for i in range(0, len(pins)-1, 2):
                u, v = pins[i:i+2]
                if group:
                    conflicts.append(add("&", u, v))
                keep.append(add("|", u, v))
            if len(pins) % 2:
                keep.append(pins[-1])
            pins = keep
        return pins[0]

    offset = 0
    for row in buckets:
        active, domain = [], []
        for size in row:
            block = list(range(offset, offset+size))
            offset += size
            domain.extend(block)
            groups.append(sum(1 << i for i in block))
            w = reduce_or(block, group=True)
            active.append(w)
            labels.append(w)
        by_bucket.append(domain)
        conflicts.extend(add("&", a, b) for a, b in combinations(active, 2))
    assert len(conflicts) == N - t*q + t*comb(q, 2)
    guard = reduce_or(conflicts)
    masks = [add("&", i, guard) for i in range(N)]
    assert len(gates) == 4*N + t*(q*q - 4*q) - 1
    return N, gates, guard, masks, by_bucket, labels, groups


def trace_test(buckets):
    N, gates, guard, masks, blocks, labels, groups = network(buckets)
    t = len(blocks)

    def trace(x):
        wires = [x >> j & 1 for j in range(N)]
        for op, a, b in gates:
            wires.append(wires[a] & wires[b] if op == "&" else wires[a] | wires[b])
        return wires

    def domain(x):
        return all(sum(x >> i & 1 for i in block) <= 1 for block in blocks)

    # Check the actual vector going to the old DAG at every input.
    for x in range(1 << N):
        w = trace(x)
        y = sum(w[v] << i for i, v in enumerate(masks))
        assert w[guard] == (not domain(x))
        assert y == x or (x.bit_count() <= t and y == 0)
        assert y == (0 if domain(x) else x)

    # All raw and intermediate wires, including every collision, OR and mask.
    # A tail evaluated on the zero vector contributes only empty change labels.
    z = trace(0)
    units = [trace(1 << i) for i in range(N)]
    changed = [sum((z[j] != col[j]) << i for i, col in enumerate(units)) for j in range(len(z))]
    assert changed[:N] == [1 << i for i in range(N)]
    assert [changed[j] for j in labels] == groups
    assert all(sum(bool(c & g) for g in groups) <= 1 for c in changed)
    for c, d in combinations(set(changed), 2):
        assert (c & d) in (0, c, d)

    # On the product family each label determines the value of that tap.
    for choices in product(*[[None, *b] for b in blocks]):
        x = sum(1 << i for i in choices if i is not None)
        assert trace(x) == [v ^ bool(x & c) for v, c in zip(z, changed)]

    # Each change pattern from a single input is a path of sets in a laminar family.
    # Enumerate subsets of different wire labels (repetitions cannot help).
    count = 0
    if N <= 8:
        live = sorted(set(changed) - {0})
        for d in range(len(live) + 1):
            for chosen in combinations(live, d):
                patterns = {tuple(c >> i & 1 for c in chosen) for i in range(N)}
                assert len(patterns | {(0,)*d}) <= d+1
                count += 1
    return N, len(gates), len(labels), len(changed), count


def splice_test(n, edges):
    """Check every binary relation on the given edges and every pinned cell."""
    V = range(n)
    hood = [1 << i for i in V]
    for i, j in edges:
        hood[i] |= 1 << j
        hood[j] |= 1 << i
    size = 1 << n
    weight = [sum(s.bit_count() for i, s in enumerate(hood) if x >> i & 1)
              for x in range(size)]
    volume = weight[-1]
    close = [0]*size
    for mask in range(size):
        for i in V:
            if mask >> i & 1:
                close[mask] |= hood[i]
    visited = set()
    cells = probes = 0
    for maps in product(range(16), repeat=len(edges)):
        Y = tuple(x for x in range(size)
                  if all(op >> (2*(x >> i & 1)+(x >> j & 1)) & 1
                         for op, (i, j) in zip(maps, edges)))
        if len(Y) < 2 or Y in visited:
            continue
        visited.add(Y)
        for fixed in range(size):
            parts = {}
            for x in Y:
                parts.setdefault(x & fixed, []).append(x)
            for A in parts.values():
                m = len(A)
                if m < 2:
                    continue
                cells += 1
                ones = [sum(x >> i & 1 for x in A) for i in V]
                p = max(min(j, m-j) for j in ones)
                assert (m-p)**2 <= volume*p*p
                for b in A:
                    radius = max(weight[x ^ b] for x in A)
                    for a in A:
                        if weight[a ^ b] != radius:
                            continue
                        for x in A:
                            Q = fixed | close[a ^ b]
                            while (more := close[(x ^ b) & Q] & ~Q):
                                Q |= more
                            z = (a & Q) | (x & ~Q)
                            assert z in A
                            assert (x ^ b) & ~Q == 0
                            assert (Q & ~fixed).bit_count() <= 2*radius
                            assert [y for y in A if (x ^ y) & Q == 0] == [x]
                            probes += 1
    return len(visited), cells, probes


def power_check():
    for n in range(64, 2049):
        N, s = 1 << n, n*n
        w = n.bit_length()-1
        h = (n+w-1)//w
        t = (s - 4*h*(1 << w))//h
        g = isqrt(N//t)
        assert 2 <= g and t*g*g <= N < t*(g+1)**2
        assert 4*h*(1 << w) + t*h <= s
        assert 4*N + t*(g*g - 4*g) - 1 < 5*N
        assert t*g > isqrt(N*t) // 2
    # Counts when q=2^j at one bucket and every singleton is tested.
    for j in range(1, 15):
        N = 1 << (2*j)
        assert 4*N + (1 << (2*j)) - 4*(1 << j) - 1 == 5*N-4*isqrt(N)-1


if __name__ == "__main__":
    power_check()
    print("address dimensions 64 to 2048 passed")
    for layout in ([[2, 2]], [[1, 2], [3, 1]], [[2, 2], [2, 2]],
                   [[1, 1, 1], [2, 1, 1]], [[1, 2, 3], [4, 1, 1]]):
        print("N, added gates, groups, raw + internal taps, subsets", trace_test(layout))
    for system in ((4, [(0, 1), (1, 2), (2, 3)]),
                   (4, [(0, 1), (0, 2), (0, 3)]),
                   (4, [(0, 1), (1, 2), (0, 2)])):
        print("families, nonsingleton cells, splice trials", splice_test(*system))
    # Arbitrary subcollections can destroy closure: a subset of the full cube.
    assert (6-1)**2 > 5 * 1**2
    assert 3 not in [0, 1, 2, 4, 8, 16]  # Union of two valid singleton changes.
