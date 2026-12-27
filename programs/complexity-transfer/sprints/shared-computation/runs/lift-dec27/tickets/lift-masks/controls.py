"""Small exact checks of decoded images and weighted rectangle masses.

Use explicit images, independently of the one-coordinate induction.
Bits are numbered from the least significant position.
"""
from fractions import Fraction
from functools import lru_cache
from math import comb


def words(n):
    return range(1 << n)


def support(xs):
    return sum(1 << x for x in set(xs))


def members(bitmap, n):
    return [x for x in words(n) if bitmap >> x & 1]


def image(rows, mask, orientation):
    return support(orientation ^ (x & ~mask) for x in rows)


@lru_cache(maxsize=None)
def faces(n):
    return sorted(
        (pins.bit_count(), support(x for x in words(n) if x & pins == values))
        for pins in words(n)
        for values in words(n)
        if values & ~pins == 0
    )


def minimum(n, target):
    return next(k for k, face in faces(n) if not face & ~target)


def audit(n):
    """All row families and all nonempty allowed image sets through n=3.

    A given row family and image constraint admit a unique maximal column
    family. It suffices to test that family by monotonicity in the columns.
    """
    size = 1 << n
    families = range(1, 1 << size)
    qs = {(1, 10), (1, 4), (1, 3), (1, 2), (2, 3), (3, 4), (9, 10)}
    qs.update((t, n) for t in range(1, n))
    weights = []
    for num, den in sorted(qs):
        # Multiplying both sides by 4^n den^(3n) clears all denominators.
        sigma = den**2 - num**2
        coeff = [(num * sigma)**t * ((den - num) * den**2)**(n-t)
                 for t in range(n+1)]
        limit = [4**n * sigma**k * den**(3*n - 2*k) for k in range(n+1)]
        weights.append((coeff, limit))
    codes = {target: minimum(n, target) for target in families}
    best = [[0] * (n+1) for _ in range(n+1)]
    full = [[0] * (n+1) for _ in range(n+1)]
    tested = 0
    for bitmap in families:
        rows = members(bitmap, n)
        outputs = [(m.bit_count(), image(rows, m, b)) for m in words(n) for b in words(n)]
        for target, k in codes.items():
            counts = [0] * (n+1)
            unions = [0] * (n+1)
            for t, bits in outputs:
                if not bits & ~target:
                    counts[t] += 1
                    unions[t] |= bits
            for coeff, limit in weights:
                assert len(rows)*sum(c*w for c, w in zip(counts, coeff)) <= limit[k]
            tested += 1
            for t, bits in enumerate(unions):
                if not bits:
                    continue
                d = codes[bits]
                assert d >= k
                pairs = counts[t]*len(rows)
                best[t][d] = max(best[t][d], pairs)
                if len(rows) == size:
                    full[t][d] = max(full[t][d], pairs)
                    assert d <= t
                if 0 < t < n:
                    sigma = n*n - t*t
                    scale = 4**n * comb(n, t)
                    assert pairs*sigma**t*n**(2*d) <= (n+1)*scale*sigma**d*n**(2*t)
    assert tested == (2**size-1)**2
    print(f"n={n}: {tested} pairs of row and target families, {len(qs)} weights")
    for parity in (0, 1):
        target = support(z for z in words(n) if z.bit_count() % 2 == parity)
        assert codes[target] == n
        peak = 0
        for bitmap in families:
            rows = members(bitmap, n)
            good = sum(not image(rows, m, b) & ~target for m in words(n) for b in words(n))
            peak = max(peak, len(rows)*good)
        assert peak * 2**(n+1) == 8**n
    print(f"  Largest single parity rectangle has {peak} pairs out of {8**n}")
    for t in range(n+1):
        print(f"  t={t} maxima by k", " ".join(
            str(Fraction(count, 4**n * comb(n, t))) for count in best[t]))
        assert best[t][0] == 4**n * comb(n, t)
        assert full[t][t] > 0


def controls():
    for n in range(1, 7):
        rows = [x for x in words(n) if x.bit_count() % 2 == 0]
        z = 0
        for b in rows:
            z |= image(rows, 0, b)
        assert z == support(rows)
        assert minimum(n, z) == n
        assert 4*len(rows)**2 == 4**n
    print("Mixed parity: mass 1/4 and codimension n through n=6")
    for n, t in ((4, 1), (5, 2), (6, 2)):
        rows = [x for x in words(n) if x.bit_count() <= n//2]
        z = 0
        count = 0
        for m in words(n):
            if m.bit_count() == t:
                for b in words(n):
                    col = image(rows, m, b)
                    assert minimum(n, col) == n - n//2
                    z |= col
                    count += 1
        assert z == support(words(n)) and minimum(n, z) == 0
        print(f"Ball n={n} t={t}: {count} columns, k={n-n//2} singly, k=0 jointly")
    for n in range(2, 41):
        for t in range(1, n):
            p = [comb(n, j)*t**j*(n-t)**(n-j) for j in range(n+1)]
            assert max(p) == p[t] and (n+1)*p[t] >= sum(p) == n**n
    print("Binomial modes: all 780 interior layers through n=40")


if __name__ == "__main__":
    for length in range(1, 4):
        audit(length)
    controls()
