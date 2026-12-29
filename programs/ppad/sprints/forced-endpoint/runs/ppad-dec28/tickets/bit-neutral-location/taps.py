"""Small gate check for printed.md. Test the two injections and the connector,
all sentinels and the parity taps. Only tests enumerate mask assignments.
"""
from collections import Counter
from itertools import combinations, product

from pool import instance

K, N = 4, 16
MAPS = (("F", "P"), ("G", "H"), ("L", "R"))
FLAGS = ("switch", "east", "west")


def parity(x):
    return x.bit_count() % 2


def fields(t):
    """One ordinary flag, one exit flag, and four one-bit chunks."""
    out = {}
    for i in range(N):
        f, l = t["f", i]
        for name, val in (("F", f), ("L", l), ("P", t["p", i]), ("G", t["g", i]),
                          ("H", t["h", i]), ("R", t["r", i])):
            normal = isinstance(val, int)
            v = val if normal else 0
            for j in range(K):
                out[name, i, j] = v >> j & 1
            out[name, i, K] = int(normal)
            out[name, i, K+1] = int(val == "out")
        out["switch", i] = int(t["switch", i])
        out["east", i] = int(t["top", i] == 1)
        out["west", i] = int(t["top", i] == -1)
    return out


def extend(t, base):
    # Protect three different coordinates representing three successive reads.
    a = {}
    for key, bit in fields(t).items():
        old = base.get(key, 0 if len(key) == 2 else (3*key[1]+key[2]) % N)
        pos = key[1] % K
        a[key] = old ^ ((bit ^ parity(old)) << pos)
        assert parity(a[key]) == bit and (a[key] ^ old) & (N-1-(1 << pos)) == 0
    return a


def build(a):
    gates, taps = [], {}
    inputs = K+2

    def gate(op, x, y=0):
        index = inputs+len(gates)
        assert 0 <= x < index and 0 <= y < index
        gates.append((op, x, y))
        return index

    def block(contents):
        while (inputs+len(gates)) % N:
            gate(0, 0)
        start = inputs+len(gates)
        for x in range(N):
            gate(12, contents[parity(x)])
        return start

    def tap(start, key):
        assert start % N == 0 and 0 <= a[key] < N
        taps[len(gates)] = (start, key)
        return gate(12, start+a[key])

    def one_index(bits):
        nodes = [(b, []) for b in bits]
        while len(nodes) > 1:
            reduced = []
            for (bl, lo), (br, hi) in zip(nodes[::2], nodes[1::2]):
                reduced.append((gate(14, bl, br), [gate(14, x, y) for x, y in zip(lo, hi)]+[br]))
            nodes = reduced
        return nodes[0]

    def select(bits):
        # Boolean OR of row flags gated by their address equality.
        points = [gate(8, eq[i], b) for i, b in enumerate(bits)]
        while len(points) > 1:
            points = [gate(14, x, y) for x, y in zip(points[::2], points[1::2])]
        return points[0]

    inp = [(gate(3, j+2), j+2) for j in range(K)]
    eq = [1]
    for pair in reversed(inp):
        eq = [gate(8, prefix, part) for prefix in eq for part in pair]
    chunks = [block(pair) for pair in inp]
    truth = block([0, 1])

    def match(name, i):
        b = tap(truth, (name, i, K))
        for j in range(K):
            b = gate(8, b, tap(chunks[j], (name, i, j)))
        return b

    outputs = {}
    for left, right in MAPS:
        for name, inverse in ((left, right), (right, left)):
            ok, bits = one_index([match(inverse, i) for i in range(N)])
            exc = select([tap(truth, (name, i, K+1)) for i in range(N)])
            outputs[name] = ok, bits, exc
    for name in FLAGS:
        outputs[name] = select([tap(truth, (name, i)) for i in range(N)])
    return gates, taps, outputs


def evaluate(circuit, i):
    gates, _, outputs = circuit
    a = [0, 1]+[i >> j & 1 for j in range(K)]
    for op, x, y in gates:
        a.append(op >> (2*a[x]+a[y]) & 1)
    t = {}
    for name, desc in outputs.items():
        if name in FLAGS:
            t[name] = a[desc]
        else:
            present, bits, exc = desc
            assert not a[present] or not a[exc]
            t[name] = (sum(a[b] << j for j, b in enumerate(bits)) if a[present]
                       else "out" if a[exc] else None)
    return t


def test_gates():
    outer = {j: (j+1) % N or None for j in range(N)}
    early = instance(N, outer)[0]
    prior = extend(early, {})
    original = build(prior)
    controls = [(outer, None, None, None, None),
                (outer | {1: None, 3: None, 9: None}, None, None, None, None),
                (outer | {2: None, 4: None}, 5, None, None, None)]
    for order in ((13, 0, 6, 2), (0, 9, 12, 7)):
        s, i, j, k = order
        g = {s: k, i: j, j: i, k: None}
        for inner in (g, g | {i: None}, g | {k: "out"}):
            controls.append((outer | {N-1: "out"}, None, order, s, inner))
    checked = changed = 0
    for case, slots in product(controls, ((1,), (0, 4, 9))):
        t, _ = instance(N, *case, supply=slots)
        addr = extend(t, prior)
        circuit = build(addr)
        gates, taps, outs = circuit
        assert (taps, outs) == original[1:]
        for pos, (g, old) in enumerate(zip(gates, original[0], strict=True)):
            if g != old:
                start, key = taps[pos]
                assert g[0] == old[0] and g[2] == old[2]
                assert g[1] ^ old[1] == addr[key] ^ prior[key] == 1 << (key[1] % K)
                assert (g[1] // N)*N == start
                changed += 1
        for i in range(N):
            v = evaluate(circuit, i)
            assert (v["F"], v["L"]) == t["f", i]
            assert all(v[name] == t[name.lower(), i] for name in "PGHR")
            assert v["switch"] == t["switch", i]
            assert v["east"]-v["west"] == t["top", i]
            checked += 1
    return dict(gates=len(gates), taps=len(taps), queries=checked, changed=changed)


def balance():
    counts = Counter()
    for m in range(4):
        for positions in combinations(range(K), m):
            values = Counter((tuple(x >> j & 1 for j in positions), parity(x)) for x in range(N))
            assert len(values) == 2 << m and set(values.values()) == {1 << (K-m-1)}
            counts["masks"] += len(values)//2
    for d in (1, 3):
        for flips in combinations(range(N*K), d):
            offsets = {}
            for i in flips:
                row, j = divmod(i, K)
                offsets[row] = offsets.get(row, 0) ^ (1 << j)
            active = sum(map(parity, offsets.values()))
            assert active in (1, 3)
            counts["to_single" if active == 1 else "to_triple"] += 1
    return dict(counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    print(balance())
    print(test_gates())
