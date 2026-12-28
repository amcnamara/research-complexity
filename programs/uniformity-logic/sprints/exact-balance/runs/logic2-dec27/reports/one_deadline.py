"""Arithmetic controls and finite sample spaces, with no machine simulation."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def check():
    comparisons = at_last = at_first_late = early_stop = 0
    spans = set()
    for r in list(range(257)) + [2**j+i for j in range(9, 29) for i in (-2, -1, 0, 1)]:
        R = r + 1
        m = r.bit_length()
        N = 1 << m
        assert R <= N < 2 * R
        for a in range(max(m-9, 0), m+10):
            H = 1 << a
            z = a - m
            spans.add(z)
            K = 1 << max(z, 0)
            times = {0, 1, H-1, H, H+1}
            for b in (1, R-1, R, R+1, N-1, N, N+1):
                times.update((b*K-1, b*K, b*K+1))
            for t in sorted(times):
                if t < 0:
                    continue
                if z < 0:
                    bill = t * (16*N//H)
                else:
                    u = (t+K-1)//K
                    assert (u == 0 and t == 0) or (u-1)*K < t <= u*K
                    bill = 8*R + 8*min(u, R) + 16*max(0, u-R)
                    assert bill == max(8*R+8*u, 16*u)
                    if t == H:
                        assert 8*R + 16*u > 16*N
                    early_stop += int(t % K != 0)
                assert (bill <= 16*N) == (t <= H)
                if t == H:
                    assert bill == 16*N and bill+1 > 16*N
                    at_last += 1
                at_first_late += int(t == H+1)
                comparisons += 1
    print("timings, last, first late, partial groups, exponents",
          comparisons, at_last, at_first_late, early_stop, sorted(spans))


def windows():
    pairs = seeds = 0
    for r in range(1, 6):
        for count in range(2, 7):
            mask = (1 << r) - 1
            for i, j in combinations(range(count), 2):
                # Histogram of the difference. The independent first r bits
                # then make each pair uniform on an entire diagonal.
                diff = Counter(((y >> i) ^ (y >> j)) & mask
                               for y in range(1 << (r+count-1)))
                assert len(diff) == 1 << r and set(diff.values()) == {1 << (count-1)}
                pairs += 1
                seeds += sum(diff.values())
    print("window pairs and difference seeds", pairs, seeds)


def interval(q, bits):
    last = max([0] + [i for i, bit in enumerate(bits, 1) if bit])
    return Fraction(max(0, last-1), q), Fraction(min(q, last+2), q)


def grids():
    tested = compatible = rejected = 0
    for q in range(2, 10):
        for bits in product(range(2), repeat=q-1):
            lo, hi = interval(q, bits)
            assert hi-lo <= Fraction(3, q)
            for x in range(4*q+1):
                tested += 1
                if any((x <= 4*(i-1) and bit) or (x >= 4*(i+1) and not bit)
                       for i, bit in enumerate(bits, 1)):
                    continue
                p = Fraction(x, 4*q)
                assert lo <= p <= hi
                compatible += 1
                for a in range(13):
                    # A deliberately untrusted later interval.
                    left, right = max(lo, Fraction(a, 13)), min(hi, Fraction(a+1, 13))
                    if left > right:
                        rejected += 1
                        left = lo
                    assert abs(p-left) <= Fraction(3, q)
    print("grids tested, promise-compatible, later conflicts", tested, compatible, rejected)


if __name__ == "__main__":
    check()
    windows()
    grids()
