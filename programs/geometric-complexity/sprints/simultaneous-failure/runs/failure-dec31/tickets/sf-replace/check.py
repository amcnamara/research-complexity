"""Finite exact checks for Sections 1 and 2 of support.md. Run with Python 3."""

from functools import lru_cache
from fractions import Fraction as Q
from itertools import product


def subsets(mask):
    current = mask
    while True:
        yield current
        if not current:
            return
        current = (current - 1) & mask


def bits(mask):
    while mask:
        i = mask & -mask
        yield i
        mask ^= i


def forced_bits(t, b, mask, good):
    """Direct intersection over successful completions of the revealed word."""
    revealed = b & ~mask
    completions = [c for c in good if not c & ~t and (c & ~mask) == revealed]
    if not completions:
        return 0
    forced = mask
    for c in completions:
        forced &= ~c
    return forced


def mask_check():
    # All possible success predicates on a three-label hidden set.
    t = 7
    pairs = toggles = 0
    for family in range(1 << (t + 1)):
        good = {b for b in subsets(t) if family & (1 << b)}
        for b, mask in product(good, subsets(t)):
            pairs += 1
            c = b | mask
            for i in bits(t ^ c):
                if not any((x | i) in good for x in subsets(c)):
                    assert forced_bits(t, b, mask | i, good) & i
                    toggles += 1
    return pairs, toggles


def extend(basis, vectors):
    """A rational row basis with unique, normalized pivots."""
    rows = dict(basis)
    for vector in vectors:
        row = list(map(Q, vector))
        for j, pivot in sorted(rows.items()):
            if row[j]:
                row = [v - row[j] * u for v, u in zip(row, pivot)]
        if any(row):
            j = next(k for k, value in enumerate(row) if value)
            rows[j] = tuple(v / row[j] for v in row)
    return rows


def check_space(h, columns):
    """Sum over all T, A, B, H with the product-law integer weights."""
    full = (1 << h) - 1
    d = len(extend({}, columns))
    denom = 12**h
    sums = [Q(0)] * 8
    count = 0

    @lru_cache(None)
    def success(a):
        hit = extend({}, (columns[x] for x in subsets(full) if (x & a).bit_count() == 1))
        return {b for b in subsets(full ^ a) if len(extend(hit, [columns[b]])) > len(hit)}

    for t in subsets(full):
        outside = full ^ t
        for a in subsets(outside):
            seen = {}
            failed = passed = 0
            for i in bits(outside):
                new = extend(seen, (columns[x | i] for x in subsets(t)))
                if len(new) > len(seen):
                    if a & i:
                        passed += 1
                        seen = new
                    else:
                        failed |= i
            assert passed <= len(seen) <= d
            cost = failed.bit_count()
            good = success(a)
            for b, mask in product(subsets(t), repeat=2):
                count += 1
                # P(T) = 2^-h, P(H|T) = 2^-|T|, P(A,B|T) = 2^(|A|+|B|)/3^h.
                w = 1 << (outside.bit_count() + a.bit_count() + b.bit_count())
                c = b | mask
                guess = sum(i for i in bits(full & ~(a | c))
                            if any((x | i) in good for x in subsets(c)))
                assert not (guess & outside & ~failed)
                fp = (guess & outside).bit_count()
                miss = (t & ~(c | guess)).bit_count()
                ok = int(b in good)
                z = forced_bits(t, b, mask, good).bit_count()
                values = (1, ok, Q(2**cost, 2**passed), 2**cost,
                          Q(1, 2**fp * 3**miss), ok * 2**cost * 3**z,
                          ok * miss, ok * z)
                for j, value in enumerate(values):
                    sums[j] += w * value
    mass, p, martingale, outside_mean, inverse, charge, misses, forced = [
        value / denom for value in sums
    ]
    assert count == 6**h
    assert mass == martingale == 1
    assert p == Q(sum(len(success(a)) for a in subsets(full)), 3**h)
    assert outside_mean <= 2**d
    assert inverse <= Q(17, 18)**h
    assert charge <= outside_mean
    assert misses <= forced
    assert p**2 <= charge * inverse <= 2**d * Q(17, 18)**h
    return count, d, p


def examples(h):
    words = list(range(1 << h))
    yield "zero", [(0,) for b in words]
    yield "constant", [(1,) for b in words]
    yield "signed", [(1, b.bit_count() - 2, (b * b) % 5 - 3) for b in words]
    yield "sparse", [(int(b == 0), int(bool(b & 1)), int((b & 6) == 6))
                     for b in words]
    yield "truncated", [((1, b % 3, (b >> 2) % 3) if b.bit_count() <= h // 2
                         else (0, 0, 0)) for b in words]
    yield "linear", [(1,) + tuple((b >> i) & 1 for i in range(h)) for b in words]


def main():
    assert 32 * 17**64 < 18**64
    assert Q(3, 4) + Q(1, 4) * max(Q(1, 3) + Q(2, 3) / 2,
                                     Q(2, 3) + Q(1, 3) / 3) == Q(17, 18)
    # Treating both errors as weight two would fail the required local bound.
    assert Q(3, 4) + Q(1, 4) * (Q(2, 3) + Q(1, 3) / 2) > Q(17, 18)
    print("Successful mask pairs and miss toggles", *mask_check())
    total = 0
    for h in range(1, 7):
        for name, columns in examples(h):
            count, d, p = check_space(h, columns)
            if name == "zero":
                assert p == 0
            if name == "constant":
                assert p == Q(2, 3)**h
            if name == "linear":
                assert p == 1
            total += count
            if h == 6:
                print(name, "dimension", d, "covered", p)
    print("Weighted outcomes checked", total)


if __name__ == "__main__":
    main()
