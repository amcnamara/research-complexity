"""Exact controls for anonymous samples of independent even triples."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def orbit(t):
    return [tuple(F(int(i in support), t) for i in range(4))
            for support in combinations(range(4), t)]


def table(counts):
    out = []
    for t, count in enumerate(counts, 1):
        rows = orbit(t)
        assert count % len(rows) == 0
        out.extend(rows*(count//len(rows)))
    return out


def expansion(rows, degree):
    # Count pgf about all ones, retaining terms of total degree <= degree.
    zero = (0,)*4
    f = {zero: F(1)}
    for row in rows:
        g = f.copy()
        for key, mass in f.items():
            if sum(key) == degree:
                continue
            for i, p in enumerate(row):
                if p:
                    target = key[:i]+(key[i]+1,)+key[i+1:]
                    g[target] = g.get(target, F(0))+p*mass
        f = g
    return f


def block(left, right, order):
    x, y = table(left), table(right)
    assert len(x) == len(y) and all(min(p) == 0 for p in x)
    assert sum(min(p) == F(1, 4) for p in y) == right[3]
    f, g = expansion(x, order+1), expansion(y, order+1)
    matched = 0
    for key in product(range(order+1), repeat=4):
        if sum(key) <= order:
            assert f.get(key, 0) == g.get(key, 0)
            matched += 1
    assert f != g
    # One distinct buffer row for each pair (j,4).
    for rows in (x, y):
        used = set()
        for j in range(3):
            row = next(i for i, p in enumerate(rows) if i not in used and p[j]*p[3])
            used.add(row)
            assert min(rows[row][j], rows[row][3]) >= F(1, 4)
    return matched


def padding():
    tests = 0
    for size, uniform in ((112, 64), (36, 32)):
        for n in range(100, 10001):
            target = (n*uniform+size-1)//size
            blocks = (target-12)//uniform
            z = target-blocks*uniform
            assert 12 <= z < 12 + uniform and n >= blocks*size+z
            tests += 1
    pair = [(F(1, 2),)*2+(0,)*2, (0,)*2+(F(1, 2),)*2]
    triple = [tuple(F(0) if i == j else F(3, 8) for j in range(3))+(F(1, 4),)
              for i in range(3)]
    for z in range(12, 76):
        rows = (triple if z%2 else []) + pair*((z-3*(z%2))//2)
        assert len(rows) == z and all(min(p) == 0 and sum(p) == 1 for p in rows)
        assert expansion(rows, 1) == expansion(orbit(4)*z, 1)
    return tests


def contrast():
    tests = 0
    for d in range(1, 21):
        for i in range(d+1):
            for j in range(d-i+1):
                for k in range(d-i-j+1):
                    p = [F(a, d) for a in (i, j, k, d-i-j-k)]
                    s, t = [sum(x**r for x in p) for r in (2, 3)]
                    f = F(48, 7)*(t-F(4, 3)*s+F(5, 12))
                    assert 0 <= f <= 1
                    if min(p) == 0:
                        assert f <= F(4, 7)
                        assert F(4, 3)*(1-s) <= F(8, 9)
                    tests += 1
    return tests


def difference_norm():
    tests = 0
    for m in (1, 2, 5, 12, 47, 101):
        for h in range(10):
            actual = F(0)
            for t in range(m+h+1):
                coeff = sum((-1)**(h-j)*comb(h, j)*comb(m, t-j)
                            for j in range(h+1) if 0 <= t-j <= m)
                actual += F(coeff, 2**m)**2/F(comb(m+h, t), 2**(m+h))
            assert actual == F(4**h, comb(m+h, h))
            tests += 1
    return tests


if __name__ == "__main__":
    print("matched pgf coefficients", block((4, 0, 108, 0), (0, 48, 0, 64), 3),
          block((0, 0, 36, 0), (4, 0, 0, 32), 2))
    print("padding lengths and contrast grid", padding(), contrast())
    print("binomial difference norms", difference_norm())
