"""Exact finite controls for the single-interval note. No third-party packages."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def lotteries():
    for r in range(2, 129):
        t = F(r-2, 3*(r-1))
        x = F(1, 3*(1-t))
        assert 0 <= t < F(1, 3) and 0 < x < 1
        assert 1-x+x*t == F(2, 3)
        assert x+(1-x)*(1+(r-1)*t)/r == F(2, 3)
        assert 1+t == F(4*r-5, 3*(r-1))
    # Include every field label on each incident line, including silence.
    cases = 0
    for r in range(2, 7):
        for a in product(range(5), repeat=r+1):
            k = sum(y != 0 for y in a[:-1])
            v = int(a[-1] != 0)
            m = len(set(a) - {0})
            e = int(v and a[:-1].count(a[-1]) >= 2)
            assert k+(r-1)*v <= 1+(r-1)*(m+e)
            cases += 1
    # A large common field on all four lines really needs the exceptional term.
    assert 3+2 > 1+2*1
    print("lotteries", 127, "local assignments", cases)


def geometry():
    D = 3
    # Horizontal slopes 0 and 1 plus vertical. Test all seven nonempty
    # subsets on each of three lines through the origin and also silence.
    lines = [[(t, 0, 0) for t in range(D)],
             [(t, t, 0) for t in range(D)],
             [(0, 0, z) for z in range(D)]]
    hit = [{frozenset(c) for k in range(D+1) for c in combinations(line, k)}
           for line in lines]
    tests = 0
    for a, b, c in product(*hit):
        m = len(a | b | c)
        e = len(a & b & c)
        size = min(map(len, (a, b, c)))
        assert e**2 * size**3 <= m**3
        tests += 1
    # More than one line per direction. Enumerate every set of affine
    # offsets in the binary cube and check the projection constant.
    points = list(product(range(2), repeat=3))
    offsets = list(product(range(2), repeat=2))
    lines = [[{p for p in points if p[:j]+p[j+1:] == off}
              for off in offsets] for j in range(3)]
    unions = [[set().union(*choice) for k in range(5)
               for choice in combinations(partition, k)] for partition in lines]
    for a, b, c in product(*unions):
        assert 8*len(a & b & c)**2 <= len(a)*len(b)*len(c)
        tests += 1
    print("projection and marked-row cases", tests)


def cuts():
    count = 0
    for length in range(1, 33):
        for start in range(35):
            for n in range(1, length+1):
                split = sum((start+j)//length != (start+j+n-1)//length
                            for j in range(length))
                assert split == n-1
                count += 1
    print("intervals with all shifts", count)


def lists():
    for h in range(2, 41):
        for n in range(1, h+1):
            for ell in range(n, h+1):
                for a in range(1, n+1):
                    # The word on the plane has a distinct letters.
                    assert (comb(h-a, ell-a)*h**n >=
                            comb(h, ell)*(ell-n+1)**n)
    # For two draws from a four-bit table, sample the conditional
    # table classes exactly. Try every reported Boolean partition.
    # Here the interval depends on the table, independent of the word.
    tests = 0
    for group in ([z for z in range(16) if z % 3 == 0],
                  [z for z in range(16) if z % 3 != 0]):
        for selector in range(1, 1 << len(group)):
            cells = [z for j, z in enumerate(group) if selector >> j & 1]
            forced = [sum(((a ^ b) >> j & 1) == 0 for j in range(4))
                      for a, b in product(cells, repeat=2)]
            for r in range(1, 5):
                assert sum(m >= r for m in forced) <= comb(4, r)*2**(8-r)
            tests += 1
    print("list sizes through 40 and conditional table classes", tests)


if __name__ == "__main__":
    lotteries()
    geometry()
    cuts()
    lists()
