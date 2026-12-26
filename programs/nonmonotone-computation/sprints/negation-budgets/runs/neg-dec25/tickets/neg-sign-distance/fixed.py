"""Finite checks for fixed.md. Execute with python3 -B fixed.py."""
from itertools import combinations
from math import comb, isqrt

from check import (conjunction, digits, dual, encode, essential, lists, monotone,
                   price, volume)


def filler(i, j):
    return dual(conjunction((i, i, 1), (j, j, 1)))


def check_fillers():
    for p in range(5):
        for a, b in ((1, 2*p+2), (2, p+1)):
            left = (1 << a)-1
            right = ((1 << b)-1) << a
            f = tuple(x & left == left or x & right == right
                      for x in range(1 << (a+b)))
            assert essential(f)
            assert (a+b, *map(len, lists(f))) == filler(a, b) == (a+b, 2, 2*p+2)
    print("filler truth tables", 10)


def check_polynomial():
    cases = 0
    signs = set()
    for n in (10**6, 10**7+17, 10**8):
        base = isqrt(n)
        # A long OR makes the hard side longer than the radix expansion.
        for m in [*range(1, 33), 2*base+1]:
            for cut in (range(1, m+1) if m <= 32 else [1]):
                u, v = comb(m, cut), comb(m, cut-1)
                j, k = len(digits(u, base)), len(digits(v, base))
                hard = conjunction((m, u, v), (k, k, 1), (j-1, 1, j-1))
                easy = conjunction(encode(v, base), dual(encode(u, base)))
                assert hard[1:] == easy[1:] == (k*u, v+j)
                signs.add((hard[0] > easy[0]) - (hard[0] < easy[0]))
                p = abs(hard[0]-easy[0])
                small = filler(2, p+1)
                big = filler(1, 2*p+2)
                assert big[0]-small[0] == p
                if hard[0] <= easy[0]:
                    h, e = conjunction(hard, big), conjunction(easy, small)
                else:
                    h, e = conjunction(hard, small), conjunction(easy, big)
                assert h == e and h[1:] == (2*k*u, v+j+2*p+2)
                for q in (n**4, base**9-1, base**9, base**9+1, n**8):
                    g = len(digits(q-1, base))
                    b = q-1-h[2]-g
                    assert 1 <= b < base**g and base**(g-1) < q <= base**g
                    enc = encode(b, base)
                    aux = conjunction(enc, (g*base, base**g, g))
                    core = conjunction(h, aux)
                    pad = n-core[0]
                    assert pad >= 2*core[0]+4
                    assert core[1] >= q and core[2] == q-1
                    guard = conjunction(core, (pad, pad, 1))
                    assert guard == conjunction(e, aux, (pad, pad, 1))
                    assert guard == (n, pad*2*k*u*enc[1]*base**g, q)
                    assert 2*k*enc[1]+j+g+3 <= 2*18**2+2*18+3
                    cases += 1
    assert signs == {-1, 0, 1}
    print("polynomial ledgers", cases, "length comparisons", sorted(signs))


def additive(f):
    n = len(f).bit_length()-1
    result = 1 << n
    for g in (f, tuple(1-x for x in f[::-1])):
        terms, _ = lists(g)
        for t in range(n+2):
            wanted = [x for x in range(1 << n)
                      if any(g[y] and x & y == y and (x ^ y).bit_count() >= t
                             for y in range(1 << n))]
            for length in range(len(terms)+1):
                if any(all(any(x & w == w for w in family) for x in wanted)
                       for family in combinations(terms, length)):
                    result = min(result, length+volume(n, t))
                    break
    return result


def check_additive():
    count = 0
    for n in range(1, 5):
        for g in monotone(n):
            val = additive(g)
            p = price(g)
            assert val <= p and 4*p <= (val+1)**2
            if min(map(len, lists(g))) <= n:
                assert val == p
            count += 1
    print("direct additive comparisons", count)
    # At each core extremum, check the projection of every contained term.
    # Use just the extremal sets, so that large padding needs no truth table.
    fibers = 0
    for m in range(3, 10):
        n = 3*m+4
        size = n-m
        last = ((1 << size)-1) << m
        for k in range(1, m+1):
            g = tuple(x.bit_count() >= k for x in range(1 << m))
            ones, zeros = lists(g)
            dual_ones = {((1 << m)-1) ^ x for x in zeros}
            whole = {x | (1 << (m+i)) for x in ones for i in range(size)}
            for masks, base, section in [(whole, ones, last),
                                         (dual_ones | {last}, dual_ones,
                                          last ^ (1 << m))]:
                assert section.bit_count() >= size-1
                for x in base:
                    y = x | section
                    assert {w & ~last for w in masks if y & w == w} == {x}
                    fibers += 1
    print("additive projections", fibers)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    check_fillers()
    check_polynomial()
    check_additive()
