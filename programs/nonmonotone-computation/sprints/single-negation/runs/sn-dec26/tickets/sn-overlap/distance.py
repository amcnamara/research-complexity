"""Exact tests for forbidden distances, the selected fiber, and parity."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, isqrt


def overlap(x, y):
    return sum(a == b for a, b in zip(x, y, strict=True))


def sign(x, y):
    return (-1)**(sum((a & b).bit_count() for a, b in zip(x, y, strict=True)) % 2)


def projection_check():
    cases = independent_pairs = excluded = 0
    for q, t in [(4, 2), (3, 3)]:
        # The projection identity holds for any alphabet, with t prime.
        m = 2*t - 1
        parts = list(combinations(range(m), t-1))
        words = list(product(range(q), repeat=m))
        projections = {x: {(s, tuple(x[i] for i in s)) for s in parts} for x in words}
        for x, y in product(words, repeat=2):
            agree = overlap(x, y)
            coef = len(projections[x] & projections[y])
            assert coef == comb(agree, t-1)
            assert coef % t == (x == y or m-agree == t)
            # Direct diagonal kernel by the displayed polynomial.
            u = 1
            for h in range(1, t):
                u = u*(m-agree-h) % t
            assert (u != 0) == (coef % t == 1)
            if m-agree == t:
                excluded += 1
            else:
                independent_pairs += 1
            cases += 1
    # A composite modulus need not validate the projection shortcut.
    assert comb(7, 3) % 4 != 1
    print("projection pairs, outside forbidden distance, at forbidden distance",
          cases, independent_pairs, excluded)


def covers():
    # All row subsets of all strings on two four-valued positions.
    q, t = 4, 2
    words = list(product(range(q), repeat=t))
    sign_masks = [sum(1 << j for j, y in enumerate(words) if sign(x, y) == -1) for x in words]
    mask = [sum(1 << j for j, y in enumerate(words) if not overlap(x, y)) for x in words]
    full = (1 << len(words))-1
    worst, largest, largest_masked = 0, 0, 0
    for rows in range(full+1):
        oddcols = maskedcols = full
        unmasked = signed = 0
        n = rows.bit_count()
        for i in range(len(words)):
            if not rows >> i & 1:
                continue
            oddcols &= sign_masks[i]
            maskedcols &= sign_masks[i] & mask[i]
            unmasked += n - 2*(rows & sign_masks[i]).bit_count()
            diff = rows & mask[i]
            signed += diff.bit_count() - 2*(diff & sign_masks[i]).bit_count()
        assert n * maskedcols.bit_count() <= n * oddcols.bit_count() <= q**t
        assert abs(unmasked) <= isqrt(q**t)*n
        assert abs(signed) <= (1+isqrt(q))**t*n
        worst = max(worst, abs(signed))
        largest = max(largest, n * oddcols.bit_count())
        largest_masked = max(largest_masked, n * maskedcols.bit_count())
    print("row subsets, largest odd area, largest masked area, max absolute masked sum",
          full+1, largest, largest_masked, worst)


def check_fiber(t, q, family):
    m = 2*t-1
    edges = 0
    histogram = Counter()
    for x, y in product(family, repeat=2):
        if m-overlap(x, y) != t:
            continue
        edges += 1
        fixed = tuple((i, a) for i, a in enumerate(x) if a == y[i])
        histogram[fixed] += 1
    a = sum(comb(m, j) * q**j for j in range(t))
    assert len(family)**2 <= a*(len(family)+edges)
    assert sum(histogram.values()) == edges
    assert len(histogram) <= comb(m, t)*q**(m-t)
    if not histogram:
        return 0, 0, 0
    fixed, pairs = histogram.most_common(1)[0]
    assert pairs * comb(m, t) * q**(m-t) >= edges
    same = dict(fixed)
    v = [tuple(b for i, b in enumerate(x) if i not in same)
         for x in family if all(x[i] == b for i, b in fixed)]
    signs = [sign(x, y) for x, y in product(v, repeat=2) if not overlap(x, y)]
    assert len(signs) == pairs
    # Check the full inclusion-exclusion expansion, with the sign at
    # common symbols retained, since it may vary with the fiber.
    total = 0
    for bits in range(1 << t):
        groups = defaultdict(list)
        for x in v:
            common = tuple(x[i] for i in range(t) if bits >> i & 1)
            remaining = tuple(x[i] for i in range(t) if not bits >> i & 1)
            groups[common].append(remaining)
        for z, rest in groups.items():
            raw = sum(sign(x, y) for x, y in product(rest, repeat=2))
            assert raw**2 <= q**(t-len(z)) * len(rest)**2
            total += (-1)**len(z) * sign(z, z) * raw
    assert total == sum(signs)
    return edges, pairs, signs.count(-1)


def fibers():
    binary = list(product(range(2), repeat=3))
    for bits in range(1 << len(binary)):
        small = [x for i, x in enumerate(binary) if bits >> i & 1]
        assert check_fiber(2, 2, small)[2] == 0
    # A large alphabet is needed. The proof does not claim odd pairs on
    # binary alphabets where two distinct symbols have product zero.
    print("binary families with no odd pairs", 1 << len(binary))
    for t, q in [(2, 4), (3, 4), (2, 8)]:
        words = list(product(range(q), repeat=2*t-1))
        # Condition on a global sum, giving dependent coordinates.
        subset = [w for w in words if sum(w) % 3 != 1]
        for f in (words, subset):
            triple = check_fiber(t, q, f)
            assert triple[2] > 0
            print("t,q,size,distance pairs,fiber pairs,odd", t, q, len(f), *triple)


if __name__ == "__main__":
    projection_check()
    covers()
    fibers()
