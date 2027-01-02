"""Exact checks for the first-skip bound on rank-one pair readings."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def residual():
    # q is the remaining linear score in the units of e=1/(r-1).
    skips = chords = 0
    for r, j, n in product((9, 11, 20, 41), range(10, 25), (8, 12)):
        e = F(1, r-1)
        for q4 in range(4*(9*n-10), 4*(9*n+3)):
            q = F(q4, 4)
            def profit(a, b):
                t = 9*a+j*b
                ss = 81*a+j*j*b
                return q*t-e*ss-F(t*t-ss, 2)
            if not all(profit(n, 0) > profit(a, b)
                       for a, b in product(range(n+1), range(2)) if (a, b) != (n, 0)):
                continue
            assert q > j and (9*n+j)*q > 0
            u = n*9
            a = u*(q-u+(1-e)*9)
            b = j*(u-q+e*j)
            assert a > 0 and b > 0 and j*u-a-2*b > F(j*j, 8)
            assert 2*(q*(u+j)-e*(81*n+j*j))-81*comb(n, 2)-j*u > 3*profit(n, 0)
            skips += 1
    # For each target set, test the two bracketing prefixes.
    v = (71, 67, 56, 49, 45, 31, 26, 18, 15, 9, 5, 2)
    p = [(sum(v[:i]), sum(x*x for x in v[:i])) for i in range(1+len(v))]
    for bits in product((0, 1), repeat=len(v)):
        t = sum(i*x for i, x in zip(bits, v))
        c = sum(i*x*x for i, x in zip(bits, v))
        j = next(j for j, (s, _) in enumerate(p) if s >= t)
        if p[j][0] == t:
            assert p[j][1] >= c
            continue
        lo, a = p[j-1]
        hi, b = p[j]
        assert (hi-t)*a+(t-lo)*b >= (hi-lo)*c
        assert 4*(hi-t)*(t-lo) <= v[0]**2
        chords += 1
    assert skips and chords
    return skips, chords


def wide(r=9):
    # One rare label plus 3r-1 distinct large factors. First put its whole
    # incident row into a mixture conditioned on one additional label.
    k = 3*r
    x = [1]+[2**257+i for i in range(1, k)]
    n = k-1
    a = F(r-2, n-1)
    m = F(sum(x[1:]), r-1)
    single = [(v-a*m)/(1-a) for v in x[1:]]
    assert sum(single) == m and min(single) > 0
    b = a*F(r-3, n-2)
    y = {(i, j): x[i+1]*x[j+1]-(a-b)*(single[i]+single[j])-b*m
         for i, j in combinations(range(n), 2)}
    # Allocate remaining pairs among uniform r-masks containing an edge.
    a = F(r-2, n-2)
    b = a*F(r-3, n-3)
    m = sum(y.values())/comb(r, 2)
    h = [sum(v for e, v in y.items() if i in e)/(r-1) for i in range(n)]
    s = [(v-a*m)/(1-a) for v in h]
    w = {(i, j): (v-(a-b)*(s[i]+s[j])-b*m)/(1-2*a+b) for (i, j), v in y.items()}
    assert sum(w.values()) == m and min(w.values()) > 0
    for edge in y:
        actual = single[edge[0]]+single[edge[1]]
        expected = x[edge[0]+1]*x[edge[1]+1]
        assert a != 0
        z = sum(value*[b, a, 1][len(set(edge) & set(e))] for e, value in w.items())
        assert z == y[edge]
        assert z+(F(r-2, n-1)-F((r-2)*(r-3), (n-1)*(n-2)))*actual + F((r-2)*(r-3), (n-1)*(n-2))*sum(single) == expected
    assert len({v*(sum(x)-v) for v in x}) == k
    assert (max(x)**2+31).bit_length() < 3000  # W >= d*d here.
    return len(single), len(w)


def boundary():
    checked = 0
    for r in (9, 12, 29):
        n = 3*r-1
        for scale in (1, 2**257):
            # Always include the marker, then draw r-1 of n.
            v, u = scale*(n-1), scale*(r-2)
            p = F(n*v*u, r-1)
            assert p*F((r-1)*(r-2), n*(n-1)) == u*u
            assert p-v*v < 0 and F(v*u+(n-1)*u*u, r-1)-u*u > 0
            for step in (-1, 0, 1):
                h = F(n*(v+step)*u, r-1)
                m = F(n*(v+step)*u+comb(n, 2)*u*u, comb(r, 2))
                assert m-h == -F(n*step*u*(r-2), r*(r-1))
                checked += 1
    return checked


if __name__ == "__main__":
    print("strict first skips and prefix chords", residual())
    print("rare-row and remaining pair weights", wide())
    print("signed marker controls", boundary())
