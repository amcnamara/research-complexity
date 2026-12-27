"""Finite checks of the weighted chain argument. Standard library, no input."""

from fractions import Fraction as F
from functools import lru_cache, reduce
from itertools import combinations, permutations, product
from math import prod
from operator import and_


def charge():
    """All nonempty 3 by 3 relations. Use nonuniform integer numerators
    on every nonempty complete rectangle and normalize at the lightest pair.
    """
    cases = 0
    for rows in product(range(8), repeat=3):
        active = rows[0] | rows[1] | rows[2]
        if not active:
            continue
        pairs = [(i, z) for i in range(3) for z in (1, 2, 4) if rows[i] & z]
        tiles = []
        for left, right in product(range(1, 8), repeat=2):
            if all(not left >> i & 1 or right & ~rows[i] == 0 for i in range(3)):
                tiles.append((left, right, 1 + (17 * left + 5 * right) % 11))
        unit = min(sum(n for l, r, n in tiles if l >> i & 1 and r & z)
                   for i, z in pairs)
        assert unit > 0
        for order in permutations(range(3)):
            seen, blocks = 0, []
            for i in order:
                fresh = rows[i] & ~seen
                if fresh:
                    blocks.append(fresh)
                seen |= fresh
            for E in range(8):
                if E & ~active:
                    continue
                removed = [(l, n) for l, r, n in tiles if E & r]
                count = sum(bool(c & E) for c in blocks)
                assert sum(n for _, n in removed) >= unit * count
                for i in range(3):
                    if not (rows[i] & E):
                        assert all(not l >> i & 1 for l, _ in removed)
                cases += 1
    print("weighted cases", cases)


def partitions(K):
    """Nontrivial partitions of labels, each part a bitmask."""
    def visit(i, parts):
        if i == K:
            if len(parts) > 1:
                yield parts
            return
        yield from visit(i + 1, parts + (1 << i,))
        for j, part in enumerate(parts):
            yield from visit(i + 1, parts[:j] + (part | 1 << i,) + parts[j + 1:])
    return tuple(visit(0, ()))


def bits(K):
    return [1 << i for i in range(K)]


@lru_cache(None)
def table_probability(K, pi, block):
    """Exact integral over a single shared threshold, with a common fallback.
    Each question is the bitmask of its correct labels.
    """
    r = tuple(sum(p for p, bit in zip(pi, bits(K)) if a & bit) for a in block)
    ends = sorted({F(0), F(1, 2)} | {min(x, 1 - x) for x in r})
    prob = F(0)
    for left, right in zip(ends, ends[1:]):
        t = (left + right) / 2
        for L in bits(K):
            good = all(x >= 1 - t or (1 - x < 1 - t and L & a)
                       for x, a in zip(r, block))
            if good:
                prob += 2 * (right - left) / K
    least = min(r)
    if least >= F(3, 4):
        assert prob >= 1 - 2 * (1 - least)
    assert prob >= least / K
    return least, prob


@lru_cache(None)
def masks(K, block):
    return tuple(int(any((a & S) == 0 for a in block)) for S in range(1 << K))


@lru_cache(None)
def powers(n):
    return F(1, 1 << n)


@lru_cache(None)
def splits(K):
    return partitions(K)


