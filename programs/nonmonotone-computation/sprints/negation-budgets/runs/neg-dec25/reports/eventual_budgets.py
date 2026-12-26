"""Finite controls for merged cuts, decoding, and the all-length parameters."""
from itertools import product
from math import comb


def decode(even, odd, width):
    """One comparison per level, using one inverted answer for all nodes."""
    levels = width.bit_length()
    live = [True]
    for depth in range(levels):
        span = 1 << (levels - depth)
        thresholds = [(i * span + span // 2) for i in range(len(live))]
        take = any(on and j <= width and even[j] for on, j in zip(live, thresholds))
        live = [on and go for on in live for go in (not take, take)]
        assert sum(live) == 1
    return any(on and j <= width and odd[j] for j, on in enumerate(live))


def merged():
    count = 0
    for b, t in ((1, 3), (2, 4), (3, 4), (4, 3), (5, 3), (7, 2)):
        width = t * (b - 1)
        for scores in product(range(2 * b), repeat=t):
            ev = sum(z >= j for z in scores for j in range(2, 2 * b, 2))
            od = sum(z >= j for z in scores for j in range(1, 2 * b, 2))
            even = [ev >= j for j in range(width + 2)]
            odd = [even[j + 1] or (even[j] and od >= j + 1) for j in range(width + 1)]
            want = any(z % 2 for z in scores)
            assert ev == sum(z // 2 for z in scores)
            assert odd == [2 * ev + want >= 2 * j + 1 for j in range(width + 1)]
            assert decode(even, odd, width) == want
            count += 1
    return count


def schedules():
    count = 0
    for l in (128, 256, 1024, 4096, 16384):
        for n in (1 << l, (1 << (l + 1)) - 1):
            r = l.bit_length() - 1
            for p in (0, r, l // 2, l - 2 * r, l - r - 5):
                for d in (4, r, 31 * r, l):
                    k = 1 << p
                    t = 3 * (k - 1) + 1
                    b = min(1 << (d - 2), l**32, n // (t * l))
                    w = l // (2 * (4 * b - 1).bit_length())
                    if w == 0:
                        continue  # the theorem has an eventual onset
                    m = b * w - 1
                    assert t * m <= n
                    assert t * (b - 1) + 1 <= 1 << (p + d)
                    assert (4 * b) ** (2 * w) <= n
                    count += 1
    return count


if __name__ == "__main__":
    print("merged score tuples", merged())
    print("positive-width schedules", schedules())
    for b in range(2, 81):
        for w in range(1, 41):
            assert sum(comb(b * w - 1, j) for j in range(w)) <= (4 * b)**w
    print("binomial checks", 79 * 40)
