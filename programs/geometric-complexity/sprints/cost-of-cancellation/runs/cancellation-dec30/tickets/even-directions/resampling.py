"""Exact tests for (28), on the geometry used by permissions.py."""

from random import Random

from permissions import D, K, L, N, bitmap


def check():
    masks = [bitmap(mat) for mat in D]
    pivots = [x & -x for x in masks]
    outside = next(1 << i for i in range(N) if not sum(masks) >> i & 1)
    rng = Random(197)
    groups = []
    for i in range(12):
        raw = rng.getrandbits(N)
        for j in range(1, 12):
            if (raw & (masks[0] ^ masks[j])).bit_count() % 2:
                raw ^= pivots[j]
        groups.append((raw, raw ^ pivots[i]))
    # Every identity is linear in the difference, so the same output
    # differences apply to every base. Check nonzero bases explicitly.
    count = 0
    for base in (0, outside, rng.getrandbits(N), rng.getrandbits(N)):
        left = [(base & f).bit_count() % 2 for f, _ in groups]
        right = [(base & f).bit_count() % 2 for _, f in groups]
        for word in range(4096):
            if word.bit_count() % 2:
                continue
            y = base ^ sum(x for j, x in enumerate(masks) if word >> j & 1)
            for i, (bad, good) in enumerate(groups):
                assert (bad & y).bit_count() % 2 == left[i]
                assert (good & y).bit_count() % 2 == right[i] ^ ((word >> i) & 1)
            count += 1
    assert 2**34 * 4**112 < 5**112
    for w in range(48, 10001):
        r = (8*N+w-1)//w
        assert L*K + (w//12)*r >= N
    print(f"{count} tests on 12 pairs of outputs, 9953 rounding checks")


if __name__ == "__main__":
    check()
