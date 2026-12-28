"""Finite chain, threshold and fixed-table controls."""
from itertools import product, combinations_with_replacement
from fractions import Fraction as Q
from math import isqrt


def chain(K=5):
    paths = bins = 0
    for W in range(1,6):
        for switches in product(range(K+2),repeat=W):
            # Switch time 0 means always on. K+1 means never on.
            order = sorted(range(W),key=switches.__getitem__)
            path = [0]
            for j in order:
                path.append(path[-1] | (1 << j))
            vectors = [sum(1 << j for j,s in enumerate(switches) if s <= i)
                       for i in range(K+1)]
            assert all(path[x.bit_count()] == x for x in vectors)
            paths += 1
            for E in range(W+1):
                d = 2*E+1
                heavy = sum((x^y).bit_count() >= d
                            for x,y in zip(vectors,vectors[1:]))
                assert heavy <= W//d
                for x in vectors:
                    r = x.bit_count()//d
                    midpoint = path[min(W,r*d+E)]
                    assert (midpoint^x).bit_count() <= E
                    bins += 1
    # 00,10,11. A shortest path skipping 10 may choose the wrong midpoint.
    assert max((x^1).bit_count() for x in (0,2,3)) == 2
    assert max((x^2).bit_count() for x in (0,2,3)) == 1
    print("monotone paths, midpoint incidences",paths,bins)


def tight():
    cases = patterns = 0
    for W in range(1,9):
        for E in range((W-1)//2+1):
            d = 2*E+1
            L = W//d
            for a in range(L+1):
                clean = (1 << (a*d))-1
                for flip in range(1 << W):
                    if flip.bit_count() <= E:
                        noisy = (clean^flip).bit_count()
                        assert (noisy+E)//d == a
                        patterns += 1
            base = L+1
            for K in range(1,65):
                rounds = 0
                while base**rounds < K+1:
                    rounds += 1
                for target in range(K+1):
                    # Parallel. Each group reports how many of its thresholds fire.
                    t = [min(L,max(0,target-j)) for j in range(0,K,L)]
                    assert sum(t) == target and (len(t)-1)*L < K <= len(t)*L
                    # Adaptive. Within a prefix the next digit is nondecreasing.
                    lo = 0
                    for h in reversed(range(rounds)):
                        a = (target-lo)//(base**h)
                        assert 0 <= a <= L
                        lo += a*base**h
                    assert lo == target
                    cases += 1
    print("threshold words under edits, parallel and adaptive targets",patterns,cases)


def bands():
    occupied = cases = 0
    for K in range(1,5):
        # Interior and endpoint representatives across the initial 4K bands.
        for p in combinations_with_replacement(range(8*K+1),K):
            dirty = {j for j in range(4*K) if 2*j+1 in p}
            assert len(dirty) <= K
            assert 4*K-len(dirty) > 2*K
            cases += 1
            occupied += len(dirty)
    print("4K-band profiles, occupied bands",cases,occupied)


def moving():
    forced = 0
    for n in range(10,601):
        N = 1 << n
        t_width = (n+9)//10
        assert t_width >= (n+2)//20  # even for the index t=1
        K = 1 << t_width
        d = Q(1,12*K)
        u = Q(2,3)-5*d
        lower, upper = Q(3,8),Q(2*N//3,N)
        assert Q(1,3) < lower < upper < Q(2,3)
        assert lower <= u-d and upper >= u+d
        forced += 1
    squares = 0
    for c in (1,2,5,11):
        known = {2*c*j*j for j in range(1,257)}
        for x in range(65536):
            z,rem = divmod(x,2*c)
            assert (x in known) == (x > 0 and rem == 0 and isqrt(z)**2 == z)
            squares += 1
    print("fixed-width guards and opposite markers, square controls",forced,squares)


if __name__ == "__main__":
    chain()
    tight()
    bands()
    moving()
