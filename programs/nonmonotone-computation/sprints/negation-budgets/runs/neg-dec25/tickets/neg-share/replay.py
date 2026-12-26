"""Small exact DAG checks, using experiment modules at the revision in proof.md.
Run with PYTHONPATH=experiments uv run --no-project --with networkx==3.7 python -B.
"""
from itertools import product

from check_residue_and_shared_inverters_on_clique_permissions import layer_flags
from check_shared_negations_on_matching_products import pack
from graphic_nullity_gates_for_bipartite_matching_witnesses import (
    GateList, invert_sort, sorted_counts,
)


def parity(c, wires):
    # The rank is floor(weight/2). No separate inversion for the final bit.
    cuts, _ = sorted_counts(c, wires)
    flags = layer_flags(c, cuts, list(range(0, len(wires)+1, 2)))
    return c.fold(14, (c.both(f, cuts[2*i+1]) for i, f in enumerate(flags)), 0)


def selector(k, depth, shared):
    m, t = (2 << k)-1, 1 << depth
    n = m*t
    c = GateList(n+depth)
    rows = []
    for i in range(t):
        if shared:
            rows.append(list(range(m)))
            continue
        full = c.fold(8, range(i*m), 1)
        later = c.fold(14, range((i+1)*m, n), 0)
        rows.append([c.either(later, c.both(full, i*m+j)) for j in range(m)])

    # Little-endian address a selects row t-1-a, including both extremes.
    def choose(column):
        terms = []
        for i, y in enumerate(column):
            ge = c.one
            for bit in range(depth):
                op = c.both if (t-1-i) >> bit & 1 else c.either
                ge = op(n+bit, ge)
            terms.append(c.both(y, ge))
        return c.fold(14, terms, 0)

    answer = parity(c, [choose(col) for col in zip(*rows)])
    assert len(c.inversions) == k
    return n, c, answer


def sweep(c, src, output, address, word):
    """Freeze by numerical transcript and emit even and odd cuts."""
    pos = list(range(c.inputs))
    pos += [c.one if address >> i & 1 else c.zero
            for i in range(src.inputs-c.inputs)]
    tests = []
    for op, a, b in zip(src.ops, src.left, src.right, strict=True):
        if op == 2:
            bit = (word >> (len(src.inversions)-len(tests)-1)) & 1
            tests.append((bit, pos[a]))
            pos.append(c.zero if bit else c.one)
        elif op in (8, 14):
            pos.append(c.gate(op, (pos[a], pos[b])))
        else:
            pos.append(c.gate(op, ()))
    even, odd = c.one, pos[output]
    for bit, p in reversed(tests):
        op = c.both if bit else c.either
        even, odd = op(p, even), op(p, odd)
    return even, odd


def recover(n, src, output):
    """Equality of cuts by truth table only for this small audit."""
    c = GateList(n)
    inputs = pack(range(1 << n), n)
    universe = (1 << (1 << n))-1
    t = 1 << (src.inputs-n)
    cuts = [[sweep(c, src, output, i, u) for u in range(1 << len(src.inversions))]
            for i in range(t)]
    assert not c.inversions
    v = c.evaluate(inputs, universe)
    unique = {}
    for group in cuts:
        for p, _ in group:
            if v[p] not in (0, universe):
                unique.setdefault(v[p], p)

    thresholds, tape = sorted_counts(c, list(unique.values()))
    flags = layer_flags(c, thresholds, list(range(len(unique)+1)))
    below, cur = [], c.zero
    for flag in flags[:-1]:
        cur = c.either(cur, flag)
        below.append(cur)
    neg = dict(zip(unique, invert_sort(c, tape, below), strict=True))
    neg.update({0: c.one, universe: c.zero})
    answers = []
    for group in cuts:
        next_cuts = [p for p, _ in group[1:]] + [c.zero]
        terms = [c.both(odd, neg[v[p]]) for (_, odd), p in zip(group, next_cuts, strict=True)]
        answers.append(c.fold(14, terms, 0))
    assert len(c.inversions) == len(unique).bit_length()
    v = c.evaluate(inputs, universe)
    for i, wire in enumerate(answers):
        addr = [universe if i >> j & 1 else 0 for j in range(src.inputs-n)]
        vals = src.evaluate(inputs+addr, universe)
        assert v[wire] == vals[output]
        # Numerical transcript thresholds compared with actual NOT outputs.
        ge = 0
        for u in reversed(range(len(cuts[i]))):
            eq = universe
            for j, inv in enumerate(reversed(src.inversions)):
                eq &= (universe ^ vals[inv]) if u >> j & 1 else vals[inv]
            greater = ge
            ge |= eq
            p, odd = cuts[i][u]
            assert v[p] == ge and v[odd] == greater | (eq & vals[output])
    return len(unique), len(c.inversions), [v[w] for w in reversed(answers)]


