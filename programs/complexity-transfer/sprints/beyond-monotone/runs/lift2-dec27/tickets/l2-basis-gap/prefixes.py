"""Endpoint, cost, and selection checks for price.md on small examples."""
from itertools import product
from math import comb

from replay import dim, parity, pick, sums, total


def exact_prefixes():
    # Enumerate row restrictions including zero/dependent rows. A first
    # dependence must contain the last row. Sample all possible completions
    # on the endpoint, factoring out bits outside it.
    checked = [0, 0]
    counts = {}
    for h in range(1, 5):
        for g in (1, 2):
            for p in range(1, h + 1):
                for top in (False, True):
                    width = h + (g if top else 0)
                    if p * width > 14:
                        continue
                    for rows in product(range(1 << width), repeat=p):
                        if dim(rows[:-1]) != p - 1 or (
                                (dim(rows) == p - 1) != top):
                            continue
                        if top:
                            col = [sum(((a >> j) & 1) << k
                                       for k, a in enumerate(rows))
                                   for j in range(width)]
                            assert 1 << (p - 1) not in sums(col)
                        # Extension counts are invariant under a change of
                        # basis. Retain one sample per dimension and width.
                        key = (h, p, width, dim(rows))
                        if key not in counts:
                            good = all_rows = 0
                            for extra in product(range(1 << width), repeat=h - p):
                                good += dim(rows + extra) == h - top
                                all_rows += 1
                            if top:
                                assert 4 * good >= 3 * all_rows
                            else:
                                assert 32 * good > 9 * all_rows
                            counts[key] = (good, all_rows)
                        checked[top] += 1
    print("prefix endpoints: independent, first failure, completions",
          *checked, len(counts))


def guards():
    # All four-column lists of 2-bit vectors spanning both coordinates.
    n = 4
    checked = 0
    for a in product(range(4), repeat=n):
        if dim(a) != 2:
            continue
        c = [w for w in range(16) if total(pick(a, w)) == 0]
        for x in range(16):
            weight = x.bit_count()
            span = sums(pick(a, x))
            r = len(span).bit_length() - 1
            dual = dim([w & ~x for w in c])
            assert dual == 2 - weight + r
            for g in range(1, n):
                for low in range(1, n - g + 1):
                    if not low <= weight <= low + g:
                        continue
                    for p in range(1, low + 1):
                        j = n - 2 - low + p + 1
                        free = p == low or 2 <= p + g
                        if not free:
                            assert j <= n - low - g
                        accept = free or dual < j
                        assert accept == (free or weight - r >= low - p)
                        assert not accept or r <= p + g
                        if min(r, low) == p:
                            assert accept
                        checked += 1
    # Higher dimensional rank counts including every nonconstant guard.
    nontrivial = vacuous = 0
    for n in range(2, 13):
        for g in range(1, n):
            for low in range(1, n - g + 1):
                for r in range(n + 1):
                    for x in range(max(low, r), low + g + 1):
                        for m in range(r, n - x + r + 1):
                            for p in range(1, low + 1):
                                free = p == low or m <= p + g
                                j = n - m - low + p + 1
                                dual = n - m - x + r
                                if not free:
                                    assert j <= n - low - g
                                    nontrivial += j > 0
                                    vacuous += j <= 0
                                accept = free or dual < j
                                assert accept == (free or x - r >= low - p)
                                assert not accept or max(1, r - g) <= p
                                if min(r, low) == p:
                                    assert accept
    print("guards: words and counts, positive indices, vacuous", checked,
          nontrivial, vacuous)


def modifications():
    true_count = false_count = 0
    # Nonzero target e_1. Test every subspace and list in three coordinates.
    spaces = {tuple(sorted(sums(v))) for v in product(range(8), repeat=3)}
    for w in spaces:
        r = len(w).bit_length() - 1

        def evaluation(form):
            return sum(parity(form & v) << k for k, v in enumerate(w))

        for p in range(1, r + 1):
            trials = success = 0
            for first in (1, 3, 5, 7):
                for tail in product((0, 2, 4, 6), repeat=p - 1):
                    trials += 1
                    rest = [evaluation(f) for f in tail]
                    if dim([evaluation(first), *rest]) < p:
                        continue
                    success += 1
                    bad = sum(dim([evaluation(first ^ u), *rest]) < p
                              for u in (0, 2, 4, 6))
                    if 1 in w:
                        true_count += 1
                        assert bad == 0
                    else:
                        false_count += 1
                        assert bad * (1 << r) == 4 * (1 << (p - 1))
            if 1 in w:
                assert success * 32 > trials * 9
    print("modifications: true and false independent lists",
          true_count, false_count)


