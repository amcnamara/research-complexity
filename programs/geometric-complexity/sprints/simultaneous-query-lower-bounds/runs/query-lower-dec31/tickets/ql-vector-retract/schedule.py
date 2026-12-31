"""Rational certificates for mixed table sizes and local obstructions."""
from fractions import Fraction as Q
from itertools import product
from math import prod, lcm


def growth():
    B, K = 104, 1024
    schedule = [5, 4, 4, 3, 3, 2, 2]
    n = prod(schedule)
    assert n == 2880 and B**12 < n**7
    gain = Q(1)
    for a in schedule:
        b, d = B*a, 7*a - 6
        assert 6*(d-1) == 7*(d-a)
        assert Q(3, K**(d-a)) * Q(3*b, d)**d < Q(1, 2)
        rho = Q(b-2*d+1, b)
        assert 0 < rho < Q(15, 16)
        gain *= a*rho
    D6 = n**41 * B**6
    assert gain == Q(463 * (373 * 283 * 193)**2, B**7)
    assert gain**1800 > D6**37
    assert n**36 < D6
    print("gain per repeat", gain, "exponent > 37/100, n below square-root scale")
    # Check all level counts, including terminals, before merging.
    for h in range(1, 31):
        size = n**h
        q = 1 << ((size**7 - 1).bit_length() + 5)//6
        q *= K
        assert q**6 >= K**6 * size**7
        assert q**6 <= (2*K)**6 * size**7
        paths, groups, count = 1, size, 0
        for a in [5]*h + [4]*(2*h) + [3]*(2*h) + [2]*(2*h):
            groups //= a
            count += groups * paths * q**a
            paths *= B*a
        assert groups == 1
        count += paths*q
        assert count < 10 * size * B**h * q**5
        assert count**6 < (10*(2*K)**5)**6 * D6**h
    print("full counts for h = 1 through 30")


def barrier():
    # Exact extrema for the two rational envelopes.
    lam = Q(9, 20)
    for c, m, slopes in [(Q(1), 2, [Q(1,10), Q(9,50), Q(6,25)]),
                         (Q(4,3), 1, [Q(1,8), Q(1,4)])]:
        cuts = {}
        previous = 0
        for a, v in enumerate(slopes, 2):
            y = m*(1+v)/v
            D = lcm(lam.denominator, v.denominator)
            assert Q(a)**int((1-lam)*D)*(1-m/y)**D <= y**int(v*D)
            cuts[1+a*c] = v - previous
            previous = v
        for H in [*cuts, Q(6)]:
            bound = lam + sum(w*max(H-t, 0) for t, w in cuts.items())
            assert bound < H/6
            print("c, H, exponent, ceiling", c, H, bound, H/6)


def trades():
    # Every pair of binary projections on a two-by-two table.
    colors = list(product(range(2), repeat=2))
    rectangles = 0
    for g in product(colors, repeat=4):
        if len(set(g)) == 4:
            x, y, z, w = (g.index(c) for c in colors)
            rectangles += 1
        else:
            x, y = next((i, j) for i in range(4) for j in range(i) if g[i] == g[j])
            w, z = x, y
        assert x != y and x != z
        for k in range(2):
            assert sorted([g[x][k], g[w][k]]) == sorted([g[y][k], g[z][k]])
    assert rectangles == 24
    print(rectangles, "rectangles,", 256 - rectangles, "collisions")


if __name__ == "__main__":
    growth()
    barrier()
    trades()