def leaf(b, k, weighted):
    """Block multiplicities chosen so every branch weight is dyadic."""
    K = 1 << b
    assert K < k and sum(n for _, n in weighted) <= k * k
    assert all(reduce(and_, block) for block, _ in weighted)
    d = [sum(n * masks(K, block)[S] for block, n in weighted)
         for S in range(1 << K)]
    assert all(b * n % k == 0 for n in d)
    u = [powers(b * n // k) for n in d]
    if any(sum(u[S] for S in parts) <= 1 for parts in splits(K)):
        return None
    U = sum(u[a] for a in bits(K))
    pi = tuple(u[a] / U for a in bits(K))
    assert U > 1
    mean = sum(p * d[a] for p, a in zip(pi, bits(K)))
    assert mean <= k
    data = [(*table_probability(K, pi, block), n) for block, n in weighted]
    assert sum(n * (1 - r) for r, _, n in data) <= mean
    h = 1
    while True:
        count = sum(n for r, _, n in data if r <= powers(2 * b + h))
        if not count:
            break
        assert count * b * (1 << h) <= 4 * k
        h += 1
    probability = prod(p**n for _, p, n in data)
    assert probability >= powers(26 * b * k)
    return pi, probability


def profiles():
    """All one- and two-question blocks admitting a common label."""
    for b, k in ((1, 4), (2, 8)):
        K = 1 << b
        options = range(1, 1 << K)
        blocks = [(a,) for a in options]
        blocks += [(a, c) for a, c in combinations(options, 2) if a & c]
        results = [leaf(b, k, ((a, k // b), (c, k // b)))
                   for a in blocks for c in blocks]
        print("blocks", b, k, len(blocks), "profiles", len(results),
              "terminal", sum(r is not None for r in results))
    # Two questions in each exceptional block. Their only common correct
    # label is 2 (bit 4), yet each question also has a popular correct label.
    b, k = 2, 128
    copies = k // 2
    pi, p = leaf(b, k, (((5, 6), copies), ((3,), k * k - copies)))
    assert pi[2] < powers(255)
    assert pi[2]**copies < powers(26 * b * k)
    assert p >= powers(3 * copies + 1)
    print("shared rare label", "direct < 2^-16320", "threshold >= 2^-193")


def rare():
    """A nonempty tail. One block requires label 2, the others exclude it.
    k=256, b=2. Enclose the irrational weights by rationals.
    """
    k, b, h = 256, 2, 3
    # u_2=2^-6 from 768 losses. u_0=u_1=u_3=2^(-1/128) from one.
    lower = F(127, 128)
    assert lower**128 < F(1, 2)
    # Partitions mixing label 2 with another have a term of weight one.
    # Otherwise the partition sum is at least the following quantity.
    assert lower + powers(6) > 1
    rmin, rmax = (powers(6) / (3 * u + powers(6)) for u in (1, lower))
    assert powers(2*b+h+1) < rmin <= rmax <= powers(2*b+h)
    assert b * (1 << h) <= 4 * k
    print("rare question", "one block at h=1,2,3 and none thereafter")


def relay():
    """Two alpha values, 16 coordinates, unequal local symbols.
    Test actual reports for k=7, with the same promise in both regimes.
    """
    symbols = range(4)
    sets = list(map(frozenset, combinations(symbols, 2)))
    # Split each tile of weight 1/2 unevenly.
    weights = (F(1, 1000), F(499, 1000))
    assert sum(weights) * len(sets) * 16 == 48
    for s, t in product(symbols, repeat=2):
        assert sum(w for R in sets for w in weights if s in R and t not in R) == (s != t)
    # x=(c,i,s), y=(mask,gate), z=(i,t). P requires equal coordinates
    # and unequal symbols, Q rejects t=3 with the gate on.
    # Output c xor parity(mask & i). D2 reads the low label bit.
    def target(c, mask, i):
        return c ^ ((mask & i).bit_count() % 2)

    def block(i, t, width):
        # For each i take representatives s=0 and then s=1.
        return 2 * (i % width) + (t == 0)

    def observer(header, y, b, width):
        c, cell = header
        mask, _ = y
        req = tuple(target(c, mask, width * cell + j // 2) for j in range(2 * width))
        counts = tuple(req.count(1 - (l % 2)) for l in range(1 << b))
        if b == 1:
            # pi_min >= 1/(1+2^(8/7)) > 1/5. Threshold 1/16
            # always falls back, so all 256 fallback strings are tables.
            assert max(counts) <= 8
            return header, counts, req
        default = counts.index(min(counts))
        diff = tuple((j, value) for j, value in enumerate(req) if value != default % 2)
        assert len(diff) <= 7
        return header, default, diff

    def reader(report, z, b, width):
        (_, cell), hint, detail = report
        i, t = z
        if cell != i // width:
            return 0
        j = block(i, t, width)
        if b == 1:
            return detail[j]
        return dict(detail).get(j, hint) % 2

    for b, width in ((1, 4), (3, 2), (6, 1)):
        # Split a node of size n by the next high coordinate bit,
        # taking even and odd labels as the two parts. Each loses n blocks.
        # Such a split pays iff b*n >= k. At terminal width a mixed part
        # costs 1, while pure parts cost >= 2*2^(-b*width/k) by convexity.
        # The gate leaves at least one question in each block.
        assert b * width < 7 <= b * 2 * width
        trials = 0
        for c, i, s, mask, gate in product(range(2), range(16), symbols, range(16), range(2)):
            header = c, i // width
            report = observer(header, (mask, gate), b, width)
            for t in symbols:
                if s == t or (gate and t == 3):
                    continue
                assert target(c, mask, i) == reader(report, (i, t), b, width)
                trials += 1
        print("relay b", b, "legal triples", trials)


if __name__ == "__main__":
    charge()
    profiles()
    rare()
    relay()