def selection():
    checks = 0
    for n in range(2, 50):
        for g in range(1, n):
            width = g + 1
            pieces = (n + g) // width
            k = (pieces - 1).bit_length()
            assert k <= (n - 1).bit_length() - (width.bit_length() - 1)
            bottoms = [min(1 + j * width, n - g) for j in range(pieces)]
            for weight in range(n + 1):
                flags = [True]
                for level in range(k):
                    stride = 1 << (k - level - 1)
                    right = any(on and weight >= 1 + (2*j+1)*stride*width
                                for j, on in enumerate(flags))
                    flags = [flag and sign for flag in flags
                             for sign in (not right, right)]
                assert sum(flags) == 1
                index = flags.index(True)
                a = bottoms[index]
                b = n - g - a
                assert a <= max(weight, 1) <= a + g
                assert b <= n - max(weight, 1) <= b + g
                for i in range(1, n + 1):
                    assert (i > a) == any(flags[j] and t < i
                                           for j, t in enumerate(bottoms))
                    assert (i <= b) == any(flags[j] and t <= n - i - g
                                            for j, t in enumerate(bottoms))
                checks += 1
    print("selector: (n,g,weight) checks", checks)


def local():
    # A single block of three vectors containing its own dependence
    # plus two other blocks, with a zero column and duplicate allowed.
    blocks = [[1, 2, 3], [4, 4], [0, 5]]
    cases = 0
    for x in range(1 << 7):
        parts = [pick(block, x >> offset)
                 for block, offset in zip(blocks, (0, 3, 5))]
        score = sum(map(dim, parts))
        expanded = []
        for block, chosen in zip(blocks, parts):
            for j in block:
                in_span = j in sums(chosen)
                if in_span:
                    expanded.append(j)
                masks = [v for v in range(8) if parity(j & v)]
                unchanged = False
                for v in masks:
                    restriction = [a for a in chosen if not parity(v & a)]
                    if restriction == chosen:
                        unchanged = True
                    if in_span:
                        assert dim(restriction) < dim(chosen)
                assert unchanged != in_span
                cases += 1
        assert sums(expanded) == sums(sum(parts, []))
        assert dim(expanded) <= score
    print("block literal checks", cases)


def serial():
    # All producer vectors, including equal-weight incomparable pairs.
    # Test both possible continuation values. Every producer deletion
    # count follows from the total and the corresponding coordinate.
    cases = 0
    for k in range(1, 10):
        m = 2 * k - 1
        for word in range(1 << m):
            r = word.bit_count()
            assert all(((word & ~(1 << i)).bit_count() >= r)
                       == (not (word >> i & 1)) for i in range(m))
            for value in (0, 1):
                odds = [r >= j + 1 or (r >= j and bool(value))
                        for j in range(m + 1)]
                evens = [r >= j for j in range(1, m + 1)]
                cuts = odds[:1] + [x for pair in zip(evens, odds[1:]) for x in pair]
                assert cuts == [j <= 2 * r + value for j in range(1, 4 * k)]
            cases += 1
    for n in range(2, 10):
        for u in range(1, n):
            for x in range(1 << n):
                z = x.bit_count()
                first = z > u or (z == u and bool(x & 1))
                second = z > u or (x & ~1).bit_count() >= u
                assert first + second == (z >= u) + (z > u)
    print("producer words", cases)


def budget(n, g, scalar_price):
    w = (n + g) // (g + 1)
    k = (w - 1).bit_length()
    r = n * 16 * (8 * 2**(g + 1) + 2)
    d = 2**16 * (16*r - 1).bit_length()
    s = 4 * (n + 1)
    return (n*(n+1) + 4*(2**k-1) + 4*n + s*(s+1) + 1 +
            s*(r*(d*scalar_price + d*(d+1) + 4) + 2*(n+1)*w))


def prices():
    for lg in (32, 64, 128, 256):
        n = 1 << lg
        g = (lg - 1).bit_length()
        size = budget(n, g, n**5)
        N = 8*n*(4*n-1)
        unshared = sum(comb(N, i) for i in range(g + 1))
        print("log2 P, g, ceilings log2 transfer at B=P^5, cap, "
              "log2 subset count", lg, g, (size-1).bit_length(), 8*lg,
              (unshared-1).bit_length())
        if lg >= 64:
            assert size <= n**8


if __name__ == "__main__":
    exact_prefixes()
    guards()
    modifications()
    selection()
    local()
    serial()
    prices()
