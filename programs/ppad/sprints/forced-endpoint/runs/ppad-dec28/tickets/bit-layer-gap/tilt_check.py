"""Finite checks of tilts.md, with exact rational arithmetic and no fitted laws."""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, isqrt


def neighbors(h):
    seq = sorted({Q(p, q) for q in range(1, h+1) for p in range(q+1)})
    assert 8*(len(seq)-1) >= h*h
    for x, y in zip(seq, seq[1:]):
        p, q = x.as_integer_ratio()
        r, s = y.as_integer_ratio()
        assert q*r-s*p == 1 and q+s > h
        assert (q*s)*(y-x) == 1
        yield (q, p), (s, r)


def grid():
    tested = 0
    for h in range(1, 65):
        for (q, p), (s, r) in neighbors(h):
            assert gcd(q+s, p+r) == 1
            cells = set()
            for i, j in product(range(2), repeat=2):
                a, c = i*q+j*s, i*p+j*r
                cells.add(((-1)**c, (-1)**a))
            assert len(cells) == 4
            tested += 1
    return tested


def arithmetic():
    tests = 0
    # Integer L and K, including thresholds where the floor changes.
    for l in range(1, 1001):
        for k in [1, 4, 64, 256, 2048, 8192, 10**6, l, l*l, 16*l]:
            h = 1+isqrt((61440*l-1)//k)
            assert (h-1)**2*k < 61440*l <= h*h*k
            if k < 4*h:
                continue
            m = k//(4*h)
            assert k <= 8*h*m and 4*h*m <= k
            assert Q(8*m*l, h**3) <= Q(m*m, 960)
            tests += 1
    return tests


def accumulation():
    for m in range(1, 101):
        assert 6*sum(min(i, j)+1 for i in range(m) for j in range(m)) == m*(m+1)*(2*m+1)
        for j in range(m+1):
            # Restrict a nonseparable cone to a row.
            g = [min(i+2*j, 4*m-2*i+j, 2*m-j+i, m+j) for i in range(2*m+1)]
            diffs = [2*g[i+1]-g[i]-g[i+2] for i in range(m)]
            assert min(diffs) >= 0
            t = sum((i+1)*c for i, c in enumerate(diffs))
            assert t == g[m]-g[0]-m*(g[m+1]-g[m]) <= 2*g[m]


def powers():
    # The unconditioned moment witness has independent magnitudes.
    # Scaling the prior weights by 9^(d^2) keeps all calculations integral.
    d = 32
    @cache
    def moment(a):
        return sum(9**(d*d-i*i+2*i*a) for i in range(d+1))
    def mixed(a, b):
        return moment(a)*moment(b)
    tests = 0
    for h in (1, 2, 3, 4):
        m = d//(8*h)
        for (q, p), (s, r) in neighbors(h):
            a, b = m*(q+s), m*(p+r)
            assert 1 <= b <= a and 4*a <= d
            assert mixed(4*a, 4*b)*mixed(0, 0)**3 >= 2**(m*m)*mixed(a, b)**4
            for i, j in product(range(m), repeat=2):
                x, y = i*q+j*s, i*p+j*r
                # At least one of the four edges has the required curvature.
                def test(u, v, du, dv):
                    return (9*mixed(u+2*du, v+2*dv)*mixed(u, v)
                            >= 10*mixed(u+du, v+dv)**2)
                assert any([test(x, y, q, p), test(x, y, s, r),
                            test(x+q, y+p, s, r), test(x+s, y+r, q, p)])
                tests += 1
    return tests


def biased():
    tested = 0
    for n in range(1, 7):
        for ps in product((Q(1, 3), Q(1, 2), Q(4, 5)), repeat=n):
            tau = max(max(p, abs(1-2*p)) for p in ps)
            # E[parity times a monomial] by superset summation.
            dist = [Q(1)]
            for p in ps:
                dist = [w*(1-p) for w in dist]+[-w*p for w in dist]
            for i in range(n):
                for x in range(1 << n):
                    if not x & (1 << i):
                        dist[x] += dist[x | (1 << i)]
            for x, val in enumerate(dist):
                expected = Q(1)
                for i, p in enumerate(ps):
                    expected *= -p if x & (1 << i) else 1-2*p
                assert val == expected and abs(val) <= tau**n
                tested += 1
    return tested


if __name__ == "__main__":
    print("Farey pairs", grid(), "parameter choices", arithmetic())
    accumulation()
    print("row sums through 100, moment squares", powers())
    print("biased monomials", biased())
