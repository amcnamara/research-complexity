"""Exhaust the mutuality tests for three simultaneously available arms.
Words are little endian. A truth vector packs one bit per tail."""
from itertools import product

m = 64
q, t, b, r = range(4)
zero, one, two, tag = range(4)  # 0, witness, t XOR witness, t
helpers = (8, 40)


def gate(i, j, fun):
    if i > j:
        return gate(j, i, lambda x, y: fun(y, x))
    assert 0 <= i < j < m
    return i, j, tuple(fun(k & 1, k >> 1) for k in range(4))


xor = lambda x, y: x ^ y
both = lambda x, y: x & y
copy = lambda x, y: x


def labels(halves):
    return [(4+a+32*x, 12+a+32*y) for a, (x, y) in enumerate(halves)]


def printer(pairs, types, control):
    S = [gate(*helpers, xor)]*m
    P = [gate(*helpers, both)]*m
    S[t] = P[t] = gate(t, q, copy)
    S[r], P[r] = gate(r, t, both), gate(r, t, copy)
    S[q] = gate(t, q, lambda h, y: h & (1-y))
    P[q] = gate(t, b, both)
    S[b] = gate(t, q, lambda h, y: (1-h) | y)
    P[b] = gate(t, q, lambda x, y: 0)
    for name in helpers:
        for a, fun in enumerate((lambda x, y: 0, lambda x, y: y, xor, copy)):
            S[name+a] = P[name+a] = gate(t, r, fun)
    for (i, j), kind, mark in zip(pairs, types, control):
        # kind 0 varies the successor offset. kind 1 varies the predecessor.
        A, B = (mark, tag) if kind == 0 else (tag, mark)
        S[i] = gate(j, helpers[1-j//32]+A, xor)
        P[j] = gate(i, helpers[1-i//32]+B, both)
    return S, P


def delta(old, new):
    out = set()
    for d, (before, after) in enumerate(zip(old, new)):
        for i, (u, v) in enumerate(zip(before, after)):
            assert u[2] == v[2]
            for col in range(2):
                diff = u[col] ^ v[col]
                out.update((d, i, col, j) for j in range(6) if diff >> j & 1)
    return out


def expect(pairs, types, control):
    out = {(0, 1 << b)}
    for witness in (0, 1):
        if any(mark and witness != mark-1 for mark in control):
            continue
        base = (1 << t) | (witness << r)
        for start in helpers:
            base |= ((witness << 1) | ((1-witness) << 2) | 8) << start
        for vals in product(*[(0, 1) if kind == 0 else (0,) for kind in types]):
            x, y = base, base
            for (i, j), kind, v in zip(pairs, types, vals):
                x |= v << j
                y |= (v if kind == 0 else 1) << i
            out.update(((x, y | (1 << q)), (x | (1 << q), y | (1 << b))))
    return out


def run(pairs, types, control, initial):
    S, P = printer(pairs, types, control)
    expected_flips = {(k, ij[k], 1-ij[1-k]//32, v-1)
                      for ij, k, v in zip(pairs, types, control) if v}
    assert delta(initial, (S, P)) == expected_flips
    assert all(row[2][0] == 0 for row in P)
    # Helper zero output is a constant in S. Consequently every default
    # P row is zero on every possible arrival, regardless of the tail.
    free = [q, t, b, r, *(s+j for s in helpers for j in (1, 2, 3)), *(j for i, j in pairs)]
    count = 1 << len(free)
    mask = (1 << count)-1
    src = [0]*m
    for j, i in enumerate(free):
        src[i] = mask // ((1 << (1 << j))+1) << (1 << j)

    def apply(rows, word):
        result = []
        for i, j, table in rows:
            value = 0
            for a, active in enumerate(table):
                if active:
                    value |= (word[i] if a & 1 else mask ^ word[i]) & (
                        word[j] if a & 2 else mask ^ word[j])
            result.append(value)
        return result

    dst = apply(S, src)
    back = apply(P, dst)
    assert all(S[s][2] == (0, 0, 0, 0) for s in helpers)
    assert all(row == gate(*helpers, both) or row[2] == (0,)*4
               for i, row in enumerate(P) if i not in free)
    ok = mask
    for a, x in zip(back, src):
        ok &= mask ^ (a ^ x)
    def decode(v, j):
        return sum((z >> j & 1) << i for i, z in enumerate(v))
    found = set()
    while ok:
        index = (ok & -ok).bit_length()-1
        found.add((decode(src, index), decode(dst, index)))
        ok &= ok-1
    assert found == expect(pairs, types, control)
    assert sum((y & 1)-(x & 1) for x, y in found) == 0
    return count, len(expected_flips), len(found)


if __name__ == '__main__':
    tests = tails = changes = edges = 0
    halves = list(product((0, 1), repeat=2))
    for a in range(4):
        pairs = labels([halves[(a+i) % 4] for i in range(3)])
        for types in product((0, 1), repeat=3):
            initial = printer(pairs, types, (0,)*3)
            for control in product((0, 1, 2), repeat=3):
                c, h, e = run(pairs, types, control, initial)
                tails += c
                changes += h
                edges += e
                tests += 1
    print('prints', tests, 'tails', tails, 'changed digits', changes, 'edges', edges)
