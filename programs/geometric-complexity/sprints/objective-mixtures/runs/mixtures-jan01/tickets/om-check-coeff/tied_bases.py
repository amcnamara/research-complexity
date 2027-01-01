"""Basis and tie controls on the actual r=2 layer. All arithmetic is exact."""
from fractions import Fraction as F
from itertools import combinations, product


pairs = tuple(combinations(range(6), 2))
d = len(pairs)


def targets():
    for s, t, *bits in product((0, 1), repeat=8):
        col = []
        for i, j in pairs:
            hits = bits[i]+bits[j]
            col.append(t*(1-s)+(s-t)*hits+bits[i]*bits[j])
        assert min(col) >= 0 and max(col) <= 3
        yield tuple(col)


def row(x, y):
    mass = 1/(1+x+y)
    return (mass, mass*x, mass*y)+(F(0),)*(d-3)


def deficits(w, z, dilation):
    # Each reading is linear in pair frequencies. Tag the six points by
    # distinct invisible singleton coordinates to make every point a vertex.
    a, b, c = w[:3]
    values = [-b, -c, z*a-2*b, z*a-2*c, -(b+c)/2, F(-1)]
    return tuple(dilation*(max(values)-v) for v in values)


def stress():
    words = list(targets())
    assert len(words) == 256
    assert all(tuple(int(i == j) for i in range(d)) in words for j in range(d))
    pure = [tuple(F(int(i == j)) for j in range(d)) for i in range(d)]
    cases = entries = tie_changes = perturbed = 0
    for precision in [1, 15, 90]:
        z = F(1, 10**precision)
        change = F(1, 10**(2*precision+2))
        # Two full regions at the front, two guards, one boundary-only
        # vertex, and one vertex without a winning row.
        contact = row(z, z)
        near = row(z-change, z-change)
        tie = row(2*z, 2*z)
        rows = pure+[contact, near, tie, row(z, 2*z), row(2*z, z)]
        for dilation in (1, 10**75):
            assert deficits(contact, z, dilation)[:5] == (0,)*5
            assert deficits(near, z, dilation)[4] > 0
            # At the boundary-only vertex either adjacent full cell may
            # be used, and each cell allows the whole interval of shears.
            for side, shear, scale in product((1, 2), (0, z/3, z),
                                               (F(1), F(10**60), F(1, 10**60))):
                # Ray zero = scale*(e0+shear*e_side); all others are e_i.
                for w in rows:
                    t = deficits(w, z, dilation)
                    assert t[5] > 0
                    assert (t[0] == 0) == (z*w[0] <= w[1] <= w[2])
                    assert (t[1] == 0) == (z*w[0] <= w[2] <= w[1])
                    assert (t[4] == 0) == (z*w[0] <= w[1] == w[2])
                    c0 = w[0]/scale
                    c1 = w[side]-shear*w[0]
                    if t[side-1] == 0:
                        assert c1 >= 0
                    # Independent shifts in the selected basis, at all
                    # exceptional vertices as well as the adjacent one.
                    for v in (side-1, 4, 5):
                        assert c0+10**120*t[v] >= 0
                        assert c1+F(2, dilation)*t[v] >= 0
                    if w == contact:
                        assert (c1 == 0) == (shear == z)
                        tie_changes += int(c1 == 0)
                    if w == near and shear == z:
                        assert c1 < 0 < c1+10**120*t[4]
                        perturbed += 1
                    for col in words:
                        f0 = scale*(col[0]+shear*col[side])
                        original = w[0]*col[0]+w[side]*col[side]
                        # Other slots use identity columns and cancel.
                        assert original == c0*f0+c1*col[side]
                        if t[4] == 0:
                            residual = (c1+10**120*t[4])*col[side]
                            assert residual == original-w[0]*(col[0]+shear*col[side])
                            assert abs(residual-w[side]*col[side]) <= 3*z
                        entries += 1
                    cases += 1
    print("row-basis choices, entries, zero coefficients at probe, nearby sign flips",
          cases, entries, tie_changes, perturbed)


def rectangles():
    # For each row family include every allowed column. This dominates
    # every subrectangle on those rows.
    checked = 0
    for size in range(5):
        n = 2**size
        rows = range(n)
        disjoint = [sum(1 << j for j in rows if i & j == 0) for i in rows]
        single = [sum(1 << j for j in rows if (i & j).bit_count() == 1) for i in rows]
        largest = 0
        for family in range(2**n):
            allowed = 2**n-1
            for i in rows:
                if (family >> i) & 1:
                    allowed &= ~single[i]
            count = sum((allowed & disjoint[i]).bit_count()
                        for i in rows if (family >> i) & 1)
            largest = max(largest, count)
            checked += 1
        assert largest == n
    print("row families through four labels", checked)


if __name__ == "__main__":
    stress()
    rectangles()
