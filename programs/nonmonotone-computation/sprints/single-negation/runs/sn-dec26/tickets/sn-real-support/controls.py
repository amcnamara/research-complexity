"""Structural checks for controls (14)–(18), with exact integer counts."""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def success(n):
    return Fraction(1, 2) + Fraction(n*n//4, n*(n-1))


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def control(r):
    n = 8*r
    half = 4*r
    floor = comb(half-2, r-2) * comb(half-2, r-1)
    assert floor >= 2**(r-2)
    least = []
    for first in range(3):
        second = 2-first
        # Number of critical words at one pair in this orbit.
        lo = choose(half-first, 3*r) * choose(half-second, r-1)
        hi = choose(half-first, r-first) * choose(half-second, 3*r-second)
        assert min(lo, hi) >= floor
        least.append(min(lo, hi))
    for size in range(n+1):
        hazards = comb(size, 2) + comb(n-size, 2)
        assert hazards >= 2*comb(n, 2)*(1-success(n))
    return floor, min(least)


def bits(word, half):
    a = (word & ((1 << half)-1)).bit_count() >= half//2
    b = (word >> half).bit_count() >= half//2
    k, l = word.bit_count() >= half+1, word.bit_count() >= half-1
    base = k or (a and b)
    guard = k or (b and l)
    top = base or ((a or b) and l)
    answer = base or (top and not guard)
    assert answer == (base or (a and l))
    return base, top, guard, answer


def replay(r):
    n, half = 8*r, 4*r
    left = set(range(half))
    right = set(range(half, n))
    count = 0
    for e in combinations(range(n), 2):
        for high in (False, True):
            chosen = set(e) if high else set()
            for group, target in [(left, r if high else 3*r),
                                  (right, 3*r if high else r-1)]:
                chosen.update(sorted(group - set(e))[:target-len(group & chosen)])
            word = sum(1 << i for i in chosen)
            assert bits(word, half) == (False, True, high, not high)
            for i in range(n):
                if (i in chosen) != high:
                    assert bits(word ^ (1 << i), half)[3] == high
            for orientation in product((False, True), repeat=2):
                image = word
                for i, use_d in zip(e, orientation):
                    mask = 1 << i
                    signal = (bits(word & ~mask, half)[1] if use_d
                              else bits(word | mask, half)[0])
                    image = image & ~mask if signal else image | mask
                assert (bits(image, half)[2] != high) == all(s == high for s in orientation)
                count += 1
    return count


if __name__ == "__main__":
    for r in range(3, 65):
        lower, actual = control(r)
        if r in (3, 4, 8):
            print("N, guaranteed words, smallest family", 8*r, lower, actual)
    print("orientation tests", sum(replay(r) for r in (3, 4, 5, 6)))
