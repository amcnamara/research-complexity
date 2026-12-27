"""Exact structural controls for the weighted chain. Standard library only."""
from fractions import Fraction as F
from functools import lru_cache, reduce
from itertools import combinations, permutations, product
from math import comb, isqrt, prod
from operator import and_


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


@lru_cache(None)
def height(rows):
    # Maximum number of strict increases of the union, over all row orders.
    # After picking a first row its questions can never be fresh again.
    return max((1 + height(tuple(sorted({s & ~r for s in rows if s & ~r})))
                for r in rows if r), default=0)


def triangle_test():
    cases = 0
    for rows in product(range(8), repeat=4):
        bound = height(rows)
        for order in permutations(range(4)):
            seen = 0
            blocks = []
            for i in order:
                if rows[i] & ~seen:
                    blocks.append(rows[i] & ~seen)
                    seen |= rows[i]
            for lost in range(8):
                if lost & ~seen:
                    continue
                child = tuple(r for r in rows if not r & lost)
                touched = sum(bool(block & lost) for block in blocks)
                assert height(child) + touched <= bound
                cases += 1
    print("Ordered-pair charges:", cases)


def graph_test():
    # A single alpha fibre. The first input picks a site, Q is a partial
    # bit assignment, and the second separate label is its bit there.
    # For each proposed cell the binary completions form a clique and
    # zero-filling gives a coloring of the same size.
    words = list(product((-1, 0, 1), repeat=5))
    for cell in range(1, 32):
        sites = tuple(indices(cell))
        clique = list(product((0, 1), repeat=len(sites)))
        assert len(clique) == 2**len(sites)
        assert all(any(u != v for u, v in zip(x, y)) for x, y in combinations(clique, 2))
        colors = {x: tuple(max(0, x[i]) for i in sites) for x in words}
        assert set(colors.values()) == set(clique)
        for x, y in combinations(words, 2):
            if colors[x] == colors[y]:
                assert all(x[i] < 0 or y[i] < 0 or x[i] == y[i] for i in sites)
    print("Conflict graphs: 31 first-message cells on 243 partial words")


