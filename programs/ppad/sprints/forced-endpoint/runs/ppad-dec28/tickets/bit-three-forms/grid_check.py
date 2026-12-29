"""Finite tests of the lattice, parity normalization and curvature argument."""

from fractions import Fraction as Q
from itertools import product
from math import exp, gcd, log


def intervals(h):
    for q, d in product(range(h//2+1, h+1), repeat=2):
        if gcd(q, d) != 1:
            continue
        a = -pow(d, -1, q) % q
        b = (1+d*a)//q
        assert q*b-d*a == 1
        yield (Q(a+q, q), Q(b+d, d), (q, q+a), (d, d+b))


def grid():
    count = splits = boxes = 0
    for h in [5, 8, 11, 16, 23, 32]:
        items = sorted(intervals(h))
        assert 32*len(items) >= h*h
        assert all(x[1] <= y[0] for x, y in zip(items, items[1:]))
        for lo, hi, (a, b), (c, d) in items:
            assert 1 <= lo < hi <= 2 and hi-lo == Q(1, a*c)
            count += 1
            for offset in [0, 499, 999]:
                alpha = Q(1, 1000)
                w = (hi-lo)*alpha
                t = lo+(offset+Q(1, 2))*w
                K = 60_000_007*h+7
                s = int(alpha*K/(10000*h))
                assert s == 6
                m = 2*((K*d-K*t*c)//2)
                n = 2*((K*t*a-K*b)//2)

                def point(i, j):
                    return ((m-i)*a+(n-j)*c, (m-i)*b+(n-j)*d)

                for i, j in product(range(s, 2*s+1), repeat=2):
                    x, y = point(i, j)
                    ei, ej = i % 2, j % 2
                    u = point(i-ei, j-ej)
                    v = point(i+ei, j+ej)
                    assert u[0]+v[0] == 2*x and u[1]+v[1] == 2*y
                    for z1, z2 in (u, v):
                        assert z1 % 2 == z2 % 2 == 0
                        assert (1-alpha)*K <= z1 <= K
                        assert abs(Q(z2, z1)-t) < w/2
                        assert 2 <= Q(2*K, z1) <= 2+100*alpha
                    splits += 1
                    if i < 2*s and j < 2*s:
                        cells = {(x1 % 2, x2 % 2)
                                 for u1, u2 in product(range(2), repeat=2)
                                 for x1, x2 in [point(i+u1, j+u2)]}
                        assert len(cells) == 4
                        boxes += 1
    return count, splits, boxes


def cells_and_errors():
    count = 0
    for a, b in product(range(6), repeat=2):
        if a % 2 == b % 2 == 0:
            continue
        for f, g, chi in product([-11, -1, 3, 5], [-7, -3, 1, 9], [-1, 1]):
            truth = 1 if f > 0 and g > 0 else -1
            cell = (f > 0) == (b % 2 == 0) and (g > 0) == (a % 2 == 0)
            w = abs(f)**a*abs(g)**b
            assert truth*f**a*g**b == w*(1-2*cell)
            assert abs(chi*f**a*g**b-w*(1-2*cell)) == 2*w*(chi != truth)
            count += 1
    return count


def finite_tilts():
    pairs = [(-1, 21), (3, -9), (-7, -3), (5, 5), (17, -1), (-1, 1)]
    count = rows = 0
    for u, v in [(1, 0), (0, 1), (1, 1), (2, 3), (3, 5)]:
        for s in range(1, 9):
            weights = [[abs(x)**(100-i*u)*abs(y)**(140-i*v)
                        for x, y in pairs] for i in range(3*s+1)]
            sums = list(map(sum, weights))
            a = [log(z)-i*log(2) for i, z in enumerate(sums)]
            r = max(map(abs, a))/4
            diffs = []
            for i in range(s, 2*s):
                tv2 = sum(abs(Q(k, sums[i])-Q(h, sums[i+1]))
                          for k, h in zip(weights[i], weights[i+1]))
                rhs = Q(sums[i+2]*sums[i], sums[i+1]**2)-1
                assert tv2**2 <= rhs
                diffs.append(log(1+float(rhs)))
                count += 1
            assert abs(sum(diffs)-(a[2*s+1]-a[2*s]-a[s+1]+a[s])) < 1e-9
            assert sum(diffs) <= 16*r/s + 1e-9
            rows += 1
    return count, rows


if __name__ == "__main__":
    assert 128*8*10**16 < 10**20
    assert 64*4096 < 10**8
    assert Q(3, 8)*3-6*Q(1, 64) > 1
    assert log(1+1/1024) >= 1/2048
    assert 2*exp(-4) <= Q(1, 9)
    assert 1/Q(4)-Q(1, 9) == 2*Q(5, 72)
    print("intervals, split exponents and cells", grid())
    print("parity identities including errors", cells_and_errors())
    print("tilt edges and telescoping rows", finite_tilts())
