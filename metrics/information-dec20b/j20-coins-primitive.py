"""Exact finite checks of the design, orbit conditioning and factorial moments."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations, product
from math import comb
from functools import reduce
from operator import or_


# F_9 in the basis 1,i with i^2=-1.
def add(a,b):
    return (a+b)%3 + 3*((a//3 + b//3)%3)


def mul(a,b):
    return (a*b - (a//3)*(b//3))%3 + 3*((a*(b//3)+(a//3)*b)%3)


def projective():
    inv = {a:next(b for b in range(1,9) if mul(a,b) == 1) for a in range(1,9)}
    def div(a,b):
        return mul(a, inv[b]) if b else 9
    group = set()
    for a,b,c,d in product(range(9), repeat=4):
        if mul(a,d) == mul(b,c):
            continue
        perm = tuple(div(add(mul(a,t),b), add(mul(c,t),d)) for t in range(9))
        group.add(perm + (div(a,c),))
    assert len(group) == len({g[:3] for g in group}) == 10*9*8
    assert all(sorted(g) == list(range(10)) for g in group)
    edges = sorted({sum(1<<g[i] for i in (0,1,2,9)) for g in group})
    assert len(edges) == 30
    assert all(sum(e & t == t for e in edges) == 1
               for t in range(1024) if t.bit_count() == 3)
    return group, edges


def checks():
    group, edges = projective()
    assert max((e & f).bit_count() for e,f in combinations(edges,2)) == 2
    assert {sum((e>>i)&1 for e in edges) for i in range(10)} == {12}
    families = 0
    for t in range(1,5):
        total = 0
        for es in combinations(edges, t):
            u = reduce(or_,es).bit_count()
            assert u >= 4*t-t*(t-1)
            total += 2**(10-u)
            families += 1
        counts = [sum(e & mask == 0 for e in edges) for mask in range(1024)]
        assert total == sum(comb(c,t) for c in counts)
        assert total <= comb(30,t)*2**(10-4*t+t*(t-1))
    mean = F(sum(counts),1024)
    var = F(sum(x*x for x in counts), 1024)-mean**2
    assert var <= mean+3*mean**2*F(16,10)

    def move(g,x):
        return sum(((x>>j)&1)<<g[j] for j in range(10))
    orbits = {}
    for x in range(1024):
        if x not in orbits:
            for y in {move(g,x) for g in group}:
                orbits[y] = x
    assert max(Counter(orbits.values()).values()) <= len(group)
    scores = 0
    index = {}
    for mask in range(1024):
        active = tuple(e for e in edges if (mask & e).bit_count() <= 1)
        # Minimize over all placements of the ACTIVE FAMILY alone.
        if active not in index:
            placements = {tuple(sorted(move(g,e) for e in active)) for g in group}
            for family in placements:
                index[family] = min(placements)
    for g in group:
        shifted = {e:move(g,e) for e in edges}
        assert sorted(shifted.values()) == edges
        for mask in range(1024):
            assert orbits[mask] == orbits[move(g,mask)]
            scores += 1
        for family in index:
            assert index[family] == index[tuple(sorted(shifted[e] for e in family))]
    return families, scores, len(index), len(set(index.values()))


def constants():
    assert 32**32 < 2**7 * 31**31
    assert 2048//32-1 == 63 and F(63,32) > F(3,2)
    for a,b in [(F(3,5),F(6,5)), (F(3,8),F(9,8))]:
        assert 1 < b < F(3,2) and b-F(25,32) < b-F(49,64) < a
    # Projection union over subspaces of dimension floor(n/4).
    for n in range(4,1001):
        d = n//4
        assert n*d+n*d+n*(d-n) <= -F(n*n,4)


if __name__ == "__main__":
    constants()
    print("families, transported words, active families, quotient", checks())