def check_reader(k, depth, shared=False):
    n, src, out = selector(k, depth, shared)
    unique, q, answers = recover(n, src, out)
    w, t = (1 << k)-1, 1 << depth
    m = 2*w+1
    assert unique == (w if shared else t*w)
    for x in range(1 << n):
        for i, y in enumerate(answers):
            if shared:
                expect = (x & ((1 << m)-1)).bit_count() % 2
            else:
                later = x >> ((i+1)*m)
                full = (x & ((1 << (i*m))-1)) == (1 << (i*m))-1
                block = (x >> (i*m)) & ((1 << m)-1)
                expect = bool(later or (full and block.bit_count() % 2))
            assert ((y >> x) & 1) == expect
    if not shared:
        chain = [sum(((y >> ((1 << r)-1)) & 1) << i for i, y in enumerate(answers))
                 for r in range(n+1)]
        assert sum(bool(a & ~b) for a, b in zip(chain, chain[1:])) == t*w
        for p in range((t+1).bit_length()-1):
            length = (2 << p)-1
            seq = [(a & ((1 << length)-1)).bit_count() % 2 for a in chain]
            assert sum(a > b for a, b in zip(seq, seq[1:])) == length*w + length//2
    print(k, t, shared, t << n, unique, q)


def small_commutation():
    # All nonconstant monotone maps on three bits, tested as both h and Q.
    def increasing(f):
        return all(f[x] <= f[x | (1 << j)] for x in range(8) for j in range(3))

    funcs = [f for f in product((0, 1), repeat=8) if not f[0] and f[-1] and increasing(f)]
    assert len(funcs) == 18

    def swap(rows):
        return [sum(((r >> j) & 1) << i for i, r in enumerate(rows)) for j in range(3)]

    def apply(f, rows):
        return sum(f[r] << i for i, r in enumerate(rows))

    passed = 0
    for rows in product(range(8), repeat=3):
        cols = swap(rows)
        chain = all((x & y) in (x, y) for x, y in product(rows, repeat=2))
        ok = all(f[apply(g, cols)] == g[apply(f, rows)] for f in funcs for g in funcs)
        assert ok == chain
        passed += ok
    print('3x3 chain matrices passing every pair', passed, 'of 512')


def slots(t, p):
    length = (2 << p)-1
    assert length <= t
    c = GateList(2*t + length-1)
    first = c.fold(14, (c.both(i, t+i) for i in range(t)), 0)
    answer = parity(c, [first]+[c.both(i, 2*t+i-1) for i in range(1, length)])
    assert len(c.inversions) == p
    seen = 0
    masks = (range(1 << (t+length-1)) if t <= 4 else
             [1 << i for i in range(t)] + [1 | (((1 << (length-1))-1) << t)])
    for mask in masks:
        data = [x | (mask << t) for x in range(1 << t)]
        bits = c.evaluate(pack(data, c.inputs), (1 << len(data))-1)[answer]
        for x in range(1 << t):
            first_bit = int(bool(mask & x))
            rest = ((mask >> t) & (x >> 1)).bit_count()
            assert ((bits >> x) & 1) == (first_bit + rest) % 2
            seen += 1
    print('slot selector', t, p, seen)


if __name__ == '__main__':
    small_commutation()
    slots(4, 1)
    slots(7, 2)
    print('selector NOTs, outputs, same row, answer bits, distinct cuts, recovered NOTs')
    for args in [(0, 2), (1, 1), (1, 2), (2, 1)]:
        check_reader(*args)
        check_reader(*args, shared=True)
