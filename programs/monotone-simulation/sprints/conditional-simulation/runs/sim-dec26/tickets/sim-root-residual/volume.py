"""Finite checks of the volume argument and of two-sided population pruning."""
from itertools import combinations, product
from math import comb


def ball_checks():
    checks = 0
    for m in (256, 511, 512, 1024, 4096, 8192):
        r = m // 256
        volume = sum(comb(m, i) for i in range(r + 1))
        for delta in range(1, 2 * r + 1):
            # Choose shared flips on the differing coordinates, then outside.
            common = sum(
                comb(delta, j) * comb(m - delta, u)
                for j in range(delta + 1)
                for u in range(r - max(j, delta - j) + 1)
            )
            assert (1 << delta) * common <= 2 * volume
            checks += 1
        for i in range(1, 3 * r + 1):
            a = sum(comb(m, j) for j in range(i))
            b = a + comb(m, i)
            if i <= r:
                assert 255 * a <= b
            if i > r:
                assert b <= 512 * a
    return checks


def affine_checks():
    # All supports and all binary affine maps on the 3-cube. The offset
    # accounts for the requested label, so it suffices to count hits on 0.
    m = 3
    size = 1 << m
    checks = 0
    for b in range(1, m + 1):
        q = 1 << b
        maps = q ** (m + 1)
        fibers = [0] * (1 << size)
        for c, a0, a1, a2 in product(range(q), repeat=m + 1):
            mask = 0
            for x in range(size):
                image = c ^ ((x & 1) * a0) ^ (((x >> 1) & 1) * a1) ^ ((x >> 2) * a2)
                mask |= (image == 0) << x
            fibers[mask] += 1
        occupied = [(f, count) for f, count in enumerate(fibers) if count]
        for union in range(1 << size):
            w = union.bit_count()
            hits = [((union & f).bit_count(), count) for f, count in occupied]
            assert q * sum(h * count for h, count in hits) == w * maps
            assert q * q * sum(h * h * count for h, count in hits) <= (
                w * w + q * w
            ) * maps
            if w >= 2 * q:
                miss = sum(count for h, count in hits if h == 0)
                assert 2 * miss <= maps
                assert q * miss ** (m + 1) < maps ** (m + 1)
            checks += 1
    return checks


def population_checks():
    # In each block a low selects one of two bits. A high adds a third
    # dummy bit to its choice. No low is below a high, since on the first
    # four blocks low weights of the choice string are 0 or 2, high 1.
    # Four extra free blocks ensure >1 residuals at distance >1 whenever
    # a pair has any completion. Raw cap 2, K = 1, e = 1, d = 0.
    n = 8
    low = [tuple(1 << x for x in word)
           for word in product(range(2), repeat=n) if sum(word[:4]) in (0, 2)]
    high = [tuple(4 | (1 << x) for x in word)
            for word in product(range(2), repeat=n) if sum(word[:4]) == 1]
    bags = [()] + [(j,) for j in range(n)]
    unions = sorted({tuple(sorted(set(s + t))) for s in bags for t in bags})
    masks = {(s, t): tuple(sorted(set(s + t))) for s in bags for t in bags}

    def offers(row, bag):
        return list(product(*[[b for b in (1, 2, 4) if row[i] & b] for i in bag]))

    def paired(row, s, t, z):
        for w in offers(row, t):
            assignment = dict(zip(s, z))
            if all(assignment.get(i, b) == b for i, b in zip(t, w)):
                assignment.update(zip(t, w))
                u = masks[s, t]
                yield u, tuple(assignment[i] for i in u)

    def actual(rows):
        table = {}
        for row in rows:
            for u in unions:
                outside = tuple(bit for i, bit in enumerate(row) if i not in u)
                for z in offers(row, u):
                    table.setdefault((u, z), set()).add(outside)
        for residuals in table.values():
            assert len(residuals) >= 4
            a, b = list(residuals)[:2]
            assert sum((x ^ y).bit_count() for x, y in zip(a, b)) > 1
        return set(table)

    def glued(leaf, history):
        for a, b in reversed(history):
            leaf = a or (b and leaf)
        return leaf

    histories = {w: [] for w in low + high}
    x, y = set(low), set(high)
    sizes = [(len(x), len(y))]
    circuits = 0
    for _ in range(3):
        ax, ay = actual(x), actual(y)
        live = ax & ay
        # Exact slots. A nonviable class pair has an empty side here.
        # For G use 0 when the low side is empty and 1 otherwise.
        for row, history in histories.items():
            a = any((u, z) in ax - live for u in unions for z in offers(row, u))
            b = all(any(all(any(pair in ax for pair in paired(row, s, t, z))
                            for t in bags) for z in offers(row, s)) for s in bags)
            history.append((a, b))
        x = {w for w in x if all((u, tuple(w[i] for i in u)) in live for u in unions)}
        y = {w for w in y if all(any(all(any(pair in live for pair in paired(w, s, t, z))
                                         for t in bags) for z in offers(w, s)) for s in bags)}
        for row, history in histories.items():
            first, second = glued(False, history), glued(True, history)
            if row in low:
                assert (row in x or first) and second
            else:
                assert not first and (row in y or not second)
            circuits += 2
        sizes.append((len(x), len(y)))
    assert sizes == [(112, 64), (16, 64), (16, 0), (0, 0)]
    return sizes, circuits


if __name__ == "__main__":
    print("ball intersections", ball_checks())
    print("affine moment checks", affine_checks())
    print("surviving populations and gates", population_checks())
