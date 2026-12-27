"""Exact transition and merge checks for the adaptive scan.

Only gate() is the layered machine. Its inputs are n, a layer and a single
state number. It names one wire and both successors before the read.
"""
from collections import Counter
from itertools import product


def gate(n, layer, s):
    pending = 2 * (n + 1)
    done = pending + 4 * n
    assert 0 <= s < done + 2
    if s < pending:
        k, equal = divmod(s, 2)
        if k < n:
            base = pending + 4*k + equal
            return (0, k), (base, base + 2)
        return (2, layer - 2*n), (done, done + equal)
    if s < done:
        depth, flags = divmod(s - pending, 4)
        b, equal = divmod(flags, 2)
        k = depth + 1
        j = layer - (2*k - 1)
        half = 1 << (n-k)
        if j % (2 * half) == b * half:
            base = 2*k
            return (1, depth), (base + equal * (b == 0), base + equal * (b == 1))
        return (2, j), (s, s)
    return (2, layer - 2*n), (s, s)


def audit(n):
    # The harness alone keeps the lengths of the three consumed prefixes.
    # On a merge they must agree, even if different orders led to the node.
    h = 1 << n
    sizes = (n, n, h)
    counts, ways = {1: (0, 0, 0)}, Counter({1: 1})
    peak = edges = merges = 0
    comparisons = set()
    for t in range(h + 2*n):
        peak = max(peak, len(counts))
        newer, paths = {}, Counter()
        for s, prefix in counts.items():
            (source, p), dest = gate(n, t, s)
            assert sum(prefix) == t
            assert prefix[source] == p < sizes[source]
            if source == 1 and p == n - 1:
                comparisons.add(t)
            after = tuple(q + int(f == source) for f, q in enumerate(prefix))
            for z in dest:
                edges += 1
                assert 0 <= z < 6*n + 4
                merges += z in newer
                assert newer.setdefault(z, after) == after
                paths[z] += ways[s]
        counts, ways = newer, paths
    assert set(counts) == {6*n + 2, 6*n + 3}
    assert set(counts.values()) == {sizes}
    assert sum(ways.values()) == 1 << (2*n + h)
    assert ways[6*n + 3] == 1 << (n + h - 1)
    assert comparisons == set(range(2*n - 1, 2*n - 1 + h))
    assert peak <= 6*n + 4
    return peak, edges, merges


def full_inputs(n):
    h = 1 << n
    length = h + 2*n
    count = 0
    orders = set()
    for i, x, v in product(range(h), range(h), range(1 << h)):
        s, order, previous, runs = 1, [], None, 0
        for layer in range(length):
            wire, targets = gate(n, layer, s)
            f, p = wire
            if f == 1 and p == n - 1:
                assert layer == 2*n - 1 + i
            if f == 2 and s in (2*n, 2*n + 1):
                assert p == i
            runs += f == 2 and previous != 2
            previous = f
            order.append(wire)
            word, shift = (v, p) if f == 2 else ((i, x)[f], n-1-p)
            s = targets[(word >> shift) & 1]
        assert len(set(order)) == length and runs == i.bit_count() + 1
        assert s == (6*n + 2) + int(x == i and ((v >> i) & 1))
        orders.add(tuple(order))
        count += 1
    assert len(orders) == h
    return count


def symbolic_tables(n):
    # For a fixed pair, branch only when the two edges differ. The
    # selected cell is tested on both values, all other cells are free.
    h = 1 << n
    for i, x in product(range(h), repeat=2):
        states = {1: (None, None)}
        for layer in range(h + 2*n):
            newer = {}
            for s, constraint in states.items():
                (f, p), targets = gate(n, layer, s)
                if f != 2:
                    bit = ((i, x)[f] >> (n-1-p)) & 1
                    newer[targets[bit]] = constraint
                elif targets[0] == targets[1]:
                    newer[targets[0]] = constraint
                else:
                    assert constraint == (None, None) and x == i and p == i
                    for bit in (0, 1):
                        newer[targets[bit]] = (p, bit)
            states = newer
        base = 6*n + 2
        expected = {base: (i, 0), base+1: (i, 1)} if x == i else {base: (None, None)}
        assert states == expected
    return h*h


def mirror_control(width):
    # Independent fixed-order test for the published reversal example.
    # Each group uses the same wire names for either orientation.
    pairs = [(j, width-1-j) for j in range(width//2)]
    total = 0
    for b, x, y in product((0, 1), range(1 << width), range(1 << width)):
        ok = True
        for l, r in pairs:
            left, right = (x >> l) & 1, (x >> r) & 1
            ok &= (right if b else left) == ((y >> l) & 1)
            ok &= (left if b else right) == ((y >> r) & 1)
        if width % 2:
            middle = width//2
            ok &= ((x >> middle) & 1) == ((y >> middle) & 1)
        want = x == (int(f"{y:0{width}b}"[::-1], 2) if b else y)
        assert ok == want
        total += 1
    return total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("full inputs", sum(full_inputs(n) for n in range(1, 4)))
    print("symbolic-table address pairs", sum(symbolic_tables(n) for n in range(1, 8)))
    print("n, peak reached, edges, edges entering an already reached state")
    for n in range(1, 15):
        print(n, *audit(n))
    print("mirror inputs", sum(mirror_control(n) for n in range(1, 9)))