def tier_plan(needs, b, k):
    """Each question gives the bit mask of all its correct labels.
    Return either a paying partition of labels or the integer level vector.
    Level numbers in this file start at 1.
    """
    K = 1 << b
    full = (1 << K) - 1
    assert all(reduce(and_, block, full) for block in needs)

    def cost(group):
        return sum(any(not mask & group for mask in block) for block in needs)

    d = [cost(1 << l) for l in range(K)]
    if min(d) >= k:
        return tuple(1 << l for l in range(K)), None
    levels = tuple(max(1, (n + k - 1) // k) for n in d)
    assert max(levels) <= k
    for h in range(2, k + 1):
        H = sum(1 << l for l in range(K) if levels[l] <= h)
        if H == full:
            break
        if cost(H) * 2**(h - 2) >= k:
            return (H,) + tuple(1 << l for l in indices(full ^ H)), None
    return None, levels


def records(needs, levels, b, k):
    """Integrate the sufficient events exactly. Realize one admissible
    table record per block. No probability or randomness in the decoder.
    """
    K = 1 << b
    base = levels.index(1)
    full = (1 << K) - 1
    losses, exceptional, table = [], [], []
    for block in needs:
        work = reduce(and_, block, full)
        assert work
        if work >> base & 1:
            # All labels through g agree on every required question.
            g = min((levels[l] - 1 for l in indices(full ^ work)), default=k)
            losses.append(F(1, K * 2**g) if g < k else F(0))
            table.append((g, K - 1))  # g = 0 means inactive
        else:
            h = max(min(levels[l] for l in indices(mask)) for mask in block)
            exceptional.append(h)
            table.append((h, next(indices(work))))
    assert sum(losses) <= k and all(0 <= d <= F(1, 2) for d in losses)
    assert len(exceptional) <= k and sum(h - 1 for h in exceptional) <= 3 * k
    mass = prod(1 - d for d in losses) * prod(F(1, K*K * 2**(h-1)) for h in exceptional)
    assert mass >= F(1, 2**(7*b*k))
    return tuple(table), mass


def rare_cases():
    # Multiple questions per block can defeat any fixed cheap label.
    b, k = 2, 32
    needs = [(5, 6)] * 15 + [(3,)] * 900
    split, levels = tier_plan(needs, b, k)
    assert split is None and levels == (1, 1, 29, 29)
    assert (5 & 6) == 4 and all(mask & 3 for mask in needs[0])
    table, _ = records(needs, levels, b, k)
    assert table[0] == (1, 2)  # two distinct correct low-level witnesses
    # A single question actually needs a higher level.
    mixed = [(5, 6)] * 8 + [(4,)] + [(3,)] * 98
    split, levels = tier_plan(mixed, b, k)
    assert split is None and levels[2] == 4
    table, _ = records(mixed, levels, b, k)
    assert table[8] == (4, 2)
    # One more group of rare questions crosses the split threshold.
    critical = [(4,)] * 16 + [(3,)] * 98
    split, _ = tier_plan(critical, b, k)
    assert split == (3, 4, 8)
    print("Cheap witnesses, forced level four, grouped split: passed")


def weight(n, t):
    # P links a point to each t-subset containing it.
    # Complete rectangles extend to all columns containing their left side.
    height_area, r = max((s * comb(n-s, t-s), s) for s in range(1, t+1))
    w = F(t * comb(n, t), height_area)
    # Uniform weights on r-set rectangles attain the area lower bound.
    unit = F(1, comb(t - 1, r - 1))
    assert unit * comb(n, r) == w
    for col in combinations(range(n), t):
        for i in range(n):
            assert sum(unit for left in combinations(col, r) if i in left) == (i in col)
    return w


def relay(n, t, copies, a, b):
    """Disjoint copies of subset incidence, duplicated across alpha.
    The second separate decoder answers tests of label bits. Columns
    with the same incidence can ask different tests.
    """
    K = 1 << b
    w = copies * weight(n, t)
    k = 1 + isqrt((w.numerator - 1) // w.denominator)
    assert (k-1)**2 < w <= k*k
    p, q = a + b*k, a + 38*b*k
    assert (q - a)**2 <= (76*b)**2 * w
    cols = list(combinations(range(n), t))
    funcs = list(range(1, b+1)) + [0]
    symbols = range(n)
    # Legal exactly for matching copy i and s in the column.
    # y can omit whole copies, or suppress the parity test on odd columns.
    def Q(y, z):
        i, col, j = z
        return y[i] >= 0 and (j != 0 or col % 2 == 0)

    def beta(x, y):
        c, i, _ = x
        return (max(y[i], 0) ^ c) % K

    def D2(l, z):
        j = z[2]
        return (l >> (j - 1) if j else l.bit_count()) & 1

    def D1(c, y, z):
        return D2((max(y[z[0]], 0) ^ c) % K, z)

    X = list(product(range(1 << a), range(copies), symbols))
    questions = {x: {(x[1], col, j) for col, points in enumerate(cols)
                     if x[2] in points for j in funcs} for x in X}
    rows = set(product(range(2), repeat=copies))
    rows.update(tuple((u + v*i) % K for i in range(copies))
                for u, v in product(range(K), repeat=2))
    rows.update(tuple(-1 if i == g else (i + g) % K for i in range(copies))
                for g in range(copies))
    rows.add((-1,) * copies)
    Y = sorted(rows)
    colors = {(z, bit): sum(1 << l for l in range(K) if D2(l, z) == bit)
              for z in set().union(*questions.values()) for bit in (0, 1)}
    A, B, public = {}, {}, {}
    leaves = [0] * (1 << a)
    lb = (k-1).bit_length()

    def build(c, cell):
        block = {}
        for x in cell:
            fresh = questions[x].difference(block)
            if fresh:
                j = max(block.values(), default=-1) + 1
                block.update((z, j) for z in fresh)
        m = max(block.values(), default=-1) + 1
        assert m <= k*k
        plans = {}
        for y in Y:
            needs = [set() for _ in range(m)]
            for z, j in block.items():
                if Q(y, z):
                    needs[j].add(colors[z, D1(c, y, z)])
            parts, levels = tier_plan(needs, b, k)
            if parts:
                # This y is fixed when the maps are defined.
                assert sum(parts) == (1 << K) - 1
                groups = [[x for x in cell if part >> beta(x, y) & 1] for part in parts]
                assert max(map(len, groups)) < len(cell)
                for group in groups:
                    if group:
                        build(c, group)
                return
            plans[y] = needs, levels

        assert leaves[c] < 1 << (b*k)
        header = (c << (b*k)) | leaves[c]
        leaves[c] += 1
        assert header < 1 << p
        for x in cell:
            A[x] = header
        library = {}
        ib = m.bit_length()
        public[header] = (block, ib, library)
        for y, (needs, levels) in plans.items():
            base = levels.index(1)
            if K >= k:
                payload = base
                pairs = [(j+1, next(indices(reduce(and_, masks))))
                         for j, masks in enumerate(needs)
                         if any(not mask >> base & 1 for mask in masks)]
                assert len(pairs) <= k
                for pos, label in pairs + [(0, 0)] * (k - len(pairs)):
                    payload = (((payload << ib) | pos) << b) | label
                assert b + k*(ib+b) <= 5*b*k
            else:
                rec, _ = records(needs, levels, b, k)
                # Finite replay only. Store one satisfying sample per
                # distinct record. The general proof fixes the list by mass.
                index = library.setdefault(rec, len(library))
                assert index < 1 << (11*b*k) and K*lb <= 3*b*k
                digits = sum((r-1) << (l*lb) for l, r in enumerate(levels))
                payload = (digits << (11*b*k)) | index
            assert payload < 1 << (q-p)
            B[header, y] = (header << (q-p)) | payload
        public[header] = block, ib, tuple(library)

    for c in range(1 << a):
        build(c, [x for x in X if x[0] == c])

    def reader(word, z):
        header, payload = divmod(word, 1 << (q-p))
        block, ib, library = public[header]
        if z not in block:
            return 0
        j = block[z]
        if K >= k:
            for _ in range(k):
                payload, label = divmod(payload, K)
                payload, pos = divmod(payload, 1 << ib)
                if pos == j + 1:
                    return D2(label, z)
            return D2(payload, z)
        digits, index = divmod(payload, 1 << (11*b*k))
        levels = [1 + ((digits >> (l*lb)) % (1 << lb)) for l in range(K)]
        h, backup = library[index][j]
        base = levels.index(1)
        if any(r <= h and D2(l, z) != D2(base, z) for l, r in enumerate(levels)):
            return D2(backup, z)
        return D2(base, z)

    trials = 0
    for x, y in product(X, Y):
        word = B[A[x], y]
        assert word < 1 << q
        for z in questions[x]:
            if Q(y, z):
                assert D1(x[0], y, z) == D2(beta(x, y), z) == reader(word, z)
                trials += 1
    print("point, subset, copies, a, b:", n, t, copies, a, b,
          "w, k:", w, k, "leaves:", leaves, "legal triples:", trials)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    graph_test()
    triangle_test()
    rare_cases()
    relay(1, 1, 1, 0, 1)
    relay(8, 6, 1, 0, 1)
    relay(4, 3, 3, 0, 1)
    relay(7, 6, 8, 0, 1)
    relay(7, 6, 8, 1, 2)
    relay(8, 6, 5, 0, 2)
    relay(8, 6, 5, 1, 3)
