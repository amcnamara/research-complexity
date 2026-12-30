"""Finite checks for the list lower bound. No optimization routines."""
from fractions import Fraction
from itertools import combinations, product
from random import Random
from math import comb


def centers(grid, length):
    d = len(next(iter(grid)))
    axes = [dict() for _ in range(d)]
    for z, color in grid.items():
        for j in range(d):
            key = (color, z[:j]+z[j+1:])
            lo, hi = axes[j].get(key, (z[j], z[j]))
            axes[j][key] = min(lo,z[j]), max(hi,z[j])
    n = 0
    for z, color in grid.items():
        for j in range(d):
            lo, hi = axes[j][color, z[:j]+z[j+1:]]
            if min(z[j]-lo, hi-z[j]) < length:
                break
        else:
            n += 1
    return n


def grid_tests():
    for coloring in product(range(2), repeat=9):
        assert centers({(i,): c for i,c in enumerate(coloring)}, 2)
    assert not centers({(i,): i//4 for i in range(8)}, 2)
    rng = Random(892)
    for d, h, length in ((2, 3, 2), (3, 2, 1)):
        side = 2*d*h*length + 1
        for _ in range(16):
            assert centers({pt: rng.randrange(h) for pt in product(range(side), repeat=d)}, length)
    print("512 line colorings, tight shorter line, 32 multidimensional grids")


def probes():
    rng = Random(58312)
    count = 0
    for r in (4, 8):
        t, d = r//4, r*(r+1)//2
        H, b = 3, 7
        L = 2**14*b*b*r**4
        R = 2*L*H*d+1
        T = L*(1+d*(d*R+R+1))
        assert Fraction(16*r*r,L)*2*r*r < Fraction(1,2*b)**2
        words = list(product((0,1), repeat=r))
        def cor(x):
            return x+tuple(a*b for a,b in combinations(x, 2))
        def dot(x,y):
            return sum(a*b for a,b in zip(x,y,strict=True))
        for a in words:
            row = tuple((2*t-1)*a_i for a_i in a)+tuple(-2*i*j for i,j in combinations(a,2))
            for x in words:
                q = dot(a,x)
                assert t*t-dot(row,cor(x)) == (q-t)**2
                if q != t:
                    continue
                count += 1
                if r == 8 and rng.randrange(180) != 0:
                    continue
                shift = tuple((2*bit-1)*(d*R+1) for bit in x)+(0,)*(d-r)
                for u in ((0,)*d, (R-1,)*d, tuple(rng.randrange(R) for _ in range(d))):
                    w = tuple(T*e+s+j for e,s,j in zip(row,shift,u))
                    assert max(map(abs,w)) <= 3*r*r*T
                    height = dot(w,cor(x))
                    assert all(height > dot(w,cor(y)) for y in words if y != x)
        assert comb(r,t)*3**(r-t) * (r+1) >= 4**r
    print(count, "exact row contacts, all four-bit and sampled eight-bit forcing scores")


def rectangles():
    # All rectangles on three bits. Use t=1 for this check of the parity estimate.
    N = 8
    lists = [[i for i in range(N) if z >> i & 1] for z in range(1 << N)]
    for X in lists:
        for Y in lists:
            size = len(X)*len(Y)
            hits = [(x&y).bit_count() for x in X for y in Y]
            assert sum((-1)**v for v in hits)**2 <= N*size
            assert size <= 4*(size-hits.count(1))+N
    rng = Random(107)
    for _ in range(200):
        a, b = ([rng.randrange(21) for _ in range(10)] for _ in range(2))
        active = [(i,j) for i in range(10) for j in range(10) if a[i]*b[j] >= 51]
        for i, _ in active:
            for _, j in active:
                assert a[i]*b[j]*400 >= 51**2
    print("65536 parity rectangles and 200 rank-one threshold tests")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    grid_tests()
    probes()
    rectangles()
