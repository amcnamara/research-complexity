"""Pair-dependent flags for complemented products with selectors.
Inputs are words with bit zero fixed to one. An affine equation is the
mask whose parity against the input is required to vanish.
"""
from itertools import combinations_with_replacement
from math import prod
from random import Random

from exterior import anf, parity, positions, toggle
from translate import row_rank


def source(parts, complement=True):
    m = sum(parts)
    n = 4*m+len(parts)
    gates, blocks = [], []

    def both(a, b):
        gates.append((a, b))
        return 1 << (n+len(gates))

    def combine(terms):
        a, *others = terms
        for b in others:
            a = both(a, b)
        return a

    i, results = 0, []
    for j, k in enumerate(parts):
        s = 2 << (4*m+j)
        data = []
        for _ in range(k):
            data.append(((2 << (4*i), 4 << (4*i)), (8 << (4*i), 16 << (4*i))))
            i += 1
        blocks.append((s, data))
        A, B = (combine([both(*row[t]) ^ int(complement) for row in data])
                for t in range(2))
        results.append(A ^ both(s, A ^ B))
    out = combine(results)
    assert len(gates) == 4*m-1
    return n, blocks, anf(n, gates, out)


def active(blocks, x):
    return [pair[parity(x & s)] for s, rows in blocks for pair in rows]


def line(a, b, x, y):
    # One simultaneous affine equation through both points and the
    # resulting affine expression for the product.
    for p, q in ((a, b), (b, a)):
        if not parity(p & (x ^ y)):
            c = parity(p & x)
            return p ^ c, q if c else 0
    c = parity((a ^ b) & x)
    return a ^ b ^ c, a if c == 0 else 0


def flag(blocks, x, y):
    differing = [s for s, _ in blocks if (x ^ y) & s]
    if not differing:
        eqs = [s ^ parity(s & x) for s, _ in blocks]
        vals = []
        for a, b in active(blocks, x):
            e, v = line(a, b, x, y)
            eqs.append(e)
            vals.append(v ^ 1)
        value = vals[0]
        for v in vals[1:]:
            eq, value = line(value, v, x, y)
            eqs.append(eq)
        return eqs

    first = differing[0]
    T = first ^ parity(x & first)

    def pin(a):
        return a ^ parity(a & x) ^ (T if parity(a & (x ^ y)) else 0)

    eqs = [pin(s) for s, _ in blocks if s != first]

    def branch(point):
        data = active(blocks, point)
        for a, b in data:
            if a & point and b & point:
                return [pin(a), pin(b)]+[0]*(len(data)-2)
        return [pin(a if not (a & point) else b) for a, b in data]

    for e, f in zip(branch(x), branch(y), strict=True):
        eqs.extend((e, f))
    return eqs


def check(P, blocks, d, x, y):
    eqs = flag(blocks, x, y)
    assert len(eqs) == d-1
    F = P
    pivots = {}
    for j, e in enumerate(eqs, 1):
        assert parity(x & e) == parity(y & e) == 0
        for p, r in pivots.items():
            if p & e:
                e ^= r
        if e:
            p = 1 << (e.bit_length()-1)
            assert p > 1
            pivots[p] = e
            rhs = list(positions(e ^ p))
            new = set()
            for term in F:
                if term & p:
                    for v in rhs:
                        toggle(new, (term ^ p) | (v & ~1))
                else:
                    toggle(new, term)
            F = new
        assert max(map(int.bit_count, F), default=0) <= d+2-j
    assert all(x.bit_count() <= 1 for x in F)


def main():
    rng = Random(1907)
    for parts in ((2,), (1, 1), (1, 2), (2, 1), (1, 1, 1)):
        m, b = sum(parts), len(parts)
        n, blocks, P = source(parts)
        d = 2*m+b
        assert max(map(int.bit_count, P)) == d
        assert row_rank({v >> 1 for v in P}) == prod(4**(k+1)-4 for k in parts)
        assert sum(x.bit_count() == d for x in P) == 2**b
        words = range(1, 1 << (n+1), 2)
        yes = sum(all(not (x & a and x & v) for a, v in active(blocks, x))
                  for x in words)
        assert yes == 2**b * 12**m
        pairs = (combinations_with_replacement(words, 2) if n == 9 else
                 ((rng.choice(words), rng.choice(words)) for _ in range(1000)))
        count = 0
        for x, y in pairs:
            check(P, blocks, d, x, y)
            count += 1
        print("groups", parts, "pairs", count, "ones", yes)
    # Same highest layer with uncomplemented blocks.
    for m in (1, 2, 3):
        tops = [{v for v in source([1]*m, c)[2] if v.bit_count() == 3*m}
                for c in (False, True)]
        assert tops[0] == tops[1]
    print("opposite-branch controls passed")


if __name__ == "__main__":
    main()
