"""Dyadic threshold widths, quota tails, and restricted-digit prefix checks."""
from fractions import Fraction as F
from itertools import product


def widths():
    D, J = 10**4, 10**10
    eta = F(1,1000*J)
    count = 0
    for M in (5,17,63,1025):
        a = F(1,D*M)
        cells = []
        while a<1:
            cells.append(a)
            a *= 2
        for center in cells:
            for offset in (-1,0,1):
                p = center*(1+offset*eta/2)
                mass = unsafe = 0
                for a in cells:
                    mass += max(0,min(2*a,p)-a)
                    unsafe += max(0,min(2*a,p+eta*a)-max(a,p-eta*a))
                assert mass == max(0,p-cells[0])
                assert unsafe <= 2*eta*p/(1-eta**2)
                count += 1
    return count


def maximal():
    for m in range(13):
        total = 0
        for path in product((-1,1),repeat=m):
            x = z = 0
            for y in path:
                x += y
                z = max(z,abs(x))
            total += z*z
        assert total <= 4*m*2**m
    return 2**13-1


def digits():
    # A single run containing almost the whole mass can still be refined.
    s = 10
    lo,hi = 207,887
    counts = [int(lo <= i <= hi) for i in range(1<<s)]
    assert max(counts)*1000 <= 3*sum(counts)
    tests = 0
    for split in range(lo,hi+2):
        # First differing bit with split; each prefix is restricted to the same run.
        cells = [(k, (split >> (s-k))-1) for k in range(1,s+1)
                 if (split >> (s-k)) & 1]
        for i in range(lo,hi+1):
            assert sum(i >> (s-k) == p for k,p in cells) == int(i < split)
            tests += 1
    return tests


if __name__ == "__main__":
    print("ramps, walks, run checks",widths(),maximal(),digits())
