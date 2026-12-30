"""Finite exact checks for the cross-sector and price-transport arguments."""

from fractions import Fraction as F
from itertools import product


def scalar(row, col):
    assert len(row) == len(col) and min(row) >= 0 and min(col) >= 0
    return sum(a*b for a, b in zip(row, col))


def cross():
    # A two-point target with losses x=0,1 common to prices w=(1,t).
    # Sector s wins closest to t=s. Its leading point evaluates to 2st-s^2.
    count = 9
    ids = range(count)
    knots = [F(i, 2) for i in range(2*count-1)]

    def miss(t, s):
        return min(F(1), 2*max(0, abs(t-s)-F(1, 2)))

    def line(t, s):
        return 2*s*t - s*s

    def units(i, x, j, y):
        return int(i == j and x == y)

    # Hat functions reproduce the within-block list (0,1-miss).
    # The two large coordinates in each block act separately on the two words.
    good = {(s, x): [x*(1-miss(t, s)) for t in knots]
            for s, x in product(ids, (0, 1))}
    oldcols = {(s, x): good[s, x]+[units(s, x, j, y)
                                    for j, y in product(ids, (0, 1))]
               for s, x in good}
    newcols = {(s, x): good[s, x]+[int(s == j)*(1+y*x)
                                    for j, y in product(ids, (1, -1))]
               for s, x in good}
    checked = marked = ties = 0
    for step in range(8*(count-1)+1):
        t = F(step, 8)
        hats = [max(0, 1-2*abs(t-q)) for q in knots]
        best = max(line(t, s) for s in ids)
        for K in (10, 10**6):
            row = hats+[K*(best-line(t, j))+y*miss(t, j)
                        for j, y in product(ids, (0, 1))]
            for (s, x), col in oldcols.items():
                assert scalar(row, col) == x+K*(best-line(t, s))
        # The difference needed on the losing blocks really is nonzero.
        fixed = hats+[miss(t, j) if y == 1 else 0
                      for j, y in product(ids, (1, -1))]
        for (s, x), col in newcols.items():
            assert scalar(fixed, col) == x+miss(t, s)
            checked += 1
        active = [s for s in ids if line(t, s) == best]
        ties += len(active) == 2
        for chosen in active:
            same = [s for s in ids if (s-chosen) % 2 == 0]
            # These are the values D_j in (20), using M=2.
            full = fixed+[2*(best-line(t, s))-miss(t, s) for s in same]
            for s, x in product(same, (0, 1)):
                g = newcols[s, x]+[int(s == j) for j in same]
                assert scalar(full, g) == x+2*(best-line(t, s))
                marked += 1
    print("centered entries, marked entries, sector ties", checked, marked, ties)


def zeros():
    # Every ternary 2x2 bilinear part and linear term, shifted to minimum zero.
    bits = list(product((0, 1), repeat=4))
    checks = [0, 0, 0]
    for co in product((-1, 0, 1), repeat=8):
        u, v, w, z, a, b, c, d = co
        val = {p: u*i+v*j+w*k+z*l+a*i*k+b*i*l+c*j*k+d*j*l
               for p in bits for i, j, k, l in [p]}
        low = min(val.values())
        pairs = [(0, 2, a), (1, 3, d)] if a and d else (
            [(0, 3, b), (1, 2, c)] if b and c else
            [(i, j, co[4+2*i+j-2]) for i in (0, 1) for j in (2, 3)
             if co[4+2*i+j-2]][:1])
        m = len(pairs)
        checks[m] += 1
        ca = cb = size = 0
        for p in bits:
            if val[p] != low:
                continue
            size += 1
            pin = [val[p[:i]+(1-p[i],)+p[i+1:]] > low for i in range(4)]
            fails = sum(r*(1-2*p[i])*(1-2*p[j]) < 0 for i, j, r in pairs)
            assert fails <= sum(pin)
            ca += 2**sum(pin[:2])
            cb += 2**sum(pin[2:])
        assert max(ca, cb) <= len(bits)
        assert F(size, len(bits))**3 <= F(3, 4)**m
    print("signed forms by matching size", checks)


def spacing():
    checks = 0
    for h in range(4, 129, 4):
        for j in range(1, h//4+1):
            eps = F(1, 64*j)
            values = [F(2*i*(h//(4*j)), h) for i in range(j+1)]
            assert values[-1] <= F(1, 2)
            assert all((h*(1+x)/2).denominator == 1 for x in values)
            assert min(b-a for a, b in zip(values, values[1:])) > 6*eps+F(1, 2*h)
            checks += 1
    print("spacing checks", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    cross()
    zeros()
    spacing()
