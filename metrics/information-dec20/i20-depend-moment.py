"""Finite checks of the folded distance law and the random-center bound.

Each parity vector has exactly 4^r visible preimages of equal weight.
Only integers are used, with weights scaled by powers of two.
"""
from itertools import combinations
from math import isqrt


def check(r, centers, levels):
    cube = range(1 << r)
    assert all(c.bit_count() % 2 == 0 for c in centers)
    distances = [sorted((y ^ c).bit_count() for c in centers) for y in cube]
    steps = [1 << i for i in range(r)]
    tests = 0
    for level in levels:
        w = [1 << (r - abs(ds[0]-level)) for ds in distances]
        z = sum(w)
        b = len(centers) * (1 << level) * 3**r
        assert z <= b
        good = bad = 0
        for y, ds in enumerate(distances):
            for i in steps:
                a, c = sorted((w[y], w[y ^ i]))
                assert c == 2*a
                # Four equiprobable visible atoms in each parity class.
                assert 12*a == 4*(a+c)
            stable = ds[0] >= level+2 and (len(ds) == 1 or ds[1] > ds[0]+4)
            if stable:
                good += w[y]
                assert w[y] == 1 << (r + level - ds[0])
            curved = any(w[y]*w[y ^ i ^ j] != w[y ^ i]*w[y ^ j]
                         for i,j in combinations(steps, 2))
            if curved:
                assert not stable
                bad += w[y]
            tests += 1
        assert bad <= b-good
        assert sum(v*v for v in w)*good <= (1 << r)*z*z
    return tests


def parameters(r):
    # a = 3 + ceil(sqrt(4 r ceil(log2(r)))).
    a = 4 + isqrt(4*r*(r-1).bit_length()-1)
    low, high = r//3-a, r//3+a
    radius = high+4
    assert 0 <= low < high <= r-4
    power = 3**r
    denominator = (1 << radius)*power*r**6
    m = (1 << (2*r)) // denominator
    assert m >= 2
    # Binomial(r,1/3) probabilities scaled by 3^r, ball size unscaled.
    miss = volume = 0
    choose = 1
    for k in range(r+1):
        if k < low+2 or k > high:
            miss += choose << (r-k)
        if k <= radius:
            volume += choose
        choose = choose*(r-k)//(k+1)
    assert miss*r**8 <= 2*power
    assert (volume << r) <= (power << radius)
    assert (m-1)*volume*r**6 <= 1 << r
    # With b = m 2^low (3/2)^r check 2*2^r / b <= 2^(2a+6) r^6.
    assert (1 << (2*r+1)) <= (m*power*r**6) << (low+2*a+6)
    return a, m.bit_length()


if __name__ == "__main__":
    tested = 0
    for r in range(1,5):
        even = [x for x in range(1 << r) if x.bit_count() % 2 == 0]
        for size in range(1,len(even)+1):
            for centers in combinations(even, size):
                tested += check(r, centers, range(r+1))
    # Duplicates and ties, as well as strict regions with two competing centers.
    tested += check(10, [0,0,1023], range(5))
    tested += check(12, [0,4095], range(5))
    print("parity vectors across centers and folds:", tested)
    for r in (16384, 24577, 32768):
        print("r, a, bit length of M:", r, *parameters(r))
