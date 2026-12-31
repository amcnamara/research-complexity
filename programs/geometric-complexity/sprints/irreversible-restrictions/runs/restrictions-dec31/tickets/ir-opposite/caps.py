"""Exhaust the local affine penalties, including ties and zero differences.

The input here is a list of differences and a threshold. No optimization
circuit is built or evaluated.
"""
from itertools import product


def check(d, t):
    n = len(d)
    pos = [max(h, 0) for h in d]
    neg = [u - h for u, h in zip(pos, d)]
    P = sum(pos) + sum(neg)
    U = sum(pos)
    s = U - t
    arrays = {}
    for word in product((0, 1), repeat=n):
        z = U - sum(h * x for h, x in zip(d, word))
        left = min(0, t)
        right = t + z - P + min(0, P - t)
        for x, u, v in zip(word, pos, neg):
            left += (1 - x) * min(u, max(0, t)) + x * min(v, max(0, t))
            right += x * min(u, max(0, P - t)) + (1 - x) * min(v, max(0, P - t))
        assert 0 <= z <= P
        assert min(left, right) == min(z, t)
        assert z > t or left == z
        assert z < t or right == t
        if t <= 0:
            assert left == right == t and U - left == s
        if t >= P:
            assert left == right == z
        arrays[word] = (left, right)
    # Check that the two actual lists are affine in the retained bits.
    for j in range(2):
        const = arrays[(0,) * n][j]
        slopes = [arrays[tuple(int(i == k) for k in range(n))][j] - const
                  for i in range(n)]
        for word, values in arrays.items():
            assert values[j] == const + sum(h * x for h, x in zip(slopes, word))
    return len(arrays)


def gap(n, scale):
    # Prices in the example multiplied by scale. At the chosen word the
    # A score is 2*scale per selected position. Moving one bit costs 2*scale.
    assert n >= 2 and scale >= 2
    P, t = n * scale, 1
    assert P - t >= scale
    for errors in range(n + 1):
        z = errors * scale
        right = t + z - P + min(0, P-t) + (n-errors) * min(scale, P-t)
        assert right == t
        assert -2 * scale * errors + z - right == -1 - scale * errors
        if errors:
            assert -2 * scale * errors < -1


if __name__ == "__main__":
    count = sum(check(d, t) for n in range(1, 5)
                for d in product(range(-2, 3), repeat=n)
                for t in range(-2, sum(map(abs, d)) + 3))
    for n in range(2, 20):
        for scale in (2, 17, 10 ** 40):
            gap(n, scale)
    print("word and cap checks", count)
    print("off-promise families", 18 * 3)
