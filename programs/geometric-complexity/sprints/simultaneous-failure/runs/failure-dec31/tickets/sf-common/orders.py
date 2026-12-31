"""Exact finite checks for the estimates in orders.md, using no lift assumptions."""
from itertools import product
from fractions import Fraction as F
from collections import Counter


def prefix():
    # p=t=2. Each pair (label, word) gets one of three scores.
    # Conditional sums are scaled by 2 throughout.
    forms = []
    for a, b in product(range(4), repeat=2):
        for h in (1, 0):
            match, opp = [], []
            for j, x in enumerate((a, b)):
                base = 4*j + ((x >> h) << h)
                match += list(range(base, base + 2**h)) * (2 >> h)
                alt = base ^ (1 << h)
                opp += list(range(alt, alt + 2**h)) * (2 >> h)
            forms.append((match, opp))
    checks = 0
    leaders = Counter()
    for w in product(range(3), repeat=8):
        for j in range(0, len(forms), 2):
            best = 0
            for match, opp in forms[j:j+2]:
                M, O = Counter(w[i] for i in match), Counter(w[i] for i in opp)
                cuts = [sum(O[k] - 48*M[k] for k in range(l, 3)) for l in range(4)]
                best = max(best, *cuts)
                for low, mid, high in ((0, 2, 5), (1, 1, 3), (3, 4, 4), (0, 0, 0)):
                    v = (low, mid, high)
                    contrast = sum(v[k] * (O[k] - 48*M[k]) for k in range(3))
                    assert contrast == low*cuts[0]+(mid-low)*cuts[1]+(high-mid)*cuts[2]
                    assert contrast <= 5 * best
                    checks += 1
            leaders[best] += 1
    assert min(leaders) == 0 and max(leaders) == 4
    print("monotone comparisons", checks, "maximal contrasts times two", sorted(leaders.items()))


def cylinders():
    # p=2, t=3. Exhaust every terminal set of word hits on both labels.
    # For both signs and the count threshold one, compare the
    # sum of 2^(+/- N) on the first crossings with its terminal budget.
    count = 0
    for A, B in product(range(256), repeat=2):
        counts = [((A >> i) & 1) + ((B >> j) & 1) for i, j in product(range(8), repeat=2)]
        for sign in (1, -1):
            full = [1 << (2 + sign*v) for v in counts]
            if sign == 1:
                assert sum(full) == 4 * (8 + A.bit_count()) * (8 + B.bit_count())
            else:
                assert sum(full) == (16 - A.bit_count()) * (16 - B.bit_count())
            seen = set()
            val = 0
            for k in (3, 2, 1, 0):
                for i, j in product(range(0, 8, 1 << k), repeat=2):
                    if 8*i+j in seen:
                        continue
                    cells = [8*(i+r)+j+s for r,s in product(range(1 << k), repeat=2)]
                    if sign * (sum(counts[l] for l in cells) - len(cells)) >= 0:
                        assert not seen.intersection(cells)
                        seen.update(cells)
                        val += sum(full[l] for l in cells)
            assert len(seen) * (1 << (2+sign)) <= val <= sum(full)
            count += 1
    print("first-crossing tests", count)


def activated():
    # Pointwise checks only. Integer readings use eighths of a unit.
    count = 0
    for a in range(9):
        for b, d, e in product(range(13), repeat=3):
            old, new = (b, d, e), (a, 0, a//2)
            delta = [v-u for u, v in zip(old, new)]
            assert a <= min(8, max(old)-min(old)) + min(8, max(delta)-min(delta))
            count += 1
    # Check genuine bit losses at consecutive substeps including all suffixes.
    words = list(product(range(2), repeat=4))
    mixed = 0
    for sigma, k in product(range(2), range(4)):
        loss = {y: sum((1-sigma-sigma)*(y[l]-sigma) * 3**(k-l)
                       for l in range(k+1)) for y in words}
        assert min(loss.values()) == 0
        for y in words:
            if all(y[l] == sigma for l in range(k)):
                assert loss[y] == int(y[k] != sigma)
        for gap in (F(0), F(3, 7), F(5**8)):
            reference = {y: value + gap for y, value in loss.items()}
            for x, y in product(words, repeat=2):
                assert loss[x]-reference[x] == loss[y]-reference[y]
                mixed += 1
    print("capped oscillations", count, "mixed differences", mixed)


if __name__ == "__main__":
    prefix()
    cylinders()
    activated()
