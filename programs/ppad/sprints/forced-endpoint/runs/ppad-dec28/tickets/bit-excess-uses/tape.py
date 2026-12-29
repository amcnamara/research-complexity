"""Structural table audit for the single synthetic family in tape.md.

Replay the prescribed counter words at bank zero. Check every intervening
forward table and its reciprocal predecessor. No instance input or search.
"""

from collections import Counter
COPY, XOR, AND, OR = 2, 6, 8, 14


def index(bits):
    return sum(b << j for j, b in enumerate(bits))


def tables(n):
    assert n >= 1
    N = n + 1
    main = ['c'] + [f'{k}{i}' for k in 'xd' for i in range(N)] + [
        f'r{i}' for i in range(1, N)]
    banks = [main + (['z'] if i <= 6 else ['h'] if i in (11, 12) else [])
             for i in range(15)]
    names = [('colour', '')] + [(i, label) for i, rows in enumerate(banks)
                               for label in rows]
    addr = dict(zip(names, range(len(names))))
    F = {names[0]: ((), 0)}
    G = {names[0]: ((), 0)}

    def put(dest, i, label, op, j, *args):
        dest[i, label] = (tuple((j, a) for a in args), op)

    for i in range(15):
        j = (i + 1) % 15
        for a in main:
            b = a
            if i == 14 and a[0] in 'xd':
                b = f'{a[0]}{(int(a[1:]) - 1) % N}'
            if i == 14 and a[0] == 'r':
                b = f'r{(int(a[1:]) - 2) % n + 1}'
            put(F, j, b, COPY, i, a)
            put(G, i, a, COPY, j, b)
        for a in ('z', 'h'):
            if a in banks[i] and a in banks[j]:
                put(F, j, a, COPY, i, a)
                put(G, i, a, COPY, j, a)

    for i, target, control in [(1, 'r1', 'z'), (3, 'd1', 'z'), (5, 'x1', 'z'),
                               (7, 'r1', 'c'), (9, 'x0', 'c'), (11, 'c', 'h'),
                               (13, 'r1', 'c')]:
        put(F, i + 1, target, XOR, i, target, control)
        put(G, i, target, XOR, i + 1, target, control)

    F[0, 'z'] = ((), 0)
    G[0, 'z'] = (((0, 'z'), (1, 'z')), OR)
    put(G, 6, 'z', AND, 7, 'r1', 'd1')
    put(F, 11, 'h', AND, 10, 'x0', 'r1')
    put(G, 12, 'h', AND, 13, 'x0', 'r1')

    # XOR conjugate the unique nonzero source position into the origin.
    origin = (0, 'z')

    def compile_map(rows):
        assert rows.keys() == addr.keys()
        out = []
        for label in names:
            args, op = rows[label]
            assert len(set(args)) == len(args) <= 2
            mask = index(a == origin for a in args)
            table = tuple(((op >> (i ^ mask)) & 1) ^ (label == origin)
                          for i in range(1 << len(args)))
            out.append((tuple(addr[a] for a in args), table))
        return out

    f, g = compile_map(F), compile_map(G)
    uses = Counter(a for args, _ in f + g for a in args)
    extras = {names[i] for i, d in uses.items() if d == 3}
    expected = ({(i, 'z') for i in range(1, 6)} | {(7, 'r1'), (7, 'd1')} |
                {(i, 'c') for i in (7, 8, 9, 10, 13, 14)} |
                {(i, a) for i in (10, 13) for a in ('x0', 'r1')})
    assert extras == expected and max(uses.values()) == 3
    assert all(uses[i] == 2 + (a in extras) for a, i in addr.items() if i)
    M = len(names)
    assert M == 45 * N + 10 and uses.total() == 2 * M + 15
    counts = Counter(len(args) for args, _ in f + g)
    assert counts == {0: 3, 1: 2 * M - 21, 2: 18}
    assert sum(len(table) for _, table in f + g) == 4 * M + 33
    return addr, f, g


def apply(rows, vector):
    return tuple(table[0] if not args else table[vector[args[0]]] if len(args) == 1
                 else table[vector[args[0]] + 2 * vector[args[1]]]
                 for args, table in rows)


def audit(n):
    addr, F, G = tables(n)
    N = n + 1
    zero = (0,) * len(addr)
    assert apply(G, zero) == zero
    assert F[0] == G[0] == ((), (0,))
    v = zero
    laps = 0

    def edge():
        nonlocal v
        after = apply(F, v)
        assert after[0] == 0 and after != v and apply(G, after) == v
        v = after

    def steps(count):
        nonlocal laps
        for _ in range(15 * count):
            edge()
        laps += count

    def check_counter(x):
        expected = {(0, 'z'), (0, 'c'), (0, f'x{n}'), (0, f'd{n}')}
        expected |= {(0, f'x{i}') for i in range(n) if (x >> i) & 1}
        assert v == tuple(int(t in expected) for t in addr), (n, x, laps)

    # Initial launch, then return from the top zero to the delimiter.
    steps(1 + n * n)
    for x in range(1 << n):
        check_counter(x)
        if x + 1 < (1 << n):
            k = (x ^ (x + 1)).bit_length() - 1
            steps((k + 1) * N)
    # Clear the n digits and delimiter, turn at the bottom one more
    # time, then let the return reach and travel with the delimiter.
    steps(3 * n + 1)
    assert v[addr[0, 'r1']] == v[addr[0, 'd1']] == 1
    for _ in range(6):
        edge()
    assert apply(G, apply(F, v)) != v
    assert laps == N * (1 << N)
    return 15 * laps + 6


if __name__ == '__main__':
    for n in range(1, 7):
        print('digits', n, 'verified bank transitions', audit(n))
