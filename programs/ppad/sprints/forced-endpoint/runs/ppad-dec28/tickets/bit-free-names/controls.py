"""Small explicit two-map controls. One-based names, arity three maximum."""
from itertools import permutations, product

BITS = (0, 1)


def row(names, fn):
    assert len(set(names)) == len(names) <= 3
    return tuple(names), tuple(int(fn(*v)) for v in product(BITS, repeat=len(names)))


def at(spec, u):
    names, values = spec
    a = 0
    for name in names:
        a = 2*a + u[name-1]
    return values[a]


def raw(s, p):
    m = len(s)
    assert m == len(p)
    w = m.bit_length()
    data = ['1'*m, '0']
    for names, table in s+p:
        assert all(1 <= a <= m for a in names) and set(table) <= set(BITS)
        data.append(f'{len(names):02b}')
        data.extend(f'{a:0{w}b}' for a in names)
        data.append('0'*((3-len(names))*w))
        data.append(''.join(map(str, table)).ljust(8, '0'))
    bits = ''.join(data)
    assert len(bits) == m+1+2*m*(10+3*w)
    return bits


def edges(s, p):
    m = len(s)
    assert tuple(at(spec, (0,)*m) for spec in p) == (0,)*m
    result = set()
    for u in product(BITS, repeat=m):
        v = tuple(at(spec, u) for spec in s)
        if all(at(spec, v) == val for spec, val in zip(p, u)):
            result.add((u, v))
    return result


def returns(s, p):
    return {i for i, (names, _) in enumerate(p, 1)
            if i in names or any(i in s[j-1][0] for j in names)}


def diff(a, b):
    return {i for i, (u, v) in enumerate(zip(a, b, strict=True)) if u != v}


def const(b):
    return row([], lambda: b)


def moving():
    prints, sets = [], []
    check = row([4, 1], lambda x, y: x & (1-y))
    for j in (2, 3):
        s = [const(1), const(0), const(0), row([j], lambda v: v)]
        p = [const(0), check, check, const(0)]
        assert edges(s, p) == {((0, 0, 0, 0), (1, 0, 0, 0))}
        sets.append(returns(s, p))
        prints.append(raw(s, p))
    assert sets == [{2}, {3}] and len(diff(*prints)) == 1
    print('Moving return:', sets)


def extend_row(spec):
    # Keep names 2 and 3 out of all dummy slots so each address can
    # change between these two values without changing a dummy.
    names, table = spec
    dummies = tuple(i for i in range(4, 16) if i not in names)[:3-len(names)]
    padded = tuple(entry for entry in table for _ in range(1 << len(dummies)))
    return names+dummies, padded


def path(x, y, gate, triple, full):
    # Gate registers have names 2..6. The clocks follow them. Name 15 is
    # one padding bit, so all 2^15 words can be checked individually.
    g = 5
    length = g + 3
    clock = lambda i: 1 + g + i
    s = [row([clock(g+2), clock(g+1), 6], lambda a, b, z: (a | (1-b)) & z)]
    p = [row([clock(g+2), clock(g+3), 6], lambda a, b, z: a & (1-b) & z)]
    s += [const(0), row([clock(1)], lambda a: a),
          row([clock(2), 2+x], lambda a, z: a & z),
          row([clock(3), 2+y], lambda a, z: a & z),
          row([clock(4), 4, 5], lambda a, u, v: a & gate(u, v))]
    p += [row([clock(i+1), i+1], lambda a, z: a & z) for i in range(1, g+1)]
    s += [const(1)] + [row([clock(i-1)], lambda a: a) for i in range(2, length+1)]
    p += [row([clock(i), clock(i+1)], lambda a, b: a & b)
          for i in range(1, length)] + [const(0)]
    s.append(row(triple, lambda *_: 0))
    p.append(row(triple[::-1], lambda *_: 0))
    if full:
        s, p = [list(map(extend_row, side)) for side in (s, p)]
        assert all(len(names) == 3 for names, _ in s+p)
    h = gate(x, y)
    values = (0, 1, x, y, h)
    words = [((h if t in (g+1, length) else 0),) + values[:t] + (0,)*max(0, g-t)
             + (1,)*t + (0,)*(length-t) + (0,) for t in range(length+1)]
    assert len(s) == 15 and words[-1][0] == h
    assert edges(s, p) == set(zip(words, words[1:]))
    return raw(s, p)


def paths():
    prints = set()
    for gate, triple, full in product((lambda x, y: x & y, lambda x, y: x ^ y),
                                ((1, 2, 3), (15, 14, 1)), BITS):
        face = {(x, y): path(x, y, gate, triple, full) for x, y in product(BITS, repeat=2)}
        for xy, text in face.items():
            # Unary header, 22-bit rows, low bit of the second four-bit name.
            slots = {16 + (3+i)*22 + 9 for i, v in enumerate(xy) if v}
            assert diff(face[0, 0], text) == slots
            assert text not in prints
            prints.add(text)
    print('Name-only paths:', len(prints), 'prints,', (1 << 15)*len(prints), 'vertices')


def padding():
    # Two core bits and two nullary slots. Allow either the core or the
    # additional registers to be named. The second row of P reads the pad.
    seen = set()
    for names in permutations(range(1, 5), 2):
        for bits in product(BITS, repeat=2):
            s = [row([2], lambda a: a), row([2], lambda a: 1-a),
                 const(bits[0]), const(bits[1])]
            p = [const(0), row(names, lambda a, b: a ^ b), const(0), const(0)]
            e = edges(s, p)
            if any(bits):
                # Every edge lands outside the set of possible tails.
                assert not ({u for u, _ in e} & {v for _, v in e})
            else:
                # A zero-padded product recovers the smaller mutual graph.
                core = [row([1, 2], lambda u, v: at(spec, (u, v, 0, 0))) for spec in p[:2]]
                assert e == {(u+(0, 0), v+(0, 0)) for u, v in edges(s[:2], core)}
            seen.add(raw(s, p))
    assert len(seen) == 48
    print('Nullary padding, including changed names:', len(seen), 'prints')


def reduced():
    # Test extension from read coordinates even when output equations
    # outside them are nonconstant. No promise assumption is needed.
    from itertools import combinations
    total = 0
    for j, k, a, b in product((2, 3), (2, 3), BITS, BITS):
        s = [row([j], lambda x: x ^ a), const(1), row([1], lambda x: 1-x),
             row([k, 1], lambda x, y: x | y)]
        p = [const(0), row([k], lambda x: x), row([1], lambda x: b & x),
             row([j, 1], lambda x, y: x ^ y)]
        for size in range(1, 4):
            for read in combinations((1, 2, 3), size):
                if not {1, j, k}.issubset(read):
                    continue
                words = [v for v in product(BITS, repeat=4)
                         if all(not value for idx, value in enumerate(v, 1) if idx not in read)]
                expanded = set()
                for u, v in product(words, repeat=2):
                    if (all(at(s[i-1], u) == v[i-1] and at(p[i-1], v) == u[i-1]
                            for i in read)):
                        expanded.add((tuple(at(f, v) for f in p), tuple(at(f, u) for f in s)))
                assert expanded == edges(s, p)
                total += 1
    print('Extension from the read coordinates:', total)


if __name__ == '__main__':
    moving()
    paths()
    padding()
    reduced()
