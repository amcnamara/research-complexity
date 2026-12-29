"""Finite falsification tests for the two hand-built templates, using zero-based ports."""

from itertools import product

BITS = (0, 1)


def row(names, function):
    values = tuple(int(function(*x)) for x in product(BITS, repeat=len(names)))
    assert len(set(names)) == len(names) and set(values) <= set(BITS)
    return tuple(names), values


def copy(i):
    return row([i], lambda x: x)


def const(x):
    return row([], lambda: x)


def at(r, v):
    names, values = r
    j = 0
    for i in names:
        j = 2 * j + v[i]
    return values[j]


def encode(m, k, s, p):
    """Unary length, arity, indices and zero-padded truth table for each output."""
    assert len(s) == len(p) == m
    w, a = m.bit_length(), k.bit_length()
    out = ['1' * m, '0']
    for names, table in s + p:
        assert len(names) <= k and all(0 <= i < m for i in names)
        out.append(f'{len(names):0{a}b}')
        out.extend(f'{i+1:0{w}b}' for i in names)
        out.append('0' * (w * (k - len(names))))
        out.append(''.join(map(str, table)).ljust(2 ** k, '0'))
    bits = ''.join(out)
    assert len(bits) == m + 1 + 2 * m * (a + w * k + 2 ** k)
    return bits


def check(m, k, s, p, expected, answer, mixed):
    # Compare the actual mutual edges on every string with independently listed edges.
    zero = (0,) * m
    assert tuple(at(r, zero) for r in p) == zero
    edges = set()
    for u in product(BITS, repeat=m):
        v = tuple(at(r, u) for r in s)
        if all(at(r, v) == x for r, x in zip(p, u)):
            edges.add((u, v))
    assert edges == expected
    src, dst = ({e[i] for e in edges} for i in BITS)
    assert zero in src - dst
    colours = {v[0] for v in (src ^ dst) - {zero}}
    assert colours == ({0, 1} if mixed else {answer})
    return encode(m, k, s, p)


def pairs():
    # All 256 maps F on two bits, including no fixed points and multiple pairs.
    total = mixed = 0
    for f, b, d in product(product(range(4), repeat=4), BITS, BITS):
        z = list(product(BITS, repeat=2))
        s = [row([1], lambda t: b ^ (d & t)), copy(1), const(1)]
        p = [row([1], lambda t: b & t), copy(1), const(0)]
        for i in BITS:
            s.append(((3, 4), tuple(z[j][i] for j in f)))
            p.append(row([1, 3+i], lambda t, x: t & x))
        expected = {((0,) * 5, (b, 0, 1) + z[f[0]])}
        expected.update(((b, 1, 0) + z[j], (b ^ d, 1, 1) + z[j])
                        for j, fj in enumerate(f) if j == fj)
        free = bool(d and len(expected) > 1)
        check(5, 2, s, p, expected, b, free)
        total += 1
        mixed += free
    print(f'Pairs: {total} descriptions, {mixed} mixed, {total * 32} vertices')


def path(gates, b, d, promote=False):
    # Clock port i is i, data port i is L+i (one-based i). Colour port is 0.
    g = len(gates)
    L = g + 3
    m = 1 + L + g
    s = [row([g+2, g+1, L+g],
             lambda a, e, h: (a & (h if promote else b)) | ((1-e) & h))]
    p = [row([g+2, g+3, L+g], lambda a, e, h: a & (1-e) & h)]
    for i in range(1, L+1):
        s.append(copy(i-1) if i > 1 else const(1))
        if i == L:
            p.append(const(0))
        elif i == g+1:
            p.append(row([i, i+1, i+2], lambda a, e, f: a & e & ((1-d) | f)))
        else:
            p.append(row([i, i+1], lambda a, e: a & e))
    values = ()
    for i, (parents, table) in enumerate(gates, 1):
        # Gate inputs use zero-based indices in the list of earlier gates.
        values += (at((parents, table), values),)
        deps = tuple(L+1+j for j in parents)
        s.append(((i-1,) + deps, (0,) * len(table) + table) if i > 1 else (deps, table))
        p.append(row([i+1, L+i], lambda a, x: a & x))
    h = values[-1]
    last = h if promote else b
    seq = []
    for t in range(L+1):
        colour = h if t == g+1 else last if t == L else 0
        seq.append((colour,) + (1,) * t + (0,) * (L-t) +
                   values[:t] + (0,) * max(g-t, 0))
    edges = {(seq[t], seq[t+1]) for t in range(L) if not (d and t == g+1)}
    assert sum(u[0] < v[0] for u, v in edges) == h + last
    assert sum(u[0] > v[0] for u, v in edges) == (1-d)*h
    free = bool(d and (h or last))
    text = check(m, 3, s, p, edges, last, free)
    return text, free, 2 ** m


def circuits():
    for x in BITS:
        yield [const(x)]
        for unary in product(BITS, repeat=2):
            yield [const(x), ((0,), unary)]
        for y, table in product(BITS, product(BITS, repeat=4)):
            yield [const(x), const(y), ((0, 1), table)]


def diff(x, y):
    return {i for i, (a, b) in enumerate(zip(x, y, strict=True)) if a != b}


def paths():
    total = vertices = mixed = promotions = 0
    for gates in circuits():
        for b, d in product(BITS, repeat=2):
            text, free, n = path(gates, b, d)
            m = 2*len(gates) + 4
            table_start = m + 1 + 2 + 3*m.bit_length()
            assert int(text[table_start+6]) == b
            total += 1
            mixed += free
            vertices += n
            if b == d == 0:
                changed, free2, n2 = path(gates, b, d, True)
                assert diff(text, changed) == {table_start+7} and not free2
                vertices += n2
                promotions += 1
    print(f'Paths: {total} controls, {mixed} mixed, {promotions} promotions, {vertices} vertices')


if __name__ == '__main__':
    pairs()
    paths()
