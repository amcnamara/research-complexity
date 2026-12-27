"""Check reverse compression over F2. A tuple of x names is a formal monomial.
Placeholder repetitions must survive after restoration. Only the y flags and
the interval-indexed path symbols undergo Boolean multilinearization.
"""
from collections import defaultdict
from functools import cache
from itertools import chain
from markers import parity, words


one = {()}


def mul(*factors):
    acc = one
    for f in factors:
        acc = parity(tuple(sorted(a+b)) for a in acc for b in f)
    return acc


def reverse(A, k, B):
    b, paths = [], []
    for h, (op, l, r) in enumerate(B):
        w = defaultdict(set)
        if op == 'x':
            value = {(l,)}
            w[h] = one ^ value
        elif op == 'c':
            value = one if l else set()
        else:
            if op == '*':
                value = mul(b[l], b[r])
                w[h] = one
            else:
                value = b[l] ^ b[r]
            for child, sibling in [(l, r), (r, l)]:
                for end, weight in paths[child].items():
                    w[end] ^= mul(weight, b[sibling]) if op == '*' else weight
        b.append(value)
        paths.append(w)

    restore = {(): b[-1]}

    @cache
    def layer(g, start, length):
        acc = set()
        for h, value in paths[g].items():
            if not value:
                continue
            path = start, length, g, h
            restore[path] = value
            op, l, r = B[h]
            if length == 1 and op == 'x':
                acc ^= {((l,), (path,))}
            if op == '*':
                for j in range(1, length):
                    for u, p in layer(l, start, j):
                        for v, q in layer(r, start+j, length-j):
                            acc ^= {(u+v, (path,)+p+q)}
        return acc

    H = {((), ((),))}
    for t in range(1, k+1):
        H |= layer(len(B)-1, 0, t)
    F = set()
    for S in A:
        assert len(S) == len(set(S)) <= k
        pad = tuple(range(-k, -len(S)))
        for y, aux in H:
            assert len(set(aux)) == len(aux) and k + len(y) + len(aux) <= 4*k-1
            F ^= {(frozenset(S + pad + y), frozenset(aux))}
    out = set()
    for flags, aux in F:
        if len(flags) == k:
            coeff = {tuple(sorted(j for j in flags if j >= 0))}
            out ^= mul(coeff, *(restore[m] for m in aux))
    expected = parity(tuple(sorted(set(s+t))) for s in A for t in b[-1])
    return out, expected, len(H), len(F)


def test():
    x = ('x', 0, 0)
    variables = [('x', i, 0) for i in range(8)]
    powers = [x] + [('*', i, i) for i in range(6)]
    # Powers cancel only after commutation at the original output.
    square = [x, ('x', 1, 0), ('+', 0, 1), ('*', 2, 2),
              ('*', 0, 0), ('*', 1, 1), ('+', 4, 5), ('+', 6, 3), ('+', 7, 1)]
    high = variables + [('*', 0, 1)] + [('*', j+6, j) for j in range(2, 8)]
    B = [square, high, [x, ('*', 0, 0), ('+', 1, 1), ('+', 2, 0)],
         [*high, ('+', len(high)-1, 0)], [('c', 1, 0)], [('c', 0, 0)]]
    cases = []
    for dag in B:
        for k in [1, 2, 3]:
            a = {(), (1,), tuple(range(k))}
            got, expected, h, f = reverse(a, k, dag)
            assert got == expected
            cases.append((h, f))
    assert words(powers, 64) == {(0,)*64}
    # Non-multilinear B leaves unmarked powers untouched.
    got, expected, _, _ = reverse({(1,)}, 1, powers)
    assert got == {(0,)*64+(1,)} != expected
    print("reverse tests", len(cases), "largest expansion pair", max(cases))
    print("outside multilinear B: residual degree", max(map(len, got)))


if __name__ == "__main__":
    test()
