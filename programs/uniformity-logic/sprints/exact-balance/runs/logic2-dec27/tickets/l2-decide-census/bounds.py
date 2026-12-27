"""Integer checks for geometric tails and the moving-index controls.

The only counts supplied are arithmetic clipping bounds and an immediate
acceptor's full word set. Nothing here executes an input table.
"""

from itertools import product

from delay import parameters


def tails():
    cases = estimates = 0
    for k in (0, 1, 9, 10, 31, 63, 113):
        for ell in range(2*k+2, 2*k+257):
            rem = ell-2*k-2
            large = [(j, rem-2*j) for j in range(rem//2+1)
                     if (k+1) << (rem-2*j) > ell]
            if not large:
                continue
            m, a = large[-1]
            h = 1 << a
            assert a >= 2 and ell < (k+1)*h <= 4*ell
            assert large == [(m-i, a+2*i) for i in range(m, -1, -1)]
            # Squared ratio (2^m / S(ell))^2.
            assert (k+1)*(1 << ell) <= (ell << (2*m+2*k+4))
            assert (ell << (2*m+2*k+2)) < (k+1)*(1 << ell)
            full = sum(1 << j for j, _ in large)
            assert (ell*full**2) << (2*k) <= (k+1)*(1 << ell)
            for offsets, v in product((0, 1, 2, 3, 7, 12), (1, 2, 5, 31)):
                if offsets > m+1:
                    continue
                cut = m+1-offsets
                # Maximal allowed integer loss under the two hypotheses.
                worst = sum((1 << j)//(1 if j < cut else v) for j, _ in large)
                assert (v*worst << offsets) <= ((1 << offsets)+v) << (m+1)
                if offsets <= m:
                    # Dropping the entire tail on the always-yes control.
                    omitted = (1 << cut)-1
                    assert (ell*omitted**2) << (2*k+4+2*offsets) >= (k+1)*(1 << ell)
                estimates += 1
            cases += 1
    return cases, estimates


def moving():
    checked = 0
    for n, growing_ratio in product(range(2, 40), (False, True)):
        r = (1 << (n*n))-1
        a = n*n + (n if growing_ratio else 0)
        b, q = parameters(r, a)
        assert b == 2 and q == (1 << n if growing_ratio else 1)
        # At the common bin, the largest accepted length for the short
        # prelude is r, and for the long prelude r-1. Test the two frontiers.
        for g, last in ((3*q, r), (8*q, r-1)):
            assert g*(last+1) <= 1 << (2*(r-last)+a+b)
            assert g*(last+2) > 1 << (2*(r-last-1)+a+b)
        # Representative numeric table lengths only. No compiler sizes assumed.
        for k in (n+9, (n+9+8*q)**2):
            ell = 2*k+2*r+a+b+2
            if ell > 4*(r+1):
                continue
            # Squared normalized perturbation 2^(2r-ell) ell.
            extra = n if growing_ratio else 0
            # Cancel 2^(2k) symbolically before comparing. k can be huge.
            exponent = ell-2*r-2*k
            assert exponent == a+b+2
            assert ell << extra <= 1 << exponent
            checked += 1
    return checked


if __name__ == "__main__":
    print("Remaining bins and finite error bounds", tails())
    print("Moving-index arithmetic checks", moving())
