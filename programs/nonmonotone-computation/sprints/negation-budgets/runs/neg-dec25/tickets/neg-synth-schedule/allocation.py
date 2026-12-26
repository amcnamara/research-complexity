"""Finite arithmetic and essential-input checks for schedule.md.

Use only integer operations. No circuit hardness inference is made here.
"""
from itertools import product


def budget(length_log, direct=False):
    L = length_log
    r = L.bit_length() - 1
    K = 1 << r
    assert K <= L < 2 * K
    D = L // (r + 1)
    assert 1 <= D < K
    for randomized in (False, True):
        T = 3 * K - 2 if randomized else K
        B = 1 + (K * K - 1) // T
        # Enough records at the chosen grouping. An extra group breaches
        # this charge, irrespective of the realized transcript set.
        assert T * (B - 1) + 1 <= K**2 < T * B + 1
        assert K <= 3 * B and B <= K
        if randomized:
            assert T - 3 * (K - 1) == 1
        else:
            assert B == K and T > K - 1
        m = B * D - 1
        assert m + 2 <= K**2
        assert 2 * (r + 1) * D <= 2 * L
        if direct:
            assert ((m + 2)**D << (2 * D)) <= 1 << (2 * L)
        if L >= 16:
            assert T * m <= L**3 * 3
            assert (3 * L**3).bit_length() <= L
        # Cost of multiplying an available cut under the source allowance.
        # For large r even 2^D absorbs this illustrative polynomial.
        if r >= 16:
            assert (L**50).bit_length() <= D
    # For all four formats, test the integer arity against both neighbors.
    for cs, ct in product((1, 3), repeat=2):
        t = ct * (K - 1) + 1
        A = cs * (K**2 - 1)
        b = 1 + A // t
        assert (b - 1) * t <= A < b * t
        assert b >= 2
        if cs == ct == 1:
            assert b == K
        if cs == ct == 3:
            assert b >= K + 1
    return r


def essential(table, n):
    return [i for i in range(n) if any(
        table[x] != table[x ^ (1 << i)] for x in range(1 << n)
    )]


def padding():
    count = 0
    for A in range(1 << 8):
        values = [(A >> x) & 1 for x in range(8)]
        if values[0] or not values[7] or any(
            values[x] > values[x | (1 << i)] for x in range(8) for i in range(3)
        ):
            continue
        used = essential(values, 3)
        # OR two disjoint copies. The retained coordinates are renumbered
        # first. Ignored coordinates are set to zero and fresh bits added.
        old = [values[x & 7] | values[x >> 3] for x in range(64)]
        coords = used + [i + 3 for i in used]
        assert essential(old, 6) == coords
        j = len(coords)
        compress = lambda x: sum(((x >> a) & 1) << i for i, a in enumerate(coords))
        expand = lambda y: sum(((y >> i) & 1) << a for i, a in enumerate(coords))
        for n in (6, 7, 9):
            mask = ((1 << (n-j)) - 1) << j
            new = [old[expand(y)] & int((y & mask) == mask) for y in range(1 << n)]
            assert essential(new, n) == list(range(n))
            assert all(new[compress(x) | mask] == old[x] for x in range(64))
            count += 1
    return count


def guard():
    # Deliberately include nonmonotone f and f with no essential inputs.
    cases = 0
    for A in range(0, 256, 2):
        old = [(A >> i) & 1 for i in range(8)]
        for n in range(5, 9):
            z = 1 << (n - 1)
            new = [old[word & 7] | int(bool(word & z) and bool(word & (z - 1)))
                   for word in range(1 << n)]
            assert new[:8] == old
            assert essential(new, n) == list(range(n))
            assert new[z:] == [0] + [1] * (z - 1)
            cases += 1
    return cases


if __name__ == "__main__":
    logs = list(range(4, 4097))
    for L in logs:
        budget(L, direct=True)
    # Include both sides of every subsequent dyadic switch in L.
    large = [2**r + delta for r in range(13, 257) for delta in (-1, 0, 1)]
    for L in large:
        budget(L)
    lengths = 0
    for r in range(3, 15):
        for delta in (-1, 0, 1):
            N = (1 << (1 << r)) + delta
            assert budget(N.bit_length() - 1, direct=True) == r - int(delta < 0)
            lengths += 1
    print(len(logs), "direct log prices,", len(large), "large log prices,",
          lengths, "actual lengths at switches")
    print(padding(), "exhaustive padding and restriction cases")

    print(guard(), "guard tests with all zero-preserving three-bit functions")
