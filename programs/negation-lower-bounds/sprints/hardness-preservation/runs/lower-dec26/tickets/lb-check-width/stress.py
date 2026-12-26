"""Exact finite stress tests. These examples do not assert asymptotic hardness."""

from collections import Counter
from fractions import Fraction
from itertools import product


def weighted_mask(n, absent, present):
    return [absent**(n-z.bit_count()) * present**z.bit_count() for z in range(1 << n)]


def position_test():
    """Repeated occurrences are distinct even with identical columns."""
    n = 4
    cube = range(1 << n)
    checks = 0
    for r in range(1, n+1):
        den, num = (2*r)**2, (2*r-1)**2
        assert 2*num**r <= den**r <= 4*num**r
        masks = weighted_mask(n, num, den-num)
        # Three rows of weights 8, 7, 1. Allow all dependencies and ties.
        for x, y, z in product(cube, repeat=3):
            rows = [(x, 8), (y, 7), (z, 1)]
            hits = [sum(w for row, w in rows if row & j) for j in cube]
            for a in cube:
                far = [row for row, _ in rows if (row & ~a).bit_count() >= r]
                if sum(w for row, w in rows if row in far) < 15:
                    continue
                permitted = [j for j in cube if not j & a]
                total = sum(masks[j] for j in permitted)
                assert total == num**a.bit_count() * den**(n-a.bit_count())
                for row in far:
                    assert 2*sum(masks[j] for j in permitted if j & row) >= total
                good = sum(masks[j] for j in permitted if hits[j] >= 4)
                assert 24*good >= 7*total
                checks += 1
    # A single wire appears r times. Sharing one sampling coin would fail.
    r = 32
    omit = Fraction((2*r-1)**2, (2*r)**2)
    assert 1-omit < Fraction(1, 2) <= 1-omit**r
    print("Admissible mask tests", checks, "tied positions", r)


def seed_test():
    """Keep all coefficient choices, including small images, in the law."""
    stats = []
    for m, k, c in ((5, 3, 2), (7, 4, 3), (7, 6, 4), (11, 5, 3), (13, 6, 3)):
        freq = Counter()
        for coeff in product(range(m), repeat=c):
            image = {sum(a * x**i for i, a in enumerate(coeff)) % m for x in range(1, k+1)}
            freq[sum(1 << t for t in image)] += 1
        total = m**c
        assert sum(freq.values()) == total
        hits = Counter()
        for y, count in freq.items():
            a = y
            while a:
                hits[a] += count
                a = (a-1) & y
        for a, mass in hits.items():
            j = a.bit_count()
            if j <= c:
                assert mass * m**j <= total * k**j
        rejected = sum(count for y, count in freq.items() if 2*y.bit_count() < k)
        assert 0 < rejected*m <= (k-1)*total
        good = [y for y in freq if 2*y.bit_count() >= k]
        # Two independent masks of density 1/8 have union density 15/64.
        words = weighted_mask(m, 49, 15)
        ok = sum(words[x] for x in range(1 << m) if any(x & y == y for y in good))
        assert Fraction(ok, 64**m) <= total * Fraction(1, 4)**((k+1)//2)
        stats.append((m, rejected, total))
    print("Prime, rejected draws, total draws", stats)


def promotion_test():
    """Visit every legal ordered promotion path for biased masks on 3 bits."""
    n = 3
    cube = range(1 << n)
    up = [sum(1 << x for x in cube if a & x == a) for a in cube]
    stats = Counter()

    def bit(g, x):
        return (g >> x) & 1

    for den in (3, 4, 8):
        density = Fraction(1, den)
        masses = weighted_mask(n, den-1, 1)
        total = den**n
        # Nonasymptotic triggers large enough for repeated promotions.
        for tol in sorted({Fraction(1, 3), Fraction(2, 3), 1-density}):
            def paths(g):
                terminal = True
                for a in cube:
                    if a.bit_count() > 2 or bit(g, a):
                        continue
                    lost = sum(masses[x] for x in cube if not bit(g, x | a))
                    if lost <= tol * total:
                        terminal = False
                        for tail in paths(g | up[a]):
                            yield [(g, a)] + tail
                if terminal:
                    yield []

            for truth in range(1 << len(cube)):
                if any(bit(truth, x) and truth & up[x] != up[x] for x in cube):
                    continue
                for path in paths(truth):
                    if not path:
                        continue
                    stats["paths"] += 1
                    stats["multiple"] += len(path) > 1

                    def first(x):
                        return next((i for i, (_, a) in enumerate(path) if a & x == a), None)

                    err = joint = 0
                    for x, y in product(cube, repeat=2):
                        union = x | y
                        i = first(union)
                        if i is None or bit(truth, union):
                            continue
                        mass = masses[x]*masses[y]
                        err += mass
                        before, a = path[i]
                        if a & x == a:
                            joint += mass
                            assert i == first(x)
                            assert not bit(before, y | a)
                        elif first(x) is not None:
                            stats["different first"] += 1
                    assert err <= (2-density)**2 * joint
                    assert joint <= tol * total**2
    assert min(stats[k] for k in ("paths", "multiple", "different first")) > 0
    print("Biased promotions", dict(stats))


def width_test():
    """Arbitrary middle layers, including ties, repeated wires and constants."""
    stats = Counter()
    for arity in range(1, 5):
        cube = range(1 << arity)
        # Enumerate increasing gates via their truth tables, including constants.
        for truth in range(1 << len(cube)):
            if any(truth >> x & 1 and any(not (truth >> (x | (1 << i)) & 1)
                                         for i in range(arity)) for x in cube):
                continue
            yes = [x for x in cube if truth >> x & 1]
            no = [x for x in cube if not truth >> x & 1]
            if not yes or not no:
                continue
            lo = min(map(int.bit_count, yes))
            hi = max(map(int.bit_count, no))
            for base in no:
                # Test both a negative threshold and the largest admissible one.
                for a in {-1, lo}:
                    d = max(0, hi-a)
                    t = max(0, a-base.bit_count())
                    assert all((y & ~base).bit_count() >= t for y in yes if base & y == base)
                    assert all((x & ~base).bit_count() <= t+d for x in no if base & x == base)
                    stats["legal bases"] += 1
                    stats["width zero"] += d == 0
                    stats["negative a"] += a < 0
    print("Gate tests", dict(stats))


if __name__ == "__main__":
    position_test()
    seed_test()
    width_test()
    promotion_test()
