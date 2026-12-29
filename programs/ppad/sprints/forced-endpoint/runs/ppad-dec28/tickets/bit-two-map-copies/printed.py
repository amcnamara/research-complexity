"""Printed layer of the timed lookups. Primary tapes and correct operation
declarations are boundary data. Print, parse and run both updates on every
adjacency of a sample tape, including the zero convention. See result.md.
"""
from functools import cache
from itertools import product
from random import Random

D = 16
F = D+2
T = 2*F+1
COPY, SECOND, OR, AND, MASK, NEG = 12, 10, 14, 8, 4, 1


def program(m):
    # Index within a reply is (word, row, old argument).
    k = (m-1).bit_length()
    slots = list(product(range(2), range(m), range(2)))
    rules = [{}, {}]
    inputs, reps, signs = {}, [], set()
    coords = [None, None]  # two blank inputs including a smaller dummy

    def alloc(desc=None):
        i = len(coords)
        coords.append(desc)
        return i

    @cache
    def primary(age, typ, j):
        assert abs(age) <= T-2
        i = alloc()
        inputs[i] = age, typ, j
        return i

    def put(side, i, a, b, table):
        assert i not in rules[side] and a != b
        rules[side][i] = a, b, table

    @cache
    def span(l, h, typ, j):
        if l == h:
            return primary(l, typ, j)
        i = alloc((l, h, typ, j))
        tree(i, l, h, typ, j)
        return i

    def tree(i, l, h, typ, j):
        mid = (l+h)//2
        for side, delta in enumerate((-1, 1)):
            put(side, i, span(l+delta, mid+delta, typ, j),
                span(mid+1+delta, h+delta, typ, j), OR)

    # Reserve an aligned operand interval per physical lookup group.
    while len(coords) % (1 << k):
        alloc()
    roots = {}
    for side, word in product((0, 1), repeat=2):
        roots[side, word] = len(coords)
        for j in range(1 << k):
            alloc()
    for side, word in roots:
        b = roots[side, word]
        delta = 2*side-1
        for j in range(m):
            coords[b+j] = (-F+delta, F+delta, side, word*m+j)
            tree(b+j, *coords[b+j])

    # First name fixed; the low bits of the second are the literal.
    literal = {}
    for side in (0, 1):
        for j, (word, row, arg) in enumerate(slots):
            i, no, yes = alloc(), alloc(), alloc()
            reps.append((i, no, yes, side, j))
            signs.add(no)
            literal[side, i] = j
            put(side, i, 0, roots[side, word], SECOND)
            old = 2+2*side
            put(1-side, i, yes, span(F, F+1, old+1, j), OR)
            for how, delta in enumerate((1, -1)):
                mask = span(F-delta, F+1-delta, old, j)
                put(how, no, i, mask, NEG)
                put(how, yes, i, mask, MASK)
            for test, tab in ((no, AND), (yes, MASK)):
                a, b, c = alloc(), alloc(), alloc()
                for how in (0, 1):
                    put(how, a, test, i, tab)
                    put(how, b, a, c, MASK)
                    put(how, c, b, 1, COPY)
    n = len(coords)
    w = (n-1).bit_length()

    def printed(side, names):
        data = []
        for i, (a, b, tab) in rules[side].items():
            if (side, i) in literal:
                b |= names[literal[side, i]]
            assert a < n and b < n and a != b
            t = sum((((tab >> (2*(x ^ (a in signs))+(y ^ (b in signs))))
                      & 1) ^ (i in signs)) << (2*x+y) for x, y in product(range(2), repeat=2))
            if a > b:
                a, b = b, a
                t = (t & 9) | ((t & 2) << 1) | ((t & 4) >> 1)
            data.append((i, (a << (w+4)) | (b << 4) | t))
        return dict(data)

    def parsed(pr):
        return [(i, row >> (w+4), (row >> 4) & ((1 << w)-1), row & 15)
                for i, row in pr.items()]

    for side in (0, 1):
        base = printed(side, [0]*len(slots))
        for j, shift in product(range(len(slots)), range(k)):
            names = [0]*len(slots)
            names[j] ^= 1 << shift
            diff = [(i, z ^ base[i]) for i, z in printed(side, names).items()
                    if z != base[i]]
            assert len(diff) == 1 and diff[0][1] == 1 << (4+shift)
            assert literal[side, diff[0][0]] == j

    def run(names, changes):
        def read(x):
            return tuple(x >> (word*m+a) & 1
                         for a, (word, _, _) in zip(names, slots, strict=True))
        # Physical values only. e and e AND c from declared replies.
        states = [(0, 0)]
        meta = []
        for side, cmd, arg in changes:
            v = list(states[-1])
            a, b = v[side], v[1-side]
            if cmd == 'xor':
                v[side] ^= b
                e = (1,)*len(slots)
            elif cmd == 'load':
                if side:
                    v[side] = 0
                else:
                    assert a == 0
                    v[side] = arg
                e = (1,)*len(slots)
            elif cmd == 'refine':
                if side:
                    v[side] &= ~b
                else:
                    assert arg & ~b == a
                    v[side] = arg
                e = read(b)
            else:
                assert cmd == 'idle'
                e = (0,)*len(slots)
            older = v[side] if side else a
            c = read(older)
            z = (0,)*len(slots)
            entry = [z, z, z, z]
            entry[2*side:2*side+2] = [e, tuple(x & y for x, y in zip(e, c))]
            meta.append(entry)
            states.append(tuple(v))
        meta.append([(0,)*len(slots)]*4)
        assert not any(states[0]) and not any(states[1])

        def label(t):
            def fetch(age, typ, j):
                if (t-age) % T:
                    return 0
                ii = (t-age)//T
                if not 0 <= ii < len(states):
                    return 0
                return (states[ii][typ] >> j & 1) if typ < 2 else meta[ii][typ-2][j]
            z = [0]*n
            for i, cell in inputs.items():
                z[i] = fetch(*cell)
            for i, rec in enumerate(coords):
                if rec is not None:
                    l, h, typ, j = rec
                    z[i] = max(fetch(age, typ, j) for age in range(l, h+1))
            u = (t+F)//T
            val = [read(x) for x in states[u]]
            for i, no, yes, side, j in reps:
                z[i] = val[side][j]
                e = fetch(F, 2+2*side, j) | fetch(F+1, 2+2*side, j)
                z[no] = int(not e and not z[i])
                z[yes] = z[i] & (1-e)
            for i in signs:
                z[i] ^= 1
            return z

        steps = [parsed(printed(side, names)) for side in (0, 1)]

        def check(side, x, y):
            for i, a, b, table in steps[side]:
                assert y[i] == (table >> (2*x[a]+x[b])) & 1, (side, i, a, b)

        prev = label(-1)
        assert not any(prev)
        check(1, prev, prev)
        for t in range(len(changes)*T+1):
            cur = label(t)
            check(0, prev, cur)
            check(1, cur, prev)
            prev = cur
        return len(steps[0]), len(changes)*T+1
    return n, run


if __name__ == '__main__':
    m = 3
    n, run = program(m)
    rng = Random(122)
    W, V = 0b100110, 0b110101
    changes = [(0, 'idle', 0), (0, 'load', W),
               (0, 'xor', 0), (1, 'xor', 0), (0, 'xor', 0),
               (0, 'load', V & ~W), (0, 'refine', V),
               (1, 'refine', 0), (1, 'load', 0), (0, 'idle', 0)]
    total = 0
    for names in [[j]*(4*m) for j in range(m)] + [[rng.randrange(m) for _ in range(4*m)]]:
        records, edges = run(names, changes)
        total += edges
    print('boundary plus internal cells', n, 'records per direction', records,
          'tested transitions', total, 'literal flips per direction', 4*m*(m-1).bit_length())
