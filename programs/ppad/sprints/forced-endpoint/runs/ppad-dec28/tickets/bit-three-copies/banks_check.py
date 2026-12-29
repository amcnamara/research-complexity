"""Replay the three-bank paths for every valid pair on four labels.
The intermediate words carry phase and prefix clocks, never an edge ID.
No projected maps or graph search routines are needed.
"""
from collections import Counter
from itertools import product

# Two inputs, two buffers, four output gates. Slot zero is the high bit.
N, S = 2, 8
GATES = range(N, S)
ALL = frozenset(GATES)
EMPTY = ((0,)*S, ((0, 0),)*S, frozenset(), frozenset())


def pair(x):
    return (x >> 1, x & 1)


def addresses(swap):
    # Two equal arguments at each buffer. The last four gates share both
    # buffers in alternating argument orders.
    return [None, None, (0, 0), (1, 1)] + [
        (3, 2) if swap ^ (i % 2) else (2, 3) for i in range(4)]


def circuit(f, g, names):
    rows = [None, None, (0, 0, 0, 1), (0, 0, 0, 1)]
    for i in range(4):
        table = f if i < 2 else g
        left = names[4+i][0] == 2
        rows.append(tuple(pair(table[2*a+b if left else 2*b+a])[i%2]
                          for a, b in product(range(2), repeat=2)))
    return rows


def prefixes(x, names, rows):
    records = [EMPTY]
    q, ops, active, _ = EMPTY
    for j, bit in enumerate(pair(x)):
        q = q[:j] + (bit,) + q[j+1:]
        records.append((q, ops, active, active))
    for j in GATES:
        prev = active
        active = active | {j}
        records.extend([(q, ops, active, prev), (q, ops, active, active)])
        u, v = (q[i] for i in names[j])
        ops = ops[:j] + ((u,v),) + ops[j+1:]
        q = q[:j] + (rows[j][2*u+v],) + q[j+1:]
        records.append((q, ops, active, active))
    return records


def dup(bank):
    return (*bank[:3], frozenset())


def audit(bank, new, names, stats):
    # bank, new ordered in the particular read direction
    if bank == new:
        return
    q, op, a, used = bank
    nq, _, na, nu = new
    for j in GATES:
        if (j in a) == (j in na):
            if j in a:
                for i in names[j]:
                    assert q[i] == nq[i]
        else:
            assert j not in used and j not in nu
            stats["changes"] += 2
            if j in a:
                assert used == frozenset() and a == ALL
                assert op[j] == tuple(q[i] for i in names[j])
                stats["old ones"] += sum(op[j])


def replay(f, g, stats):
    names = addresses(f[0] % 2)
    rows = circuit(f, g, names)
    pref = [prefixes(x, names, rows) for x in range(4)]
    h = [p[-1] for p in pref]
    for x in range(4):
        assert h[x][0][-4:] == pair(f[x]) + pair(g[x])
    words = [(h[g[x]], h[x], h[f[x]]) for x in range(4)]

    def flags(x, length):
        A, B, C = [w[0] for w in words[x]]
        seq = [(1, 1, 1)]
        for i in range(length):
            o, p, z = seq[-1]
            seq.append((o & (C[6+i] == B[i]), p & (A[4+i] == B[i]), z & (B[i] == 0)))
        return tuple(seq)

    def scan(port, x):
        return [(port, flags(x, i), words[x]) for i in range(N+1)]

    Z = [('Z', flags(x, N), words[x]) for x in range(4)]
    O = ('O', 0, (EMPTY,)*3)
    succ, pred = {}, {}

    def connect(path):
        for a, b in zip(path, path[1:]):
            assert a not in succ and b not in pred
            succ[a], pred[b] = b, a
            for j, (old, new) in enumerate(zip(a[2], b[2])):
                if j == 0:
                    old, new = new, old
                audit(old, new, names, stats)
            stats["steps"] += 1

    boot = [O, ('blank', 0, O[2])]
    boot += [('first', i, (EMPTY, w, EMPTY)) for i, w in enumerate(pref[0])]
    boot += [('second', i, (EMPTY, h[0], w)) for i, w in enumerate(pref[f[0]])]
    boot += [('dup', 0, (dup(h[0]), h[0], h[f[0]]))]
    connect(boot + scan('initial', 0) + [Z[0]])

    edges = [(x, f[x]) for x in range(4) if g[f[x]] == x]
    for x, y in edges:
        a, b = h[x], h[y]
        depart = list(reversed(scan('depart', x)))
        drop = [('drop', i, (w, a, b)) for i, w in enumerate(pref[g[x]])]
        shift = [(EMPTY, a, b), (dup(a), a, b), (a, dup(a), b),
                 (a, EMPTY, b), (a, dup(b), b), (a, b, dup(b)), (a, b, EMPTY)]
        middle = [('move', i, t) for i, t in enumerate(shift)]
        grow = [('grow', i, (a, b, w)) for i, w in enumerate(pref[f[y]])]
        connect([Z[x]] + depart + drop[::-1] + middle + grow + scan('arrive', y) + [Z[y]])
        stats["loops"] += int(x == y)

    assert O not in pred and O in succ
    assert (set(pred) ^ set(succ)) <= set(Z) | {O}
    for x in range(4):
        o, i, z = Z[x][1][-1]
        assert (bool(o), bool(i), bool(z)) == (g[f[x]] == x, f[g[x]] == x, x == 0)
        assert (Z[x] in succ, Z[x] in pred) == (o, i or z)
        assert Z[x][2][1][0][0] == x >> 1
    stats["pairs"] += 1


if __name__ == "__main__":
    total = Counter()
    for f in product(range(4), repeat=4):
        if f[0] == 0:
            continue
        for tail in product(range(4), repeat=3):
            g = (0,) + tail
            if g[f[0]] == 0:
                replay(f, g, total)
    assert total["pairs"] == 3072
    print(dict(total))
