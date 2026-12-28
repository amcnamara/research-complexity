"""Exact checks of the paired draw and multiplicity argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def pair_law():
    cases = 0
    for q in (2, 4, 6, 8):
        h = q // 2
        for b in range(h + 1):
            counts = Counter()
            for left in permutations(range(h), b):
                for right in permutations(range(h, q), b):
                    for bits in product((0, 1), repeat=b):
                        word = sum(1 << (l if bit else r)
                                   for bit, l, r in zip(bits, left, right))
                        counts[word] += 1
            total = (factorial(h) // factorial(h-b))**2 * (1 << b)
            assert sum(counts.values()) == total
            assert len(counts) == comb(q, b)
            for x, count in counts.items():
                j = (x % (1 << h)).bit_count()
                split = comb(h, j) * comb(h, b-j)
                assert count * split * (1 << b) == total * comb(b, j)
                assert (q+1) * count * comb(q, b) >= total
                cases += 1
    return cases


def square():
    # All 4-block boxes in an eight-cell row. A wrap can link the two halves.
    q, w = 8, 2
    tests = tight = missed = 0
    for shift in range(w):
        blocks = [tuple((shift+i+j) % q for j in range(w))
                  for i in range(0, q, w)]
        seam = [b for b in blocks if min(b) < q//2 <= max(b)]
        seam_cost = w*len(seam)
        for perm in permutations(range(4, 8)):
            words = [(x | sum(1 << k for j, k in enumerate(perm)
                              if not x >> j & 1)) for x in range(16)]
            assert len({x >> 4 for x in words}) == 16
            lookups = []
            for (u, v) in blocks:
                vals = [(x >> u & 1) + 2*(x >> v & 1) for x in words]
                lookups.append([sum(1 << j for j, val in enumerate(vals) if a >> val & 1)
                                for a in range(16)])
            for sets in product(range(1, 16), repeat=4):
                hit = 65535
                for lookup, a in zip(lookups, sets):
                    hit &= lookup[a]
                base = prod(a.bit_count() for a in sets)
                cost = hit.bit_count()**2
                assert cost <= base << seam_cost
                tight += cost == base << seam_cost
                missed += cost > base
                tests += 1
    assert tight and missed
    return tests, tight, missed


def projections():
    # Check the largest m certified by rich, over every family on four bits.
    n = 4
    tests = many = 0
    for d in range(1, n+1):
        bound = sum(comb(n, j) for j in range(d))
        columns = []
        for where in combinations(range(n), d):
            mask = sum(1 << i for i in where)
            pats = [sum(1 << x for x in range(1 << n) if x & mask == t)
                    for t in range(1 << n) if t & mask == t]
            assert len(pats) == 1 << d
            columns.append(pats)
        for a in range(1 << (1 << n)):
            m = (a.bit_count()-1-bound) // len(columns)
            if m > 0:
                assert any(all((a & pat).bit_count() >= m for pat in pats)
                           for pats in columns)
                many += m > 1
                tests += 1
    assert many
    return tests, many


def margins():
    # Strict limiting margins; logarithmic overhead is handled in the proof.
    assert F(66, 2**28) < F(1, 1024)**2
    loss = F(1, 1024) + F(66, 4096)
    assert F(1, 32)+F(1, 256)+F(1, 1024) < F(1, 24)
    assert (F(1, 5)-loss)/2 - F(1, 24) - F(1, 512) > F(1, 24)
    assert F(4096, 24) > 132 and F(16384, 24) > 396
    return loss


if __name__ == "__main__":
    print("splits", pair_law())
    print("boxes, tight, failing without seams", square())
    print("projections, multiple representatives", projections())
    print("loss allowance", margins())
