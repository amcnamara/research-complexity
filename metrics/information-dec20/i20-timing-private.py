"""Exact thinning laws and numerical checks of the seed region."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, log2


def thinning():
    count = 0
    for l in range(1, 14):
        for m in range(l+1):
            for k in range(m+1):
                seen = Counter(pattern for mask in combinations(range(l), m)
                               for pattern in combinations(mask, k))
                assert len(seen) == comb(l, k)
                assert set(seen.values()) == {comb(l-k, m-k)}
                # A true pattern is covered by this fraction of all masks.
                assert Q(comb(l-k, m-k), comb(l, m)) == Q(comb(m, k), comb(l, k))
                # Then choosing a uniform k-subset gives the desired law.
                assert Q(comb(l-k, m-k), comb(l, m)*comb(m, k)) == Q(1, comb(l, k))
                count += 1
    return count


def h(p):
    return -p*log2(p)-(1-p)*log2(1-p) if 0 < p < 1 else 0.


def costs(rho, t, p, z):
    v = rho*p+(1-rho)*z
    r = h(v)-rho*h(p)-(1-rho)*h(z)
    c = rho*(h(t)-p*h(t/p))
    return v, r, c


def check_grid():
    cells = 0
    for i in range(1, 13):
        rho = i/13
        for j in range(1, 13):
            t = j/12
            w = rho*t
            a = min(2*w, 1)
            best = h(w) if w <= .5 else 1
            z = (a-w)/(1-w)
            p = t+(1-t)*z
            assert abs(sum(costs(rho, t, p, z))-best) < 1e-12
            zero = min(1, t/(1-2**(-1/rho)))
            zero_cost = sum(costs(rho, t, zero, zero))
            for k in range(j, 13):
                p = k/12
                assert sum(costs(rho, t, p, p))+1e-12 >= zero_cost
                for b in range(k+1):
                    v, r, c = costs(rho, t, p, b/12)
                    coarse = v+h(w)-v*h(w/v)
                    assert v+r+c+1e-12 >= coarse >= best-1e-12
                    assert min(r, c) >= -1e-12
                    cells += 1
    return cells


if __name__ == '__main__':
    print("Thinning laws, price grid:", thinning(), check_grid())
    v, r, c = costs(.5, .5, 2/3, 1/3)
    print("Fair case, zero seed forward and reverse:", v, r+c)
    print("No reverse traffic rate:", sum(costs(.5, .5, 2/3, 2/3)))
