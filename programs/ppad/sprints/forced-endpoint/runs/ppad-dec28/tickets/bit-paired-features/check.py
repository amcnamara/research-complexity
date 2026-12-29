"""Finite checks of transcript masking over F2. No third-party imports."""
from itertools import combinations, product
from math import comb, prod
from random import Random


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length() - 1
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def query(k, terms):
    """Bits 0..k-1 are row inputs, then columns, then controls.
    Each term is (i,j,truth table in lex order). Subtract the origin answer.
    """
    linear, rows = 0, [0]*(3*k)
    for i, j, table in terms:
        assert 0 <= i < j < 3*k
        a, b, c, d = [(table >> s) & 1 for s in range(4)]
        linear ^= ((a ^ c) << i) ^ ((a ^ b) << j)
        rows[i] ^= (a ^ b ^ c ^ d) << j

    def evaluate(w):
        bit = (w & linear).bit_count()
        while w:
            i = (w & -w).bit_length() - 1
            w &= w-1
            bit ^= (w & rows[i]).bit_count()
        return bit & 1

    mixed = [row >> k & ((1 << k)-1) for row in rows[:k]]
    if len({p for i, j, _ in terms for p in (i, j)}) == 2 * len(terms):
        assert rank(mixed) == sum(row.bit_count() for row in mixed)
    return evaluate, mixed


def cover(rows):
    """Try all left choices and force the right endpoints of uncovered edges."""
    k = len(rows)
    best = k
    for left in range(1 << k):
        right = 0
        for i, row in enumerate(rows):
            if not (left >> i & 1):
                right |= row
        best = min(best, left.bit_count()+right.bit_count())
    return best


def check(k, path, rng):
    t = len(path)
    n = 1 << k
    words = range(n)
    qs = [query(k, terms) for terms in path]
    mixed_union = [0]*k
    for _, rows in qs:
        for i, row in enumerate(rows):
            mixed_union[i] |= row

    def on(z, a, b):
        bits = z << (2*k) | b << k | a
        return all(f(bits) == 0 for f, _ in qs)

    # The order among masks of identical weight is immaterial.
    z, w = next((z, w) for z in sorted(words, key=int.bit_count, reverse=True)
                for w in words if on(z, w, w))
    kept = []
    for y in words:
        x = w ^ (y & z)
        if on(z | y, x, x):
            assert (y & ~z) == 0
            kept.append(x)
    assert len(kept) == len(set(kept)) and len(kept) << (2*t) >= n

    indicator = [sum(int(on(z, u, v)) << v for v in words) for u in words]
    cost = rank(indicator)
    assert cost <= sum(comb(k+1, i) for i in range(t+1))
    assert cost <= prod(2 + rank(rows) for _, rows in qs)
    assert cost <= 1 << (t + cover(mixed_union))

    # Arbitrary bits off the path, exact common colour everywhere on it.
    residual = []
    for i, u in enumerate(kept):
        row = ind = 0
        for j, v in enumerate(kept):
            required = (indicator[u] >> v) & 1
            entry = int((u ^ v) & z == 0) if required else rng.getrandbits(1)
            row |= entry << j
            ind |= required << j
        assert row & ind == 1 << i
        residual.append(row)
    assert len(kept) <= rank(residual) * cost
    return len(kept)


def run():
    rng = Random(17)
    # Every nonconstant-coefficient pattern of two disjoint terms on six bits.
    disjoint = 0
    for p, q in combinations(combinations(range(6), 2), 2):
        if set(p) & set(q):
            continue
        for a, b in product(range(0,16,2), repeat=2):
            check(2, [[(*p, a), (*q, b)]], rng)
            disjoint += 1

    # All pairs of bilinear forms on two sites per side, all single forms on three.
    bilinear = 0
    for k, t in [(2, 2), (3, 1)]:
        for masks in product(range(1 << (k*k)), repeat=t):
            path = [[(i, k+j, 8) for i in range(k) for j in range(k)
                     if mask >> (i*k+j) & 1] for mask in masks]
            check(k, path, rng)
            bilinear += 1

    seeded = 0
    for k in range(3, 8):
        for t in range(1, 4):
            for _ in range(4):
                path = [[(*sorted(rng.sample(range(3*k), 2)), rng.randrange(16))
                         for _ in range(4*k)] for _ in range(t)]
                check(k, path, rng)
                seeded += 1

    # OR tests on disjoint control pairs attain the support loss.
    for t in range(4):
        path = [[(14 + 2*i, 15 + 2*i, 14)] for i in range(t)]
        assert check(7, path, rng) == 1 << (7-2*t)

    print(f"disjoint={disjoint}, bilinear={bilinear}, seeded={seeded}, tight support=4")


if __name__ == "__main__":
    run()
