"""Finite checks for the reader and list arguments. Uses only Python 3.10+."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb


def bits(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


def parity(x):
    return x.bit_count() % 2


def readers():
    # Two sources (rows), four sinks (columns), eight raw inputs in row order.
    # Two local two-variable functions range independently over all truth tables.
    # Nonlinear history masks are removed by a final triangular layer when the
    # underlying vector itself is affine. That layer takes no further raw pins.
    n, q, t = 8, 6, 4
    cube = range(1 << n)
    masks = [15, 240, 17, 34, 68, 136]
    cnt = Counter()

    def src(e):
        return e // 4

    def dst(e):
        return 2 + e % 4

    def success(x, y, i):
        return (run[x] ^ run[y]) % (2 << i) == (1 << i)

    def control(i, h):
        return 0 if i < 2 else ((h & 1) & ((h >> (i - 1)) & 1))

    for j, a, b in product((0, 2), range(16), range(16)):
        run, carried = [], []
        for x in cube:
            z = h = 0
            for i, mask in enumerate(masks):
                bit = parity(mask & x)
                if i == 0:
                    bit ^= (a >> ((x >> j) & 3)) & 1
                if i == dst(j):
                    addr = ((x >> j) & 1) + 2 * ((x >> (j + 4)) & 1)
                    bit ^= (b >> addr) & 1
                z |= bit << i
                h |= (bit ^ control(i, h)) << i
            run.append(h)
            carried.append(z)
        cnt["networks"] += 1
        if any(len({run[x]} | {run[x ^ (1 << e)] for e in range(n)}) != n + 1
               for x in cube):
            cnt["excluded"] += 1
            continue
        is_affine = all(carried[x] ^ carried[x ^ (1 << e)] ==
                        carried[0] ^ carried[1 << e] for x in cube for e in range(n))
        cnt["affine carried" if is_affine else "nonlinear carried"] += 1
        silent = [[not success(x, x ^ (1 << e), src(e)) for x in cube] for e in range(n)]
        alpha = [sum(row) for row in silent]
        assert sum(alpha) <= q * len(cube)
        cnt["first misses"] += sum(alpha)
        candidates = (0, 1, 4, 5)
        reserve = [min((k + 2, k + 3), key=lambda e: alpha[e]) for k in (0, 4)]
        beta = Counter()
        for x in cube:
            assert all(silent[e][x] + silent[e + 4][x] <= 1 for e in range(4))
            missed = Counter()
            for e in candidates:
                u, v = src(e), dst(e)
                g = reserve[u]
                y = x ^ (1 << e) ^ (1 << g)
                if not success(x, y, v):
                    beta[e] += 1
                if (run[x] ^ run[y]) & (1 << u):
                    assert silent[e][x] or silent[g][x ^ (1 << e)]
                else:
                    assert (run[x] ^ run[y]) % (1 << v) == 0
                    missed[u] += int(not success(x, y, v))
            assert max(missed.values(), default=0) <= 1
            cnt["cancelled misses"] += sum(missed.values())
        assert sum(beta.values()) <= 2 * q * len(cube)
        kept = sum(1 << e for e in candidates if 2 * t * (alpha[e] + beta[e]) <= len(cube))
        for edges in range(1, 1 << n):
            if edges & ~kept or edges.bit_count() > t or any(parity(edges & m) for m in masks):
                continue
            good = 0
            for x in cube:
                works = True
                for i, mask in enumerate(masks):
                    y = x
                    for e in bits(edges & mask):
                        z = y ^ (1 << e)
                        if i >= 2:
                            z ^= 1 << reserve[src(e)]
                        works &= success(y, z, i)
                        y = z
                    assert (y & mask) == ((x ^ edges) & mask)
                if works:
                    assert run[x] == run[x ^ edges]
                    good += 1
            assert 2 * good >= len(cube)
            cnt["even supports"] += 1
            if is_affine:
                assert carried[0] == carried[edges]
                cnt["affine supports"] += 1

    # A collision need not translate to zero when the carried bit is nonlinear.
    raw_or = (0, 1, 1, 1)
    assert raw_or[1] == raw_or[2] and raw_or[1 ^ 2] != raw_or[0]
    assert cnt["first misses"] and cnt["cancelled misses"]
    assert cnt["even supports"] > cnt["affine supports"] > 0
    return dict(cnt)


def lists():
    # Every ordered assignment of four labelled edges into K_(2,2).
    # Use integer weights scaled by scale**n, with scale = 4 B.
    n = 4
    cube, scale = range(1 << n), 4 * n
    points = [1 << i | 1 << j for i in range(2) for j in range(2, 4)]
    cnt = Counter()
    vanishes = Counter()
    for columns in product(points, repeat=n):
        cnt["graphs"] += 1
        records = []
        by_record = defaultdict(list)
        for x in cube:
            z = 0
            for i in bits(x):
                z ^= columns[i]
            records.append(z)
            by_record[z].append(x)
            if not z:
                vanishes[x.bit_count()] += 1
        zero = None
        for mask in reversed(cube):
            sums = Counter()
            for x in cube:
                if not x & ~mask:
                    sums[records[x]] += scale ** (n - x.bit_count())
            if mask == cube[-1]:
                zero = sums[0]
            assert max(sums.values()) == sums[0] <= zero
            cnt["column sets"] += 1
        cnt["scaled moment sum"] += zero
        for fiber in by_record.values():
            for k in range(1, len(fiber) + 1):
                for family in combinations(fiber, k):
                    cnt["positive lists"] += 1
                    d, y, other = max(((a ^ b).bit_count(), a, b)
                                      for a in family for b in family)
                    diff = y ^ other
                    bins = Counter()
                    for x in family:
                        v = x ^ y
                        outside = (v & ~diff).bit_count()
                        assert 2 * outside == v.bit_count() + (x ^ other).bit_count() - d <= d
                        bins[v & diff] += 1
                    assert len(bins) <= 1 << d
                    assert max(bins.values()) * scale ** (n - d // 2) <= zero
    for j, count in vanishes.items():
        assert count * 2 ** j <= cnt["graphs"] * comb(n, j) * j ** j
    assert cnt["scaled moment sum"] < 4 * cnt["graphs"] * scale ** n
    return dict(cnt)


if __name__ == "__main__":
    print("readers", readers())
    print("lists", lists())
