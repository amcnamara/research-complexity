"""Exact moment and marker checks for the direct mask layer. No optimization."""

from fractions import Fraction as F
from itertools import combinations
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def beta(l):
    return F(2, (2*l-1)*(l-1))


def background(l):
    """Check head residual at every size. Check worst nonhead losses by types."""
    r = 100*l
    pool = 3*r-4*l-4
    b = beta(l)
    head = F(2, l)
    qhead = F(6, l*(2*l-1))
    for s in range(2*l+1):
        loss = 1-head*s+qhead*comb(s, 2)
        gap = loss-b*g(s)
        assert gap == F((s-l)*((2*l-3)*(s-l)+1), l*(2*l-1)*(l-1))
        assert gap >= (1-F(s, l))**2-b
        assert gap >= 0 and (gap == 0) == (s == l)
        assert loss >= b*max(1, g(s))
    assert qhead > b and head/4 > b
    assert F(3, 10) < F(r-4-2*(l+1)-2, pool) <= F(r, pool) < F(3, 8)
    # Remaining slots after the four head choices, two markers and l+1 locked pairs.
    mean = r-4-F(1, 2)-F(l+1, 2)
    var = F(1, 4) + 2*b + F(3*(l+1), 4)
    filler = mean/pool
    ff = (mean**2-mean+var)/(pool*(pool-1))
    fm = (mean/4-(F(1, 8)+b))/pool
    fl = (mean/4-F(3, 8))/pool
    assert min(ff, fm, fl) >= F(1, 20)
    assert 2*b*(1+8*l+14) < F(1, 256)
    count = 0
    for u in range(1, 9):
        for markers in range(min(2, u)+1):
            for locked in range(u-markers+1):
                fill = u-markers-locked
                for same in range(locked//2+1):
                    # 'same' counts complete locked pairs among the requested labels.
                    m = F(markers+locked, 4)+fill*filler
                    pairs = (b*comb(markers, 2) + F(same, 4) +
                             F(comb(locked, 2)-same+markers*locked, 16) +
                             fill*(locked*fl+markers*fm) + comb(fill, 2)*ff)
                    # Quadratic lower envelope, because g(j) <= g(s+u)+1.
                    def lower(s):
                        return (1-head*s+qhead*comb(s, 2)+(head*s-1)*m+pairs
                                - b*(g(s+u)+1))
                    a = (lower(2)-2*lower(1)+lower(0))/2
                    assert a > 0
                    i = -(lower(1)-lower(0)-a)//(2*a)
                    for s in {0, 2*l, min(2*l, max(i, 0)), min(2*l, max(i+1, 0))}:
                        assert lower(s) > 0
                        count += 1
    # Bound for u>=9 divided by u^2, largest at the smallest u.
    assert b*(F(2, 81)+F(2*l, 9)+F(1, 2)) < F(1, 600)
    print("heads", l, 2*l+1, "nonhead tests", count)


def probes(r):
    """Test the marker normalization identities on two-mask rays."""
    A = set(range(r))
    marker = {0, 1}
    den = 101
    checks = 0
    for S in combinations(range(2*r), r):
        S = set(S)
        # A convex combination, rescaled so that the marker pair reads one.
        weight = den-1+int(marker <= S)
        t = F(den, weight)
        outside = F(len(S-A), weight)
        m = F(den-1+int(marker <= S), weight)
        assert m == 1
        assert abs(t-1) <= (r-1)*outside
        for size in range(2, r+1):
            for word in combinations(range(r), size):
                v = F((den-1)*g(size)+g(len(S.intersection(word))), weight)
                assert abs(v-g(size)) <= (g(size)+1)*(r-1)*outside
                checks += 1
    print("probes", r, checks)


if __name__ == "__main__":
    for l in (16384, 20000):
        background(l)
    for n in (3, 5, 7):
        probes(n)
