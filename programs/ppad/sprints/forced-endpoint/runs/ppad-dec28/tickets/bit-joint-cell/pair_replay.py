"""Run from the repo root with python3 -B. No random inputs or floating point."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import subprocess
import sys

PIN = "f1042abec81a545675a1af3423c3d1340807ba59"
PARENT = Path(__file__).resolve().parents[1] / "bit-logarithmic-helpers"
SOURCE = (PARENT / "replay.py").relative_to(Path.cwd())
assert SOURCE.read_bytes() == subprocess.check_output(["git", "show", f"{PIN}:{SOURCE}"])
sys.path.insert(0, str(PARENT))
# This file in turn checks the generator and port layout against their pinned bytes.
from replay import Circuit, coefficients, gates, inverse_labels, lookup, number, ports


def pair(net, a, b):
    return net.join((a[0], [net.zero] + a[1]), (b[0], [net.one] + b[1]))


def evaluate(changes, z):
    """Sum (15) over both sides, signs and masks of the group on the active path."""
    t, shared = z[0][0], number(z[1:])
    weights, d = coefficients(len(z)-1)
    terms = [s*e*c for side, trace in enumerate(changes) for e in trace
             for s in (-1, 1) for u, c in enumerate(weights)
             if side == t and s*shared > 0 and not u & (abs(shared)//2)]
    assert sum(terms) == d and sum(changes[t]) == shared
    return t, shared


def overlap():
    # Words in two successive slabs with one shared wire. Middle rows are zero.
    outcomes = Counter()
    for v in product((0, 1), repeat=15):
        x, y = v[:4], v[4:8]
        u, w = (y[0],) + v[8:11], v[11:]
        if (sum(x)-sum(y)+sum(u)-sum(w)) % 2 == 0:
            continue
        net = Circuit()
        def leaf(l, r):
            return net.leaf(*[[net.xor(net.zero, (a, 0)) for a in word] for word in (l, r)])
        parity, z = pair(net, leaf(x, y), leaf(u, w))
        assert parity[0] == 1
        changes = [(a[0]+a[1], a[2]+a[3], -b[0]-b[2], -b[1]-b[3])
                   for a, b in ((x, y), (u, w))]
        outcomes[evaluate(changes, z)] += 1
    assert len(outcomes) == 8 and sum(outcomes.values()) == 16384
    print("shared wire, (side, signed total)", sorted(outcomes.items()))


def complete(flip):
    # n = 129, 512 copies. Evaluate one initial copy and one all-zero repeat
    # physically. Copy the cost and values of the latter with multiplicity 511.
    n, m, b, copies = 129, 11, 4, 512
    M = 1 << m
    S = copies*(2*m-1)*M//2
    G = (11*copies+1)*M//b
    g = G//2
    labels = [inverse_labels(m, j) for j in range(2*m)]
    rows, stream = ports(M), gates(n, 2)
    inputs = [-1]*(2*n+1) + [0]*(M-2*n-1)
    targets = [i for i in range(1, 2*n+1) for _ in range(2)] + [0]*(M-4*n)
    nonzero = set()
    counts = Counter()
    initial, repeated, last = [], [], []
    net = Circuit()
    serial = 2*n*n+1

    def raw(a):
        return -a if a <= 0 else int(a in nonzero)

    def decode(a):
        return (raw(a), 0) if a <= 0 else net.xor(net.zero, (raw(a), 0))

    def price(a, b0, times):
        assert next(stream) == (a, b0, 1)
        names = a + b0
        key = (tuple(min(1, i) for i in names), len(a))
        counts[key] += times
        bits = tuple(y for i in names if i > 0 for y in (0, raw(i)))
        return lookup(*key)[0].get(bits, 0)

    def slab(copy, active, where):
        nonlocal inputs, serial
        start = inputs
        times = copies-1 if where is repeated else 1
        directions = [min(j, 2*m-2-j) for j in active]
        lo = min([m-2]+directions) if active else 0
        mask = 3 << lo
        traces = {x: [] for x in range(M) if not x & mask}
        for j, direction in zip(active, directions):
            after = [0]*M
            for a, h, p, q in rows[j]:
                l, r = labels[j][a], labels[j][h]
                y, z = labels[j+1][p], labels[j+1][q]
                assert l ^ r == 1 << direction and {l, r} == {y, z}
                assert l & ~mask == r & ~mask
                after[y], after[z] = serial+p, serial+q
                for x in (y, z):
                    if copy == 0 and ((j == 1 and x == 0 and flip)
                                      or (j == 3 and x in (0, 4, 8))):
                        nonzero.add(after[x])
                traces[l & ~mask].append(price((inputs[l], inputs[r]),
                                                 (after[y], after[z]), times))
            serial += M
            inputs = after
        if not active:
            for x in range(M):
                assert targets[x] == targets[x ^ 1]
                traces[x & ~mask].append(price((inputs[x],), (targets[x],), times))
            inputs = targets
        for key, trace in traces.items():
            positions = [key + (i << lo) for i in range(b)]
            x, y = [[decode(w[p]) for p in positions] for w in (start, inputs)]
            delta = sum(trace)
            assert delta == sum(a for a, _ in x)-sum(a for a, _ in y)
            node = net.leaf(x, y)
            assert node[0][0] == delta % 2
            if delta % 2:
                assert number(node[1]) == delta
            where.append((node, trace))

    for copy in (0, 1):
        before = net.count
        for half in (range(m), range(m, 2*m-1)):
            for j in range(0, len(half), 2):
                slab(copy, half[j:j+2], initial if copy == 0 else repeated)
        assert not any(map(raw, inputs))
        if copy == 1:
            net.count += (copies-2)*(net.count-before)
    slab(None, [], last)
    assert next(stream)[2] == 2
    assert sum(cnt for (_, a), cnt in counts.items() if a == 2) == S
    assert sum(counts.values()) == S+M
    assert len(repeated) == 11*M//b
    assert all(v == repeated[0][0] and not any(t) for v, t in repeated)
    assert len(initial)+len(last)+(copies-1)*len(repeated) == G
    exceptional = initial + last
    assert sum(sum(t) for _, t in exceptional) == 2*n+1
    fixed = [0, M//b]  # first cells in slabs one and two
    odd, even = [], []
    for i, (v, _) in enumerate(exceptional):
        if i not in fixed:
            (odd if v[0][0] else even).append(i)
    assert len(odd) == 4
    order = fixed + odd + even
    special = [pair(net, exceptional[i][0], exceptional[j][0])
               for i, j in zip(order[::2], order[1::2], strict=True)]
    assert [i for i, v in enumerate(special) if v[0][0]] == [0]
    # The remaining leaves are identical. Pay for every join and record all
    # nonzero left-child readings by tree address. Omitted readings are zero.
    @cache
    def zero_tree(size):
        local = Circuit()
        if size == 1:
            r = repeated[0][0]
            return pair(local, r, r), local.count
        a, ca = zero_tree(size//2)
        b0, cb = zero_tree(size-size//2)
        return local.join(a, b0), ca+cb+local.count

    ones = []
    def build(start, size, addr):
        if start >= len(special):
            value, cost = zero_tree(size)
            net.count += cost
            net.depth = max(net.depth, value[0][1], *(bit[1] for bit in value[1]))
            assert not value[0][0]
            return value
        if size == 1:
            return special[start]
        a = build(start, size//2, addr+"0")
        b0 = build(start+size//2, size-size//2, addr+"1")
        if a[0][0]:
            ones.append(addr)
        return net.join(a, b0)

    parity, z = build(0, g, "")
    assert parity[0] == 1 and len(z) == 3
    assert set(ones) == {"0"*i for i in range(g.bit_length()-1)}
    changes = [exceptional[i][1] for i in fixed]
    assert list(map(sum, changes)) == [4-flip, flip-3]
    if flip:
        assert changes[0] == [2, 2, -1, 0]
    chosen = evaluate(changes, z)
    assert chosen == ((0, 3) if flip else (1, -3))
    terms = sum(cnt*b*lookup(*key)[1] for key, cnt in counts.items())
    mass = sum(cnt*lookup(*key)[2] for key, cnt in counts.items())
    assert terms <= b*(256*S+16*M) and mass <= 1024*S+32*M
    print("flip, output, S, rank, terms, mass, gates, depth",
          flip, chosen, S, g-1, terms, mass, net.count, net.depth)
    return order, ones, terms, mass, net.count, net.depth


if __name__ == "__main__":
    assert complete(0) == complete(1)
    overlap()
