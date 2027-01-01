"""Exact square control. Only the two fixed negative coordinate prices are tested."""
from fractions import Fraction as F
from itertools import product
from math import comb

X = list(product(range(2), repeat=2))
zero = (0, 0)
prices = range(2)


def add(*points):
    return tuple(map(sum, zip(*points, strict=True)))


def check(L):
    # C = Q = unit square, old R twice that square. Use direct simplex
    # coordinates for the old note's four- and eight-entry lists.
    A, M = L, 8*L
    theta = F(3, L)
    assert 3*(4+26+1)*theta < 1
    def pt(i, j, end):
        return tuple(M*(j*int(i == k) - j) + (M//2)*j*j
                     + end*L*(int(i == k) + j-1) for k in prices)
    def point(key):
        return add(*(pt(i, j, end) for i, (j, end) in enumerate(key)))
    top = [tuple((int(i != f), 0) for i in prices) for f in prices]
    winners = [point(k) for k in top]
    assert winners[0] != winners[1]
    count = ties = losing = 0
    # All generating points, including every vertex and some nonvertices.
    for layer in range(2):
        for key in product(product(range(4), range(1+layer)), repeat=2):
            z = add((layer*L,)*2, point(key))
            d = tuple(z[f]-winners[f][f] for f in prices)
            assert all(z == winners[f] or d[f] >= L for f in prices)
            g = winners.index(z) if z in winners else None
            if g is not None:
                assert not layer and key == top[g]
            for q in X:
                v = add(z, tuple((1+2*A)*a for a in q))
                for f in prices:
                    bill = {}
                    shift = (1+2*A)*q[f]+d[f]
                    assert not shift or shift >= L
                    for x in X:
                        move = g is not None and x[g] == 1
                        old = zero if move else x
                        t = F(1,L) if move else F(layer)
                        pay = [F((1+2*A)*q[f]+old[f])] + [F(0)]*24
                        p0, p1 = zero, (L,L)
                        for i, (j, end) in enumerate(key):
                            base = pt(i,j,0)
                            flag = x[i] if move else end
                            new = pt(i,j,flag)
                            p0, p1 = add(p0,base), add(p1,new)
                            best = pt(i,top[f][i][0],0)[f]
                            pay[1+4*i+j] = (1-t)*(base[f]-best)
                            pay[9+8*i+2*j+flag] = t*(new[f]-best)
                        image = tuple(old[i]+(1+2*A)*q[i]+(1-t)*p0[i]+t*p1[i]
                                      for i in prices)
                        assert image == add(x,v)
                        assert min(pay) >= 0 and sum(pay)+t*L == shift+x[f]
                        bill[x] = (pay, t*L)
                    kept = [(1-theta)*min(col) for col in
                            zip(*(bill[x][0] for x in X), strict=True)]
                    for x, (pay, star) in bill.items():
                        residual = sum(pay)-sum(kept)
                        assert all(a >= b for a,b in zip(pay,kept,strict=True))
                        assert 0 <= residual <= 3*theta*(shift+x[f])
                        assert star+residual == x[f]+shift-sum(kept)
                        if not shift:
                            assert residual == 0 and star == x[f]
                        if g is not None and q[g] == 0:
                            assert (residual > 0) == (f != g)
                        count += 1
                        ties += int(shift+x[f] == 0)
                        losing += int(shift > 0)
    return count, ties, losing


def masks():
    checks = 0
    for k in range(2,11):
        words = [s for s in range(1 << k) if s.bit_count() == k//2]
        assert len(words) == comb(k,k//2)
        for a,b in product(words,repeat=2):
            assert bool(a & ~b) == (a != b)
            checks += 1
    return checks


if __name__ == '__main__':
    cases = [check(L) for L in (1024,65536,2**30)]
    print('cells, ties, nonwinning columns counted with words',
          tuple(map(sum,zip(*cases,strict=True))))
    print('mask pairs',masks())
