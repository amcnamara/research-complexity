"""Finite controls for the printed synthetic family in binary.md."""
from itertools import combinations, permutations, product
from operator import and_, xor


def chains(n):
    for s in range(n//2+1):
        for labels in combinations(range(3, n+3), s):
            earlier = [range(1, last+1) for last in (2, *labels)[:s]]
            for aux in product(*earlier):
                for names in permutations(range(1, n+1), 2*s):
                    yield tuple(zip(names[:s], names[s:], aux, labels))


def layout(n):
    L = 4*n+12
    slots = [('c', j) for j in range(1, L+1)]
    for blocks in ('xzy024', 'rwb'):
        slots.extend((b, i) for i in range(1, n+1) for b in blocks)
    slots.remove(('r', n))
    return [('r', n)] + slots


def records(n, chain):
    keys = layout(n)
    m = len(keys)
    L = 4*n+12
    index = {key: i+1 for i, key in enumerate(keys)}
    S, P = {}, {}
    def gate(side, key, fn, *refs):
        args = tuple(sorted(index[r] for r in refs if type(r) is tuple))
        assert len(args) == len(set(args)) <= 2
        values = []
        for v in product((0, 1), repeat=len(args)):
            env = dict(zip(args, v))
            values.append(int(fn(*(env[index[r]] if type(r) is tuple else r for r in refs))))
        # The only nonessential case in these formulas is a constant.
        if len(set(values)) == 1:
            args, values = (), values[:1]
        for j in range(len(args)):
            assert any(val != values[k ^ (1 << j)] for k, val in enumerate(values))
        side[index[key]] = args, tuple(values)

    c = lambda j: 1 if j == 0 else ('c', j) if j <= L else 0
    keep = lambda x, h: x and not h
    gates = {}
    p = 0
    for i, a, d, u in chain:
        gates[i] = p, a, 2*d+2, 2*u+2
        p = i
    for j in range(1, L+1):
        if j == 1:
            gate(S, c(j), lambda: 1)
        else:
            gate(S, c(j), and_, c(j-1), c(j-2))
        gate(P, c(j), int, c(j+1))
    for i in range(1, n+1):
        for M, b, seed, shift in ((S, 'x', 6, -2), (P, 'z', 8, 0)):
            if i in gates:
                p, a, D, U = gates[i]
                gate(M, ('y', i), xor, (b, p) if p else c(seed), (b, a))
                for h in (0, 2, 4):
                    gate(M, (str(h), i), xor, c(D+shift+h), c(U+shift+h))
            else:
                for name in 'y024':
                    gate(M, (name, i), lambda: 0)
        for j, name in enumerate('xz'):
            gate(S, (name, i), keep, ('y', i), (str(2*j), i))
            gate(P, (name, i), keep, (name, i), (str(2*j+2), i))
        V = 2*n+10+2*i
        for j, name in enumerate('rw'):
            gate(S, (name, i), and_, ('b', i), c(V+2*j-1))
            gate(P, (name, i), and_, (name, i), c(V+2*j+1))
        gate(S, ('b', i), xor, ('x', i), ('r', i-1) if i > 1 else 0)
        gate(P, ('b', i), xor, ('z', i), ('w', i-1) if i > 1 else 0)
    assert len(S) == len(P) == m
    return S, P


def encode(m, maps):
    ell = m.bit_length()
    rows = []
    for M in maps:
        for i in range(1, m+1):
            args, values = M[i]
            names = ''.join(format(j, f'0{ell}b') for j in args).ljust(2*ell, '0')
            table = ''.join(map(str, values)).ljust(4, '0')
            rows.append(format(len(args), '02b') + names + table)
    return ''.join(rows)


def decode(m, bits):
    ell = m.bit_length()
    step = 6+2*ell
    assert len(bits) == 2*m*step
    S, P = {}, {}
    for j in range(2*m):
        row = bits[j*step:(j+1)*step]
        k = int(row[:2], 2)
        args = tuple(int(row[2+ell*i:2+ell*(i+1)], 2) for i in range(k))
        values = tuple(map(int, row[-4:][:1 << k]))
        (S if j < m else P)[1+j % m] = args, values
    return S, P


def read(record, v):
    names, table = record
    j = 0
    for name in names:
        j = 2*j+v[name]
    return table[j]


def check_clock(n, S, P):
    # Each local equality P(S(v))_i = v_i is tested on its complete support.
    idx = {key: j for j, key in enumerate(layout(n), 1)}
    L = 4*n+12
    for i in range(1, L+1):
        j = idx['c', i]
        support = {j}
        if i > 1:
            support.add(idx['c', i-1])
        for h in P[j][0]:
            support.update(S[h][0])
        for assignment in product((0, 1), repeat=len(support)):
            v = dict(zip(support, assignment))
            w = {h: read(S[h], v) for h in P[j][0]}
            valid = not v[j] or (i < L and (i == 1 or v[idx['c', i-1]]))
            assert (read(P[j], w) == v[j]) == valid


def dependency_order(n, S, P):
    # Knowing both clocks, every other wire on both ends is forced in this order.
    keys = layout(n)
    fixed = {(side, j) for side in range(2)
             for j, (name, _) in enumerate(keys, 1) if name == 'c'}
    remaining = {(side, j) for side in range(2)
                 for j, (name, _) in enumerate(keys, 1) if name != 'c'}
    while remaining:
        next_layer = {(side, j) for side, j in remaining
                      if all((1-side, h) in fixed for h in (P, S)[side][j][0])}
        assert next_layer
        remaining -= next_layer
        fixed |= next_layer


def canonical(n, chain, t):
    data = {name: 0 for name in layout(n)}
    for j in range(1, t+1):
        data['c', j] = 1
    prev = 6
    for i, _, d, u in chain:
        D, U = 2*d+2, 2*u+2
        data['x', i] = int(t >= U)
        data['z', i] = int(t >= U+2)
        data['y', i] = int(t > prev)
        for h in (0, 2, 4):
            data[str(h), i] = int(D-1+h <= t < U-1+h)
        prev = U
    for i in range(1, n+1):
        V = 2*n+10+2*i
        parity = sum(j <= i for j, *_ in chain) % 2
        data['r', i] = parity * int(t >= V)
        data['w', i] = parity * int(t >= V+2)
        value = any(i == j and t-1 >= 2*u+2 for j, _, _, u in chain)
        earlier = sum(j < i for j, *_ in chain) % 2
        data['b', i] = int(value) ^ (earlier * int(t-1 >= V-2))
    return [0] + [data[key] for key in layout(n)]


def check(n):
    totals = [0]*(n//2+1)
    keys = layout(n)
    m = len(keys)
    assert m == 13*n+12
    for chain in chains(n):
        totals[len(chain)] += 1
        maps = records(n, chain)
        bits = encode(m, maps)
        S, P = decode(m, bits)
        assert (S, P) == maps
        if not chain:
            check_clock(n, S, P)
        else:
            before = records(n, chain[:-1])
            for M, old in zip((S, P), before):
                changed = {keys[j-1] for j in M if M[j] != old[j]}
                assert changed == {(b, chain[-1][0]) for b in 'y024'}
                for b, i in changed:
                    assert M[1+keys.index((b, i))][1] == (0, 1, 1, 0)
        dependency_order(n, S, P)
        source = [0]*(m+1)
        assert source == canonical(n, chain, 0)
        assert all(read(g, source) == 0 for g in P.values())
        v = source
        for t in range(1, 4*n+13):
            w = canonical(n, chain, t)
            assert all(read(S[j], v) == w[j] and read(P[j], w) == v[j] for j in S)
            assert w != source
            v = w
        assert v[1] == len(chain) % 2
    print("n, m, N, chains by length, edges", n, m, len(bits), totals, sum(totals)*(4*n+12))


if __name__ == "__main__":
    check(4)
    check(5)
