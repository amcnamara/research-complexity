"""Finite attempts to break the guarded-prefix proof. Use python3 -B audit.py."""

from collections import Counter
from itertools import accumulate, combinations, product
from math import isqrt


def inputs(n):
    """Truth vectors with address zero in the least significant bit."""
    ones = (1 << (1 << n)) - 1
    return [ones // ((1 << (1 << i)) + 1) << (1 << i) for i in range(n)]


def synthesize(n, depth):
    # A state retains every available truth vector for arbitrary reuse.
    # In a minimal circuit for a nonconstant output, constants, duplicates
    # and gates computing constant functions can be propagated away.
    ones = (1 << (1 << n)) - 1
    start = frozenset(inputs(n))
    size = dict.fromkeys(start, 0)
    states = {start}
    for level in range(1, depth + 1):
        future = set()
        for state in states:
            options = {ones ^ a for a in state}
            for a, b in combinations(state, 2):
                options.update((a & b, a | b))
            for f in options.difference(state, {0, ones}):
                size.setdefault(f, level)
                if level < depth:
                    future.add(state | {f})
        states = future
    return size


def cofactor_audit():
    small = synthesize(2, 4)
    assert len(small) == 14
    large = synthesize(4, 5)
    cases = tight = 0
    for g, cost in small.items():
        if cost > 3:
            continue
        for h in range(16):
            if h == g:
                continue
            # In increasing (z,x) order, only the third nibble can differ.
            f = g | (g << 4) | (h << 8) | (g << 12)
            assert large.get(f, 6) >= cost + 3
            cases += 1
            if h == 0 and cost <= 2:
                assert large[f] == cost + 3
                tight += 1
    print("mixed cofactors", cases, "exact guard costs through depth five", tight)


def row_audit():
    # k=1, d=4, a=2, both scratch bits, GF(4), n=16.
    z, y, d1, d2, r1, r2 = 15, 10, 5, 4, 3, 2
    nbits, block = 1 << 16, 1 << y
    full = (1 << nbits) - 1
    pins = inputs(16)
    xbits = (9, 8, 7, 6)
    bundles = ((9, 8), (7, 6))

    def cube(indices, value):
        result = full
        for i in reversed(indices):
            result &= pins[i] if value & 1 else full ^ pins[i]
            value >>= 1
        assert not value
        return result

    def mask(t):
        value = full
        for i, pair in enumerate(bundles):
            if (t >> i) & 1:
                value &= pins[pair[0]] & pins[pair[1]]
        return value

    def remove(f, i, value):
        low = f & (full ^ pins[i])
        high = (f & pins[i]) >> (1 << i)
        assert low != high
        part = high if value else low
        return part | (part << (1 << i))

    def table(beta, t):
        # Construct columns by address iteration, independently of cube masks.
        word = 0
        for j in range(block):
            x = j >> 6
            if t & 1 and x >> 2 != 3:
                continue
            if t & 2 and x & 3 != 3:
                continue
            if beta or j % 4 != 3:
                word |= 1 << j
        return word << (nbits - block)

    Z = [cube((14, 13, 12, 11), i) for i in range(16)]
    p = [cube((1, 0), j) for j in range(4)]
    field = 0
    seed = 0xC9A3
    for i, j in product(range(8), range(4)):
        coord = (i % 4) ^ (j if i >= 4 else 0)
        if seed >> (4 * j + coord) & 1:
            field |= Z[i] & p[j]
    # Include a partially built point so that the scratch inputs can both matter.
    scratch = sum(Z[8:12]) & (pins[r1] | (pins[r2] & pins[1]))
    common = field | scratch | Z[12] | Z[13]
    counts = Counter()
    for m, beta in product((3, 4), range(2)):
        cut = nbits - block - m
        rows = set()
        query = Z[15] & pins[y] & (full if beta else full ^ p[3])
        columns = [table(beta, t) for t in range(4)]
        for u, a in product(range(1 << m), (1, 2)):
            padded = sum(p[4 - m + j] for j in range(m) if u >> j & 1)
            g = ((common | (Z[15] & padded)) & (full ^ pins[y])) | query
            base = g & ((full ^ pins[z]) | mask(a))
            prefix = base & ((1 << cut) - 1)
            assert prefix not in rows
            rows.add(prefix)
            assert (base >> cut) & ((1 << m) - 1) == u
            assert (prefix >> (cut - 1)) == (0 if m == 3 else u >> 3)
            assert (prefix >> (cut - nbits // 2)) & ((1 << m) - 1) == u
            assert (base >> (nbits - block)) == columns[a] >> (nbits - block)
            for t, v in product(range(4), range(1 << m)):
                word = prefix | (v << cut) | columns[t]
                if v == u and t & ~a == 0:
                    witness = g & ((full ^ pins[z]) | (mask(t) & (pins[y] | mask(a ^ t))))
                    assert witness == word
                    assert (word >> (nbits - 1)) == beta
                    counts["matched" if t else "empty"] += 1
                    word ^= 1 << (nbits - 1)
                    counts["flip"] += 1
                elif v == u:
                    assert (a | t).bit_count() == 2
                    for i in xbits:
                        word = remove(word, i, 1)
                    assert word == g
                    counts["forbidden"] += 1
                    continue
                else:
                    counts["wrong"] += 1
                union = [i for j in range(2) if (a | t) >> j & 1 for i in bundles[j]]
                for i in union + [i for i in xbits if i not in union]:
                    word = remove(word, i, 1)
                assert remove(remove(word, d1, 1), d2, 0) == g
            counts["row"] += 1
    print("toy rows and defects", dict(counts))


def rounding():
    # n/den = L + 1/2. Use exact floors even when epsilon is small.
    total = 0
    for power, offset, den, (e, f) in product(
        (16, 17), (-1, 0, 1), (10, 64), ((1, 512), (1, 3), (511, 1024))
    ):
        L = (1 << power) + offset
        n = L * den + den // 2
        S = isqrt(1 << (2 * L + 1))
        B = S * L
        k = L // 16
        R = 1 << (4 * k + 5)
        m = B * (f - e) // f
        a = (m - 1).bit_length()
        b = m + (R << (a - 1))
        q = 1 << (((e * B // (8 * f)).bit_length() - 1) // 2)
        assert e * B < 32 * f * q * q <= 4 * e * B
        assert q.bit_length() <= a + 1 and n * R <= q
        assert (8 * R * (1 + b) * B).bit_length() < n
        degree = 4 * den
        d = n - a - 4 * k - 6
        assert d + a <= (degree + 2) * (q.bit_length() - 1)
        w = 1 << (L * L - 1).bit_length()
        group = L - 4 * (L - 1).bit_length()
        groups = (w + group - 1) // group
        budget = 200 * degree * n * n
        for t in (m, q * q):
            rows = (t + w - 1) // w
            assert w <= t and rows * w - t < w
            budget += rows * (groups + 1) + (groups << group)
            budget += 16 * (rows + w + n)
        assert budget < S - 2 * k - 3
        total += 1
    print("integer parameter and lookup budgets", total)


def grid_audit():
    # Four disjoint q=2 windows of two names, interleaved. One pause
    # after the first advance, then a final advance that can cross a grid.
    windows = ((0, 2), (3, 4), (5, 6), (7, 8))
    width = 3
    tests = hidden = clipped = 0
    for steps in product((-1, 0, 1), repeat=9):
        pos = list(accumulate(steps, initial=0))
        lo, hi, end = min(pos), max(pos), pos[-1]
        # Many returns across one edge and excursions beyond both extremes.
        later = [end] + [end - 1, end] * 7 + list(range(end - 1, lo - 4, -1))
        later += list(range(lo - 2, hi + 4))
        h = Counter(min(i, j) for i, j in zip(later, later[1:]))
        expected = sum(min(width, h[e]) for e in range(lo, hi))
        earlier = post = 0
        for shift in range(width):
            tiles = [(x - shift) // width for x in pos]
            cross = {t for t in range(9) if tiles[t] != tiles[t + 1]}
            earlier += len(cross)
            paid = [cross.intersection(range(i, j)) for i, j in windows]
            hidden += bool(paid[0]) and tiles[0] == tiles[2]
            assert len(set.union(*paid)) == sum(map(len, paid))
            kept = sum(not paid[i] or not paid[i + 2] for i in (0, 1))
            assert 2 * (2 - kept) <= len(cross)
            later_tiles = [(x - shift) // width for x in later]
            late = Counter(min(i, j) for i, j in zip(later_tiles, later_tiles[1:]) if i != j)
            for tile in range(min(tiles), max(tiles)):
                post += min(width, late[tile])
                clipped += late[tile] > width
            tests += 1
        assert earlier == sum(map(abs, steps)) and post == expected
    print("walk-shifts", tests, "hidden departures", hidden, "strict clips", clipped)


if __name__ == "__main__":
    cofactor_audit()
    row_audit()
    rounding()
    grid_audit()
