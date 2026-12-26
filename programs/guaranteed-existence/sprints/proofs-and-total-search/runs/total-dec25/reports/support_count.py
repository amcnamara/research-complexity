"""Check the support argument and formal proof on small inputs, with exact arithmetic."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import comb, factorial
from fractions import Fraction


def star(vertices, i):
    return tuple((i, j) for j in vertices if i != j)


def expansion(v):
    """Formal F(v) = 1 minus the sum of stars. H(i,j) denotes xij+xji-1.
    Each yield is sign, axiom type, axiom edges, multiplier edges.
    """
    n = len(v)
    if n == 1:
        return
    if n == 2:
        yield -1, 'H', (v,), ()
        return
    if n == 3:
        i, j, k = v
        a, b, c = (i, j), (j, k), (k, i)
        A, B, C = (j, i), (k, j), (i, k)
        yield 1, 'T', (a, b, c), ()
        yield 1, 'T', (A, B, C), ()
        for x, terms in ((a, [(-1, (b,)), (-1, (B, C))]),
                         (b, [(-1, (c,)), (-1, (C,)), (1, (a, C))]),
                         (c, [(-1, (a,)), (-1, ()), (1, (a,)),
                              (1, (b,)), (-1, (a, b))])):
            for sign, term in terms:
                yield sign, 'H', (x,), term
        return
    left, right = v[:(n+1)//2], v[(n+1)//2:]
    yield from expansion(right)
    for i in left:
        for scale, child in ((1, right+(i,)), (-1, right)):
            for sign, typ, axiom, term in expansion(child):
                yield scale*sign, typ, axiom, term+star(left, i)
        for j in right:
            yield 1, 'H', ((i, j),), star(left, i)+star(right, j)
    for j in right:
        for sign, typ, axiom, term in expansion(left+(j,)):
            yield sign, typ, axiom, term+star(right, j)


def check_proof(n):
    v = tuple(range(n))
    poly = Counter()
    cols = Counter()
    count = 0

    def add(scale, edges):
        assert len(edges) <= n
        poly[tuple(sorted(edges))] += scale

    for sign, typ, ax, term in expansion(v):
        count += 1
        if typ == 'H':
            (a, b), = ax
            add(sign, term + ((a, b),))
            add(sign, term + ((b, a),))
            add(-sign, term)
        else:
            assert typ == 'T' and len(ax) == 3
            assert len({i for i, j in ax}) == 3
            assert sorted(i for i, j in ax) == sorted(j for i, j in ax)
            add(sign, ax+term)
            cols[frozenset(ax+term)] += sign
    for i in v:
        add(1, star(v, i))
        cols[frozenset(star(v, i))] += 1
    assert {k: val for k, val in poly.items() if val} == {(): 1}
    print(n, count+n, sum(x != 0 for x in cols.values()))
    return [k for k, val in cols.items() if val]


@cache
def cover(edges):
    if not edges:
        return 0
    a, b = min(edges)
    return 1 + min(cover(frozenset(e for e in edges if x not in e)) for x in (a,b))


def test_restrictions(n, m, cols):
    r = (m+1).bit_length()-1
    seen = 0
    for block in combinations(range(n), m):
        inside = set(block)
        for tail in permutations(set(range(n))-inside):
            pos = {v: i for i, v in enumerate(tail)}
            def survives(w):
                return all(i in inside or (j in pos and pos[i] < pos[j]) for i,j in w)
            assert any(cover(frozenset((i,j) for i,j in w if j in inside)) >= r
                       for w in cols if survives(w))
            seen += 1
    assert seen == factorial(n)//factorial(m)
    print(n, m, seen, "restrictions")


def test_hits():
    # Enumerate the hypergeometric count law, with a less favorable bound of
    # 2^(h-q) even when h>q. Test all cutoffs from the same distribution.
    cases = 0
    for n in range(5, 61):
        for m in range(1, n//5+1):
            for q in range(n//2+1):
                hit = 0
                for h in range(m, 0, -1):
                    hit += comb(2*q, h)*comb(n-2*q, m-h)*2**h
                    assert (hit*n**h*50**q <=
                            comb(n, m)*2**q*(5*m)**h*49**q)
                    cases += 1
    print(cases, "tail estimates")
    # If the tail constraint were dropped, a perfect matching hits every label.
    assert 1 > Fraction(5*3, 32)**2


if __name__ == '__main__':
    print("labels, formal occurrences, distinct nonzero violation terms")
    for size in range(2, 17):
        columns = check_proof(size)
        if size == 8:
            test_restrictions(size, 3, columns)
            test_restrictions(size, 7, columns)
    test_hits()
