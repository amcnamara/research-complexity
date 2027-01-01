"""Exact finite checks for the stated masks, zero patterns and counting bounds."""
from itertools import combinations, permutations, product
from math import comb, factorial


def loss(j):
    return (j - 1) * (j - 2) // 2


def words(size):
    return list(product((0, 1), repeat=size))


def model():
    count = 0
    for k in range(6):
        for s, t, x, a in product(range(2), range(2), words(k), words(k)):
            j = sum(i * l for i, l in zip(x, a))
            price = -t + s*t + (t-s)*j - comb(j, 2)
            assert -price == loss(s+1-t+j) >= 0
            if (s, t) != (0, 1):
                assert -price == comb(j, 2) + (s == 1 and t == 0)*j
            count += 1
    print("Direct losses", count)


def check_masks(r, m, t, d):
    # Distinct positions in [0,3r). The unused positions are zero.
    pos = list(range(m))
    neg = list(range(m, 2*m))
    modes = list(range(2*m, 2*m+t))
    pin = 2*m+t
    extra = list(range(pin+1, pin+1+d))
    fill = list(range(2*r, 3*r))
    assert pin+d < 2*r
    def pad(items):
        assert len(items) <= r
        mask = set(items) | set(fill[:r-len(items)])
        assert len(mask) == r and mask <= set(range(3*r))
        return mask
    side = [pad([pin] + [i for i, b in zip(extra, S) if b]) for S in words(d)]
    test = [set(neg) | {i for i, b in zip(extra, Y) if b} for Y in words(d)]
    for s, a in enumerate(side):
        for y, w in enumerate(test):
            assert loss(len(a & w)) == loss((s & y).bit_count())
    arrays = product(permutations(range(m)), repeat=t)
    patterns = set()
    count = 0
    for orders in arrays:
        masks = [pad([pos[i], neg[j]] + [modes[l] for l, p in enumerate(orders)
                                        if p[i] > p[j]])
                 for i, j in combinations(range(m), 2)]
        assert all(len(w & a) == 1 for a in masks for w in test)
        zeros = set()
        for l, p in enumerate(orders):
            for x in words(m):
                w = {pin, modes[l]} | {pos[i] if v else neg[i] for i, v in enumerate(x)}
                assert all(len(w & a) == 1 for a in side)
                value = sum(loss(len(w & a)) for a in masks)
                misses = sum(x[i] and not x[j] and p[i] > p[j]
                             for i, j in product(range(m), repeat=2))
                assert value == misses
                if not value:
                    zeros.add((l, x))
                count += 1
        assert len(zeros) == (m + 1)*t
        patterns.add(frozenset(zeros))
    assert len(patterns) == factorial(m)**t
    print("Parameters", (r, m, t, d), "prefix columns checked", count,
          "patterns", len(patterns), "side losses", len(side)**2)


def charge():
    # Test inclusion-exclusion and replacement codes with an identity basis.
    count = 0
    for b in range(1, 9):
        for j in range(b+1):
            for h in range(b+1):
                alt = sum((-1)**i * comb(j, i) for i in range(h+1))
                if j <= h:
                    assert alt == int(j == 0)
                old = set(range(j))
                close = [set(x) for x in combinations(range(b), j)
                         if len(old.difference(x)) <= h]
                codes = {(frozenset(old-x), frozenset(x-old)) for x in close}
                assert len(close) == len(codes) <= sum(comb(b, i) for i in range(h+1))**2
                count += len(codes)
    print("Replacement codes", count)


if __name__ == "__main__":
    model()
    for fixture in [(4, 2, 2, 1), (6, 3, 3, 2), (8, 4, 2, 3), (10, 5, 1, 4)]:
        check_masks(*fixture)
    charge()
