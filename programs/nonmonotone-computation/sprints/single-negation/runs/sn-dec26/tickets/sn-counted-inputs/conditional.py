"""Exact tests of the conditional order estimates used in (6) and (10)."""
from fractions import Fraction as F
from itertools import product


def mask(cells):
    return sum(1 << a for a in cells)


def comparisons(h, j, k):
    # A single square, i = 0. Pair ij must be absent in the low word.
    # Pair ik must be present in the high word. Given k in X and j in C
    # the one free label entry in each is uniform outside the triple.
    n, i = h*h, 0
    rows = [set(range(r*h, (r+1)*h)) for r in range(h)]
    partners = set(range(n)) - {i, j, k}
    m = len(partners)
    available = mask(partners)
    fills = [mask(r) for r in rows if not r & {i, j}]
    omissions = [mask(seq) for seq in product(*(r-{i, k} for r in rows))]
    lower = [mask([k, a]) for a in partners]
    upper_zeros = [mask([j, a]) for a in partners]

    # A fixed high zero bit requires a low zero bit by logical order.
    # Among uniform low labels exactly the free entries in a missing cell fail.
    fixed_high_0 = max(((missing | c) & available).bit_count()
                       for missing in omissions for c in upper_zeros)
    # A fixed high one allows either low bit. Filling a row is worst.
    fixed_high_1 = max(sum(bool((x | r) & c) for x in lower for r in fills)
                       for c in upper_zeros)
    forward = max(F(fixed_high_0, m), F(fixed_high_1, m * len(fills)))

    # A fixed low one forces a high one. Only a label zero can collide.
    fixed_low_1 = max(sum(bool((x | r) & c) for c in upper_zeros)
                      for x in lower for r in fills)
    # A fixed low zero allows either high bit. Putting in the extra zeros
    # is worst. Given x, the fresh label and omissions are independent.
    fixed_low_0 = max(1 - F(sum(not (x & c) for c in upper_zeros), m) *
                      F(sum(not (x & z) for z in omissions), len(omissions))
                      for x in lower)
    backward = max(F(fixed_low_1, m), fixed_low_0)
    rho = F(h+2, n-3) + F(2, h-2)
    assert 0 < max(forward, backward) <= rho < 1
    return forward, backward, rho


def order():
    h = 6
    # Up to row permutations and permutations inside each row these
    # are all placements of i,j,k. Include both signs of the conditioning.
    for j, k in [(1, 2), (1, h), (h, 1), (h, h+1), (h, 2*h)]:
        a, b, rho = comparisons(h, j, k)
        print(f"positions 0,{j},{k}   fixed high {a}, fixed low {b}, bound {rho}")


def witness_count():
    # Conditional on the comparison error bound, check (9) and (10)
    # with the exact hypergeometric probability instead of exp(-u).
    # These lengths test the counting step alone, not the block budget.
    tested = 0
    for n, ell in [(4096, 1280), (8192, 1741), (32768, 2561)]:
        d = n-2
        cap = (8*d + ell - 1) // ell
        misses = [F(1)]
        for r in range(cap):
            misses.append(misses[-1] * F(d-ell-r, d-r))
        for g in range(1, d+1):
            r = min(g, cap)
            u = F(ell*r, d)
            assert u <= 9
            upper = misses[r] + u/2048
            assert 1 - upper >= min(u, 1)/2
            if g >= F(n, 128):
                assert u >= 8 and upper < F(1, 128)
            tested += 1
    print("hypergeometric witness counts", tested)


def budgets():
    # Upper-round every ln N to log2 N for an all-integer check on
    # a larger construction. No circuit of this size is materialized.
    tested = 0
    for power, exponent in product([160, 224, 300], [2, 3, 5, 17]):
        n = 1 << power
        ell = 256*(exponent+2)*power
        side = 16384*ell
        rows = 8*ell**2*(ell+2)*power
        data = n // (2*side**2)
        assert (data+2*rows)*side**2 <= n
        rho = F(ell-1, n-3) * (ell+F(n, side)) + F(ell, side-2)
        assert rho <= F(1, 2048)
        # For c = 1/7, compare the error bound in (12) to the promised gain.
        assert F(n, n-1)*F(1, n**(exponent+2)) <= F(1, 14*n**exponent)
        tested += 1
    print("integer size checks", tested)


if __name__ == "__main__":
    order()
    witness_count()
    budgets()
