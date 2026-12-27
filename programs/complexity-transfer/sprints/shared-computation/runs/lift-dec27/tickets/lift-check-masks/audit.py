"""Finite independent checks for the two mask statements. Standard library only."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb


@cache
def free(n, z):
    """Maximum free dimension of a face inside a bitmap of words.
    A free first bit demands a common tail face in BOTH sections.
    """
    if z == 0:
        return -1000  # impossible, used only on dimensions at most eight
    if not n:
        return 0
    half = 1 << (n-1)
    a, b = z & ((1 << half)-1), z >> half
    return max(free(n-1, a), free(n-1, b), 1 + free(n-1, a & b))


def explicit(n, z):
    """Independent ternary description with one fixed outside pattern."""
    best = n
    for pattern in product((0, 1, None), repeat=n):
        if all(z >> word & 1 for word in range(1 << n)
               if all(t is None or (word >> i) & 1 == t for i, t in enumerate(pattern))):
            best = min(best, n-pattern.count(None))
    return best


def classify(items):
    """DP for all column subsets. Keep their count and largest additive weight
    separately at each exact decoded image. No maximal image assumption.
    """
    dp = {0: (1, 0)}
    for image, weight in items:
        after = dp.copy()
        for z, (count, best) in dp.items():
            key = z | image
            ways, largest = after.get(key, (0, 0))
            after[key] = ways + count, max(largest, best + weight)
        dp = after
    assert dp.pop(0) == (1, 0)
    return dp


def columns(n, rows):
    """Enumerate raw table entries u and v, then count equal positions."""
    ans = []
    for u, v in product(range(1 << n), repeat=2):
        equal = n - (u ^ v).bit_count()
        z = 0
        for x in rows:
            z |= 1 << ((u & ~x) | (v & x))
        ans.append((equal, z))
    return ans


def law(n, h):
    # Normalize the tilted distribution before enumeration. Conditional on
    # being constant or mixed, both orientations still have equal probability.
    q = F(2*h, 3*n)
    s, total = 1-q*q, (1-q**3)**n
    bias = q*s/(1-q**3)
    a, d = bias.numerator, bias.denominator
    costs = [a**t * (d-a)**(n-t) for t in range(n+1)]
    denom = (4*d)**n
    limits = [s**k/total*denom for k in range(n+1)]
    assert (total/s**h)**3 * s**h >= 1
    assert (h-q*n)*q*q == F(4*h**3, 27*n*n)
    return costs, limits


def exhaustive(n):
    w = 1 << n
    families = range(1, 1 << w)
    pin = {z: n-free(n, z) for z in families}
    assert all(pin[z] == explicit(n, z) for z in families)
    pricing = [law(n, h) for h in range(1, n+1)]
    layer_totals, full_totals = Counter(), Counter()
    peak = defaultdict(int)
    for bitmap in families:
        rows = [u for u in range(w) if bitmap >> u & 1]
        cols = columns(n, rows)
        for t in range(1, n):
            dp = classify((z, 1) for count, z in cols if count == t)
            den = w*w*comb(n, t)
            s = 1-F(t, n)**2
            for z, (count, largest) in dp.items():
                layer_totals[t] += count
                k = pin[z]
                pairs = largest*len(rows)
                peak[t, k] = max(peak[t, k], pairs)
                assert F(pairs, den) <= (n+1)*s**(k-t)
        for h, (costs, limits) in enumerate(pricing, 1):
            dp = classify((z, costs[t]) for t, z in cols)
            for z, (count, largest) in dp.items():
                full_totals[h] += count
                assert largest*len(rows) <= limits[pin[z]]
    for t in range(1, n):
        assert layer_totals[t] == len(families)*((1 << (w*comb(n, t)))-1)
        print("n, t, rectangle count, peaks by k:", n, t, layer_totals[t],
              [str(F(peak[t, k], w*w*comb(n, t))) for k in range(n+1)])
    for h in range(1, n+1):
        assert full_totals[h] == len(families)*((1 << (w*w))-1)
    print("n, full rectangle count at each tested h:", n, full_totals[1])
    return sum(layer_totals.values())


def product_faces():
    # Arbitrary nonempty decoded sets, no input representation assumed.
    count = 0
    for n, m in ((1, 1), (1, 3), (2, 2), (2, 3), (3, 3)):
        for u, v in product(range(1, 1 << (1 << n)), range(1, 1 << (1 << m))):
            z = sum(v << (i << m) for i in range(1 << n) if u >> i & 1)
            assert free(n+m, z) == free(n, u)+free(m, v)
            count += 1
    print("product pairs:", count)


def balls():
    # Split the output support between x off the mask and b. No single Bob
    # column needs to realize the maximum face for this rectangle.
    direct, priced = 0, 0
    for n in (2, 3, 4, 5, 24, 48, 96, 128):
        for t in sorted({1, n//2, 2*n//3, n-1}):
            radii = range(n+1) if n <= 5 else (0, n//16, n//8, n//2, n)
            for r, u in product(radii, repeat=2):
                d = min(n, min(n-t, r)+u)
                mass = F(sum(comb(n, i) for i in range(r+1)) *
                         sum(comb(n, i) for i in range(u+1)), 4**n)
                bound = (n+1)*(1-F(t, n)**2)**(n-d-t)
                assert mass <= bound
                priced += bound < 1
                if n <= 5:
                    w = range(1 << n)
                    image = {b ^ (x & ~mask) for mask in w if mask.bit_count() == t
                             for b in w if b.bit_count() <= u for x in w if x.bit_count() <= r}
                    assert image == {z for z in w if z.bit_count() <= d}
                    assert free(n, sum(1 << z for z in image)) == d
                    direct += 1
    assert priced > 0
    print("balls: direct images, bounds below one:", direct, priced)


def paired_masks():
    # Alice prescribes alternating parities within consecutive pairs.
    # Bob chooses whole pairs as constants. His permitted orientations
    # have parity equal to the sum of the unmasked pair parities.
    n, t = 8, 4
    def bitpair_mask(j):
        return 3 << (2*j)

    offsets = [j % 2 for j in range(n//2)]
    rows = [x for x in range(1 << n) if all(
        (x & bitpair_mask(j)).bit_count() % 2 == off for j, off in enumerate(offsets))]
    expected = {z for z in range(1 << n) if z.bit_count() % 2 == 0}
    patterns, pairs = set(), 0
    for mask in range(1 << n):
        if mask.bit_count() != t or any(
                (mask & bitpair_mask(j)).bit_count() == 1 for j in range(n//2)):
            continue
        need = sum(off for j, off in enumerate(offsets) if not mask & bitpair_mask(j)) % 2
        patterns.add(need)
        allowed = [b for b in range(1 << n) if b.bit_count() % 2 == need]
        assert {b ^ (x & ~mask) for x in rows for b in allowed} == expected
        pairs += len(rows)*len(allowed)
    assert patterns == {0, 1}
    assert free(n, sum(1 << z for z in expected)) == 0
    assert pairs == 2**(n//2)*comb(n//2, t//2)*2**(n-1)
    cases = priced = 0
    for n in range(4, 129, 2):
        for t in range(2, n, 2):
            mass = F(comb(n//2, t//2), (2**(n//2+1))*comb(n, t))
            bound = (n+1)*(1-F(t, n)**2)**(n-t)
            assert mass <= bound
            cases += 1
            priced += bound < 1
    assert priced > 0
    print("paired masks: direct pairs, formulas, bounds below one:", pairs, cases, priced)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    print("layer total:", sum(exhaustive(n) for n in (1, 2, 3)))
    product_faces()
    balls()
    paired_masks()
