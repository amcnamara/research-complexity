"""Checks for count rounding, mass splitting and block replacement."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod


def weight(x):
    return x.bit_count()


def subsets(n, k):
    for places in combinations(range(n), k):
        yield sum(1 << i for i in places)


def toggles():
    cases = 0
    for m in range(2, 10):
        law = Counter({0: 1})
        for step in range(1, 23):
            nxt = Counter()
            for x, count in law.items():
                for i in range(m):
                    nxt[x ^ (1 << i)] += count
            law = nxt
            peak = max(law.values())
            if step % 2 == 0:
                assert law[0] == peak
            for r in range(1, step//2 + 1):
                bound = prod(range(1, 2*r, 2)) * m**(step-r)
                assert peak <= bound
                cases += 1
    print("point probability comparisons", cases)


def profile(x, bins):
    return sum((weight(x & row) % 2) << i for i, row in enumerate(bins))


def rounded(x, bins, q):
    return sum(u + ((u ^ (q >> i)) & 1)
               for i, row in enumerate(bins) for u in [weight(x & row)])


def rounding():
    cases = 0
    for f in product(range(3), repeat=5):
        bins = [sum(1 << i for i, b in enumerate(f) if b == j) for j in range(3)]
        for q in range(8):
            vals = [rounded(x, bins, q) for x in range(32)]
            for x, v in enumerate(vals):
                assert v == weight(x) + weight(profile(x, bins) ^ q)
                assert all(v <= vals[x | (1 << i)] for i in range(5))
                cases += 1
    print("rounded values", cases)


def band():
    # A consists of the eight low bits. The last four are on the right.
    left = 255
    w, T, h = 2, 6, 1
    words = set(subsets(12, T)) | set(subsets(12, T-1))

    def g(x):
        return bool((x & (x >> 8) & 15) or weight(x & left) >= 5)

    law = Counter({x: 1 for x in words if g(x)})
    atom = 0b001100001111
    assert g(atom) and atom in words
    law[atom] += 2000

    def mass(xs):
        return sum(law[x] for x in xs)

    # Finite thresholds in unnormalized units, chosen to exercise both branches.
    theta, tau = 80, 120
    remaining = set(law)
    centers = []
    for c in range(256):
        near = {x for x in remaining if weight((x & left) ^ c) <= h}
        if mass(near) > theta:
            centers.append(c)
            remaining -= near
    assert centers and remaining
    assert all(mass(x for x in remaining if weight((x & left) ^ c) <= h)
               <= theta for c in range(256))
    need = {x for x in words if not g(x)}
    heavy = {x for x in words if any(weight((x & left) ^ c) <= h+w for c in centers)}
    uncovered = heavy.copy()
    for c, block in product(centers, subsets(8, 4)):
        for x in words:
            test = bool(x & block & ~c) or g((x & ~block) | (c & block))
            assert test or not g(x)
            if not test:
                need.discard(x)
            if not ((x ^ c) & block):
                assert test == g(x)
                uncovered.discard(x)
    assert not uncovered
    stats = Counter()
    exact = set()
    # These lists of bins only test the accounting, not asymptotic existence.
    choices = ((3, 12, 48, 64, 128), (17, 34, 68, 8, 128), (9, 18, 36, 64, 128))

    def descend(t, current, depth):
        stats['depth'] = max(stats['depth'], depth)
        if mass(current) <= tau:
            stats['leaves'] += 1
            stats['empty mass'] += mass(current) == 0
            exact.update(current)
            need.difference_update(current)
            return
        stats['splits'] += 1
        live = current & set(law)
        assert live <= remaining

        def close(bins):
            hist = Counter()
            for x in live:
                hist[profile(x, bins)] += law[x]
            return sum(u*v for a, u in hist.items() for b, v in hist.items()
                       if weight(a ^ b) <= 2*(w-1))

        bins = min(choices, key=close)
        bound = close(bins)
        seen = Counter()
        for q in range(1 << len(bins)):
            child = {x for x in current if rounded(x, bins, q) <= t}
            seen.update(child)
            assert mass(child)**2 <= bound
            assert mass(child) < mass(current)
            descend(t, child, depth+1)
        assert all(seen[x] for x in current if weight(x & left) == t)
        assert max(seen.values()) <= sum(comb(len(bins), i) for i in range(w))

    for t in range(9):
        current = {x for x in words if weight(x >> 8) <= T-t and weight(x & left) <= t
                   and all(2*weight(x & c) < t-w+1+weight(c)-h for c in centers)}
        assert all(t-w+1 <= weight(x & left) <= t for x in current)
        descend(t, current, 0)
    assert not need and exact | heavy == words
    assert stats['splits'] and stats['empty mass']
    print("band", len(words), "centers", len(centers), "near", len(heavy),
          "profile coverage", len(exact), dict(stats))


if __name__ == "__main__":
    toggles()
    rounding()
    band()
