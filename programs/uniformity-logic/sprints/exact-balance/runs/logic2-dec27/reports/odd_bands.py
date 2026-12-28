"""Finite checks of gap counts on the odd grid. No machine simulation."""
from itertools import product


def check(counts, pop, M):
    W = len(counts) - 1
    assert counts[0] == 0 and counts[-1] == pop
    assert all(W * abs(x - y) <= M * pop for x, y in zip(counts, counts[1:]))
    gap = 0
    for m, value in enumerate(counts):
        if m % 2 and pop < 3 * value < 2 * pop:
            gap += 1
        # B=W/(6M), A=W-4B. Prefix count >= min(B, (m-A)_+/2)-1.
        bound = min(W, max(0, 3 * M * (m - W) + 2 * W))
        assert 6 * M * (gap + 1) >= bound
        # Add the geometric main term for the preceding bands.
        assert (12 * M - 4) * (W + bound) >= 6 * M * (W + m)
    return gap


def shifted(W, M, offsets, rule):
    # Each position is uniform under the same random shift.
    cnt = [0] * (W + 1)
    for u in range(W):
        z = [(u + x) % W for x in offsets]
        for m in range(W + 1):
            index = sum((v < m) << j for j, v in enumerate(z))
            cnt[m] += (rule >> index) & 1
    return cnt


def replay():
    # Every endpoint-preserving three-input rule, including nonmonotone ones.
    tests = 0
    for a, b in product(range(8), repeat=2):
        for rule in range(128, 256, 2):
            check(shifted(8, 3, (0, a, b), rule), 8, 3)
            tests += 1
    print("Rule and shift cases", tests)

    sharp = 0
    for M in (1, 2, 4, 8, 16):
        for W in (32, 64, 128, 256):
            counts = shifted(W, M, range(0, W, W // M), 1 << ((1 << M) - 1))
            assert counts == [max(0, W - M * (W - m)) for m in range(W + 1)]
            gap = check(counts, W, M)
            assert abs(6 * M * gap - W) <= 6 * M
            sharp += 1
    print("Equally spaced cases", sharp)


if __name__ == "__main__":
    replay()
