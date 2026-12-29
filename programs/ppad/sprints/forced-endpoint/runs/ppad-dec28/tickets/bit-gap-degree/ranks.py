"""Finite rank comparisons of the specified rows in profiles.md.

Use integer row operations for the real column spaces. Modulo two, pack
the same columns into Python integers. No value is assigned off promise.
"""
from math import comb, gcd


def profiles(n, t, pos, x, y, fixed):
    # A listed face, if present, is chosen to vote zero. Reflection of sides
    # handles one votes by reflecting the winding interval and answer.
    for k in range(n if fixed else t-pos+1, n+1):
        for A in range(k+1-pos):
            for B in range(k-t+pos):
                D = A+B+1-k
                if -x <= D <= y+1 and 3*abs(2*D-1) >= 2*k-1:
                    yield k-1, A, B, int(D > 0)


def orders(d):
    for i in range(d+1):
        for j in range(d+1-i):
            yield i, j, d-i-j


def binary(S):
    span = {}

    def reduce(v):
        while v and v.bit_length() in span:
            v ^= span[v.bit_length()]
        return v

    target = sum(t << z for z, (*_, t) in enumerate(S))
    if not S:
        return 0
    max_degree = max(2*k+1 for k, *_ in S)
    masks = [[sum(1 << z for z, row in enumerate(S) if row[h] & j == j)
              for j in range(max_degree+1)] for h in range(3)]
    X, Y, Z = masks
    for d in range(max_degree+1):
        for i, j, l in orders(d):
            v = reduce(X[i] & Y[j] & Z[l])
            if v:
                span[v.bit_length()] = v
        target = reduce(target)
        if not target:
            return d
    raise AssertionError('binary upper bound')


def real(S):
    if not S:
        return 0
    span = {}

    def reduce(v):
        while v and (h := max(v)) in span:
            block = span[h]
            p, q = block[h], v[h]
            v = {z: a for z in v.keys() | block.keys()
                 if (a := p*v.get(z, 0)-q*block.get(z, 0))}
            g = gcd(*v.values())
            if g > 1:
                v = {z: a//g for z, a in v.items()}
        return v

    target = {z: 1 for z, (*_, t) in enumerate(S) if t}
    for d in range(max(2*k+1 for k, *_ in S)+1):
        for i, j, l in orders(d):
            v = reduce({z: value for z, (k, A, B, _) in enumerate(S)
                        if (value := comb(k, i)*comb(A, j)*comb(B, l))})
            if v:
                span[max(v)] = v
        target = reduce(target)
        if not target:
            return d
    raise AssertionError('real upper bound')


def tables(n, t):
    b, r = [0]*(2*n), [0]*(2*n)
    computed = 0
    for pos in range(t+1):
        for x in range(n):
            for y in range(n):
                C = 1+x+y
                S = list(profiles(n, t, pos, x, y, False))
                b[C], r[C] = max(binary(S), b[C]), max(real(S), r[C])
                computed += 1
    for C in range(1, 2*n):
        # A shorter crossing interval can be extended within the same square.
        assert b[C-1] <= b[C] <= min(C, 1 << (n-1).bit_length())
        assert r[C-1] <= r[C] <= min(C, 2*((2*n-1)//3)+1-t)
        assert min(C, n-t) <= min(r[C], b[C])
    assert r[-1] == 2*((2*n-1)//3)+1-t
    if n == 4:
        assert b[1:] == [1, 2, 3, 4, 4, 4, 4]
        assert r[1:] == ([1, 2, 3, 3, 3, 4, 4] if t else [1, 2, 3, 4, 4, 4, 5])
    print('n', n, 't', t, 'binary', b[1:], 'real', r[1:])
    return computed


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    print(sum(tables(n, t) for n in range(1, 7) for t in range(2)),
          'interval/list combinations in each field')
    for q in (2, 4, 8):
        n = 3*q
        for t in (0, 1):
            top = binary(list(profiles(n, t, t, n-1, n-1, True)))
            free = max(binary(list(profiles(n, t, pos, n-1, n-1, False)))
                       for pos in range(t+1))
            print('n', n, 't', t, 'binary fixed with left positives', top,
                  'unknown population worst case', free)
            assert (top, free) == (2*q, 3*q)
