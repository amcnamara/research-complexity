"""Exact Walsh tests on a small dependent cube and parameter checks."""

from math import comb


def transform(vec):
    """Unnormalized Walsh transform."""
    a = vec.copy()
    step = 1
    while step < len(a):
        for i in range(0, len(a), 2 * step):
            for j in range(i, i + step):
                a[j], a[j + step] = a[j] + a[j + step], a[j] - a[j + step]
        step *= 2
    return a


def controls():
    # A parity constraint on all 11 bits preserves ten-wise uniformity.
    # The multiplier tests the first four bits, one per position.
    r, w = 2, 4
    points = range(1 << (r + 2 * w + 1))
    size = len(points)
    values = [(-2) ** i.bit_count() for i in points]
    low = [a if i.bit_count() <= r + w else 0 for i, a in enumerate(values)]
    short = [a if i.bit_count() < r + w else 0 for i, a in enumerate(values)]
    full, kept, adverse = map(transform, [values, low, short])
    assert sum(kept[x] for x in points if x.bit_count() % 2 == 0) == size // 2
    examples = 0
    for mask in range(1 << w):
        for hits in range(1, w + 1):
            valid = [((x ^ mask) % (1 << w)).bit_count() >= hits for x in points]
            a, b, c = (
                transform([z[x] * valid[x] for x in points])
                for z in (full, kept, adverse)
            )
            assert all(a[i] == b[i] for i in points if i.bit_count() <= r)
            assert all(b[i] == 0 for i in points if i.bit_count() > r + 2 * w)
            assert any(a[i] != c[i] for i in points if i.bit_count() == r)
            assert (
                sum(kept[x] * valid[x] for x in points if x.bit_count() % 2 == 0) * 2
                == b[0]
            )
            examples += 1
    return examples


def parameters():
    cases = 0
    for r in range(5, 11):
        n = 2**r
        for s in (1, 2, n // 2, n):
            width = s * n
            for d in (s, s + 1, width // 2, width):
                assert d <= n**2 and 3 * d <= 3 * width
                assert 2 ** (3 * d) <= n**d
                assert 7 * d - 11 * (width + 1) <= -4 * width - 11
                assert 3 * d * 2 <= n**13
                assert 3 * comb(d, s) * (48 * n**6) ** s < 2 ** (s * n * r)
                cases += 1
    return cases


if __name__ == "__main__":
    print("threshold and cutoff examples", controls())
    print("parameter checks", parameters())
