"""Integer replay of the independent single-edge construction."""
from itertools import combinations, permutations
from math import comb


def subset(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def prefix(pool, count):
    assert 0 <= count <= pool.bit_count()
    return sum(1 << i for i in subset(pool)[:count])


def masks(k, r):
    return [sum(1 << i for i in t) for t in combinations(range(k), r)]


def check(r):
    d = r - 2
    markers = ((1 << r) - 1) << d
    fillers = ((1 << (r+2)) - 1) << (d+r)
    pin = 1 << d
    edges = masks(3*r, 2)
    cliques = masks(3*r, r)
    T = r*comb(2*r, r-1) + comb(r, 2)*comb(2*r, r-2)
    K = T+1
    mass = K*T-1
    assert mass.bit_length() <= comb(3*r, 2)
    names = range(1 << d)
    data = [y | prefix(fillers, r-y.bit_count()) for y in names]
    table = {}
    tests = 0
    for x in names:
        S = x | prefix(markers, r-x.bit_count())
        tight = [v for v in cliques if (v & S).bit_count() in (1, 2)]
        assert len(tight) == T
        for e in edges:
            hits = (S & e).bit_count()
            on = [v for v in tight if v & e == e]
            off = [v for v in tight if v & e != e]
            assert on and off
            # A statistic of the whole mask with no pair-linearity assumption.
            F = lambda v: (v**3 % 257) - 100
            front, back = sum(map(F, on)), sum(map(F, off))
            for y, A in enumerate(data):
                if x & y:
                    continue
                bit = int(A & e == e)
                R, C = (on, off) if bit else (off, on)
                B = pin if bit else (e | (0 if hits else pin))
                B |= prefix(fillers & ~e, r-B.bit_count())
                assert B in C and A not in R
                n, m = len(R), len(C)
                a, b = K*n-1, K*m
                t = K*len(on)-bit
                assert 0 < t < mass and t == (a if bit else b)
                key = e, hits, bit
                assert table.setdefault(key, (B, a, b, t)) == (B, a, b, t)
                # Check affine mass and each type of atom of the signed sum.
                scale = n*m*a
                assert scale > 0
                sx, sy = (front, back) if bit else (back, front)
                bulk = 17*n*m + m*a*sx + n*b*sy
                special = 17*n + a*sx + n*b*F(B)
                penalty = 17 + a*F(A) + b*F(B)
                assert a*bulk + m*special - n*m*penalty == scale*(
                    17 + K*(sx + sy) - F(A))
                assert a*(m*a + m) == scale*K         # each X in R
                assert b*(n*a + n*m - n*m) == scale*K  # B
                assert b*n*a == scale*K               # other Y in C
                assert -n*m*a == -scale               # A
                assert a+m >= n*m                     # each (X,B) coefficient
                # The observed pattern is unchanged for every competitor in R.
                for z, Z in enumerate(data):
                    if (x & z).bit_count() == 1 and (Z & e == e) == bool(bit):
                        assert Z in R
                tests += 1
    return mass, tests, len(table)


def order_count(d):
    """Max number of disjoint pairs a single strict order can charge."""
    sets = range(1 << d)
    best = 0
    for order in permutations(sets):
        count = 0
        for x in sets:
            for y in order:
                if (x & y).bit_count() == 1:
                    break
                count += (x & y == 0)
        best = max(best, count)
    assert best <= (2**((d+1)//2) + 2**(d//2))*2**d
    return best


if __name__ == "__main__":
    for size in range(3, 6):
        print("r, mass, cases, edge types, max order count",
              size, *check(size), order_count(size-2))
