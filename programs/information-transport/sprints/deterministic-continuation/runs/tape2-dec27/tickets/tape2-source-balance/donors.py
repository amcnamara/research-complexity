"""Check the local donor maps and the integer interpolation, without MCSP tests."""

from collections import Counter
from itertools import chain
from math import isqrt

q, Q, K, p = 7, 128, 16, 2
H, U = Q, Q * K
rset = tuple(range(9, 15))
assert len(rset) == 3 * p and min(rset) > K // 2
slab, col = 2, 2


def mul(x, y):
    result = 0
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x >= Q:
            x ^= 0x83  # X^7 + X + 1
    return result


def xy(pos):
    index, arg = divmod(pos, Q)
    slope, constant = divmod(index, Q)
    return arg, mul(arg, slope) ^ constant


def row(b, r):
    start = b * U + r * H
    return range(start, start + H)


def unit(pos):
    r, t = divmod(pos - slab * U, H)
    x = 1 << (t - q * col)
    return x | (mul(r, x) << q)


def basis(usable):
    # Binary relations between field checks, represented by sets of positions.
    pivot, relations = {}, []
    for pos in usable:
        h, support = unit(pos), {pos}
        while h:
            bit = h.bit_length() - 1
            if bit not in pivot:
                pivot[bit] = h, support
                break
            h ^= pivot[bit][0]
            support = support ^ pivot[bit][1]
        if not h:
            relations.append(support)
    return relations


def trial():
    assert all(len({mul(x, y) for y in range(Q)}) == Q for x in range(1, Q))
    # Two slopes across the separator group. The p-by-2p submatrix is over GF(128).
    pair = set(range(slab * U, (slab + 2) * U))
    zones = {r: set(chain.from_iterable(row(b, r) for b in range(K))) for r in rset}
    coordinates = [xy(z) for z in range(K * U)]
    cols, allowed = [], []
    windows = p * ((H + q - 1) // q) * q
    copy = set(range(slab * U + 2 * windows, (slab + 1) * U))
    assert 2 * windows < U // 2
    for r in rset:
        counts = Counter(coordinates[z] for z in pair | zones[r])
        # Include held letters at the beginning of each row in this tiny group.
        held = {coordinates[t] for t in range(0, K * U, H)}
        candidates = row(slab, r)[q * col:q * (col + 1)]
        cols.extend(candidates)
        allowed.extend(z for z in candidates
                       if counts[coordinates[z]] == 1 and coordinates[z] not in held)
    assert 5 * p * q <= 2 * len(allowed) < 2 * len(cols)
    assert set(allowed) <= copy
    assert len(basis(cols[:2 * p * q])) == p * q
    relations = basis(allowed)
    assert len(relations) * 2 >= 3 * p * q

    def induced(changes, positions):
        flips = {coordinates[t] for t in changes}
        assert len(flips) == len(changes)
        return {t for t in positions if coordinates[t] in flips}

    changed = Counter()
    for support in relations:
        h = 0
        for t in support:
            h ^= unit(t)
        assert h == 0
        assert induced(support, pair) == support
        assert induced(support, copy) == support
        for r in rset:
            zone = zones[r]
            assert induced(support & zone, zone) == support & zone
        count = sum(bool(support & zones[r]) for r in rset)
        assert p + 1 <= count <= 3 * p
        changed[count] += 1
    print("column bits, usable, dimension, rows per basis vector",
          len(cols), len(allowed), len(relations), dict(changed))


def interpolation():
    tests = 0
    for bits in (1024, 4096, 65536, 262144):
        size = 1 << bits
        for c in (4, 8, 16, 32):
            for divisor in (1, 2, 3, 5, 17, isqrt(isqrt(bits))):
                t = size // divisor
                s = 1 << ((c * size - 1) // t).bit_length()
                assert c * size <= s * t < 2 * c * size
                checks = bits // (c * s * s)
                if not checks:
                    continue
                # Multiply (7) by s q c before testing the stated coefficient.
                assert size * (bits + (c + 1) * checks * s * s) * c <= 3 * t * s * bits
                assert checks * 8 * c**3 * size**2 >= bits * t**2
                assert checks * c**3 * size**2 <= bits * t**2
                tests += 1
    assert tests
    print("enabled interpolations", tests)


if __name__ == "__main__":
    trial()
    interpolation()
