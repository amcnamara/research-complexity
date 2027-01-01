"""Rational checks of the two classes at each direct center in edges.md."""
from fractions import Fraction as Q
from math import comb


def clipped(p, low):
    t = 32 - 100*p if low else 100*p - 35
    return max(0, min(1, t))


def hit_moments(r, u, j):
    b = 3*r-u
    return (Q(j*(j-1), u*(u-1)), Q(j*(r-j), u*b),
            Q((r-j)*(r-j-1), b*(b-1)))


def tables(r, u, pair):
    if pair:
        assert u == 2
        q = Q(comb(3*r-2, r-2), comb(3*r, r))
        weights = [Q(comb(3*r-2, r), comb(3*r, r))/(1-q),
                   Q(2*comb(3*r-2, r-1), comb(3*r, r))/(1-q)]
        assert sum(weights) == 1
        js = [0, 1]
    else:
        weights = [Q(1, 2), Q(1, 2)]
        js = [1, 2]
    return tuple(sum(a*b for a, b in zip(weights, vs))
                 for vs in zip(*(hit_moments(r, u, j) for j in js)))


def singles(r, u, v):
    b = 3*r-u
    x, y, z = v
    assert comb(u, 2)*x + u*b*y + comb(b, 2)*z == comb(r, 2)
    return ((u-1)*x + b*y)/(r-1), (u*y+(b-1)*z)/(r-1)


def reading(r, u, v, low):
    b = 3*r-u
    p, q = singles(r, u, v)
    c, d = clipped(p, low), clipped(q, low)
    x, y, z = v
    return (1 - u*max(0, p+c-1) - b*max(0, q+d-1)
            + comb(u, 2)*min(x, c) + u*b*min(y, c, d) + comb(b, 2)*min(z, d))


def identities():
    nt = nw = nout = 0
    for r in [24, 36, 60, 101]:
        for pair, sizes in [(True, [2]), (False, range(2, 2*r+1))]:
            for u in sizes:
                b = 3*r-u
                v = tables(r, u, pair)
                p, q = singles(r, u, v)
                assert p == (Q(r, 4*r-1) if pair else Q(3, 2*u))
                low = pair or u >= 5
                assert (p < Q(31, 100) and q > Q(32, 100) if low
                        else p > Q(36, 100) and q < Q(35, 100))
                assert (clipped(p, low), clipped(q, low)) == (1, 0)
                assert reading(r, u, v, not low) > 0
                assert (reading(r, u, v, low) > 0) == pair
                assert (v[0] == 0) == pair
                assert v[1] > 0 and v[2] > 0
                nt += 1
                # Move across the specified facet, along the line from uniform.
                e = Q(1, 2**100)
                z = Q(r-1, 3*(3*r-1))
                y = tuple(t + e*(t-z) for t in v)
                term = max(0, -reading(r, u, y, low),
                           -reading(r, u, y, not low), -min(y))
                assert term == (e*z if pair else e*(1-Q(u, 3)+comb(u, 2)*z)) > 0
                nout += 1
                if r == 24:
                    for i in range(u+1):
                        for j in range(b+1):
                            g = (1-i*p-j*q + comb(i, 2)*v[0]
                                 + i*j*v[1] + comb(j, 2)*v[2])
                            assert g >= 0 and ((g == 0) == (not pair and (i, j) == (u, 0)))
                            nw += 1
    print("Centers", nt, "opposite sides", nout, "mode-01 counts", nw)


def threshold_check():
    # An exact grid for the clipped scalar terms, including fractional ties.
    grid = [Q(i, 20) for i in range(21)]
    count = 0
    for p in grid:
        for c in grid:
            assert max(0, p+c-1) <= p*c
            for d in grid:
                assert min(p, c, d) >= p*min(c, d)
                count += 1
    print("Fractional triples", count)


if __name__ == "__main__":
    identities()
    threshold_check()
