"""Finite checks of the counting steps. No target computation or search for a NO."""

from collections import Counter
from itertools import product


def mul(a, b):
    # Polynomial basis modulo x^2 + x + 1.
    return ((a if b & 1 else 0) ^
            (((a << 1) ^ (7 if a & 2 else 0)) if b & 2 else 0))


def incident(mask):
    # Complete K3,3 in traversal order. Three distinct points 0, 1, x.
    # Each changed row has one GF(4) symbol. Use the parity of raw bits
    # as the additional zeroth raw moment.
    neighbors = [[] for _ in range(6)]
    for t, x in product(range(3), repeat=2):
        if mask & (1 << (3 * t + x)):
            neighbors[x].append(t)
            neighbors[3 + (x + t) % 3].append(t)
    v = failures = 0
    for ts in neighbors:
        if not ts:
            continue
        v += 1
        zero = one = parity = 0
        for t in ts:
            delta = [3, 2, 1][t]
            zero ^= delta
            one ^= mul(t, delta)
            parity ^= delta.bit_count() & 1
        failed = bool(zero or one or parity)
        assert failed == (len(ts) < 3)
        failures += failed
    e = mask.bit_count()
    assert 3 * (v - failures) <= 2 * e
    if v <= 4:
        assert e <= v and e <= 3 * failures
    return v, failures


def copies():
    # Bits 0..8 and 9..17 are the two original copies. A map swaps
    # the memberships at exactly the edges with a 1 in that digit.
    full = (1 << 9) - 1
    maps = [0] + [sum(1 << e for e in range(9) if e >> j & 1)
                  for j in range(4)]
    codes = [tuple((d >> e) & 1 for d in maps) for e in range(9)]
    assert len(set(codes)) == 9
    assert codes[0][:-1] == codes[8][:-1]
    data = [incident(s) for s in range(512)]
    counts = Counter()
    for u, v in product(range(512), repeat=2):
        union = u | (v << 9)
        w = union.bit_count()
        escaped = union
        small_mass = small_bad = b = l0 = 0
        for d in maps:
            swap = (u ^ v) & d
            left, right = u ^ swap, v ^ swap
            lv, lb = data[left]
            rv, rb = data[right]
            if lv > 4 and rv > 4:
                # The assumption of at most one large copy fails.
                counts["too many large"] += 1
                break
            if d == 0:
                l0 = int(lv > 4 or rv > 4)
            b += lb + rb
            if lv <= 4:
                small_mass += left.bit_count()
                small_bad += lb
                escaped &= ~((left & (full ^ d)) | ((left & d) << 9))
            if rv <= 4:
                small_mass += right.bit_count()
                small_bad += rb
                escaped &= ~((right & d) | ((right & (full ^ d)) << 9))
        else:
            counts["eligible"] += 1
            k = escaped.bit_count()
            assert k <= l0  # fewer than two in each large original copy
            assert w <= small_mass + k and small_mass <= 3 * small_bad
            assert small_bad <= b and 3 * 4 * l0 <= 2 * w + 3 * b
            assert 4 * w <= 21 * b
            counts["with escape"] += bool(k)
            counts["repeated coverage"] += small_mass > w
    # With only the zero map all nine changed edges of a copy
    # can have both zero syndromes and even raw parity.
    assert data[full] == (6, 0)
    assert counts["eligible"] + counts["too many large"] == 1 << 18
    assert counts["with escape"] and counts["repeated coverage"]
    print("copy counts", dict(counts))


def tiles(n, breaks=()):
    used = breaks[-1] if breaks else 0
    if used == n:
        yield breaks[:-1]
    for width in (1, 2):
        if used + width <= n:
            yield from tiles(n, breaks + (used + width,))


def observation():
    # Two six-cell zones with four cells between the near and far end.
    # All partitions into tiles of length one or two.
    counts = Counter()
    for boundaries in tiles(12):
        counts["partitions"] += 1
        tile = [sum(x >= i for i in boundaries) for x in range(12)]
        for base in (0, 6):
            # A full rerouted row contributes every advance position.
            assert sum(tile[base] != tile[6 - base] for _ in range(8)) == 8
            for x, y in product(range(4), repeat=2):
                mismatch = sum(tile[base + 5 * (i == x)] !=
                               tile[base + 5 * (i == y)] for i in range(4))
                assert mismatch == 2 * (x != y)
                counts["window pairs"] += 1
        for failed in range(4):
            lists = {}
            for j in range(2):
                # 17 reversed signals on the same boundary count once.
                for pos in boundaries:
                    if 6 * j < pos <= 6 * j + 5:
                        assert pos not in lists
                        lists[pos] = ("0" * 17, str((failed >> j) & 1) * 17)
            charge = sum(a != b for a, b in lists.values())
            assert failed.bit_count() <= charge <= 5 * failed.bit_count()
            counts["list pairs"] += 1
    print("observation counts", dict(counts))


def patch():
    # Four rows of four bits, b0=2. Realize all patches including
    # nonconsecutive rows, using one shared table of subset ORs.
    subset = [[int(bool(pattern & (1 << index))) for index in range(2)]
              for pattern in range(4)]
    for word in range(1 << 16):
        decoded = 0
        for row in range(4):
            if not (word >> (4 * row)) & 15:
                continue
            for block in range(2):
                pos = 4 * row + 2 * block
                bits = (word >> pos) & 3
                for index in range(2):
                    decoded |= subset[bits][index] << (pos + index)
        assert decoded == word
    # Exact size and absorption controls. This checks the gate and
    # length comparisons only, not the asymptotic graph estimates.
    for exponent in (128, 255, 256, 511, 1024, 2049, 4096):
        n = 10 * exponent
        S = 1 << exponent
        Z = S * exponent
        q = (Z.bit_length() - 1) // 2 - 8
        Q = 1 << q
        D = Q * Q
        l = q.bit_length() - 1
        b0 = 1 << (l - 1)
        s = 1 << (((q * l).bit_length() - 1) // 4)
        H = Q * s
        x = D // H
        assert H * x == D and (1 << (n - 1)) % H == 0
        assert H % b0 == 0 and q < 4 * b0 <= 2 * q
        rows = x + 1
        gates = 4 * rows * H // b0 + (rows + 2) * n + (1 << b0) + 2 * b0 + 10
        assert gates < S // 16 and 32 * D <= 96 * q * S // (1 << 16)
        u = (16 * Z + H - 1) // H
        assert 8 * Z < 16 * Z <= u * H < 33 * Z
    print("patch tables", 1 << 16, "size cases", 7)


if __name__ == "__main__":
    copies()
    observation()
    patch()
