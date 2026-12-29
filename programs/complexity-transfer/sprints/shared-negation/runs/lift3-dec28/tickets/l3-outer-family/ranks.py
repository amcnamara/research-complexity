"""Small controls for deficient interpolation and projected collisions."""

from itertools import product
from math import isqrt

from family import parity, space
from names import act, units


def interpolation():
    first = second = 0
    for z, s, a, rho in product(range(17), range(1, 5), range(5), range(25)):
        # Take each lower bound at the smallest consistent endpoint.
        left = max(0, min(z, rho-s)-a)
        right = max(0, min(z+4*s, rho-s)-a)
        if z + 4*s >= rho+s:
            right = max(right, rho-a)
        assert min(z+2*s, rho) <= min(left+2*s, right)+a
        first += 1
        for length in (2*s, 4*s):
            left = max(0, min(z, rho)-2*a)
            right = max(0, min(z+length, rho)-2*a)
            for x in range(length+1):
                mixed = max(0, min(left+x, right)-a)
                assert min(z+x, rho) <= mixed+3*a
                second += 1
    return first, second


def collision():
    # All seven ordinary nonzero vectors, all seven nonzero targets.
    # The common observations are the two quotient coordinates and zero.
    # Three fixed one-column lists, one for each unit, suffice at all ranks.
    pos = neg = missing = checked = 0
    for t in range(1, 8):
        rows = [z for z in range(1, 8) if not parity(z, t)][:2] + [0]
        assert act(rows, t) == 0
        for mask in range(128):
            for cut in range(8):
                W = space(i+1 for i in range(cut) if mask >> i & 1)
                r = len(W).bit_length()-1
                projected = {act(rows, x) % (1 << r) for x in W}
                missing += len(projected) != 1 << r
                assert any(len(projected | {x ^ (e % (1 << r)) for x in projected})
                           == 1 << r for e in units(3))
                checked += 1
            assert act(rows, t) in projected
            pos += t in W
            neg += t not in W
    assert pos and neg
    return checked, missing, pos, neg


def widths():
    cases = 0
    for u in range(32, 4097):
        f = 2*(1+isqrt(48*u-1))
        for b, t in ((f+6, 32*u+1), (2*f+6, 16*u+1)):
            for width, lists in ((b, t), (b*t, 1)):
                a = width//4
                # Simultaneous margin over all ranks and cuts in (16).
                assert a*a >= 12*u and 4*(width-3*a) >= width
                assert a*a-2*u-8 >= width//8
                assert (width-3*a)*lists-u >= width//8
                cases += 1
    return cases


if __name__ == "__main__":
    print("midpoint, second interpolation", interpolation())
    print("cuts, list needed, genuine positives, false projected hits", collision())
    print("list and mixing margins", widths())
