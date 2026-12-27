"""Replay the block factorization as affine inequalities in the input and auxiliaries.

The coefficient checks include every even column and every real choice of the
auxiliary variables. Separate point checks use the odd lifts and fractional
adverse lifts. All arithmetic is integral after scaling by k / epsilon.
"""

from itertools import accumulate


def lengths(n, k):
    assert 1 <= k <= n - 2
    base, extra = divmod(n - 2, k)
    sizes = [base + int(j < extra) for j in range(k)]
    sizes[0] += 1
    sizes[-1] += 1
    return sizes


def parity(word):
    return word.bit_count() % 2


def pattern(word, start, stop):
    before = word & ((1 << start) - 1)
    block = (word >> start) & ((1 << (stop - start)) - 1)
    return block, parity(before), parity(before) ^ parity(block)


def coefficients(n, k, j, start, stop, label):
    """Constant and slopes of a local row form at unit shift, using block j."""
    word, before, after = label
    v = [0] * (n + k)
    v[0] = word.bit_count()
    for i in range(start, stop):
        v[1 + i] = 1 - 2 * ((word >> (i - start)) & 1)
    if j:
        v[0] += before
        v[n + j] = 1 - 2 * before
    else:
        assert before == 0
    if j + 1 < k:
        v[0] -= after
        v[n + j + 1] = 2 * after - 1
    else:
        assert after == 0
        v[0] -= 1
    return v


def dot(v, point):
    return sum(c * x for c, x in zip(v, point, strict=True))


def check(n, k):
    sizes = lengths(n, k)
    ends = list(accumulate(sizes, initial=0))
    assert ends[-1] == n
    intervals = list(zip(ends, ends[1:]))
    even = [y for y in range(1 << n) if parity(y) == 0]
    odd = [y ^ 1 for y in even]
    blocks = []
    for j, (start, stop) in enumerate(intervals):
        keys = {pattern(y, start, stop) for y in even}
        forms = {label: coefficients(n, k, j, start, stop, label) for label in keys}
        # In local coordinates each key rules out a different wrong-parity word.
        free = list(range(start + 1, stop + 1))
        if j:
            free.append(n + j)
        if j + 1 < k:
            free.append(n + j + 1)
        assert len(keys) == 1 << (len(free) - 1)
        for v in forms.values():
            assert set(free) == {i for i in range(1, n + k) if v[i]}
            assert all(abs(v[i]) == 1 for i in free)
            assert v[0] == sum(v[i] < 0 for i in free) - 1
        assert len({tuple(v) for v in forms.values()}) == len(keys)
        blocks.append(forms)
    width = sum(map(len, blocks))
    q, rem = divmod(n - 2, k)
    assert width == (k + rem) * 2 ** (q + 1)
    if k == n - 2:
        assert width == 4 * (n - 2)

    def point(x, scale, errors):
        result = [scale] + [scale * ((x >> i) & 1) for i in range(n)]
        for stop, delta in zip(ends[1:-1], errors, strict=True):
            p = parity(x & ((1 << stop) - 1))
            result.append(scale - delta if p else delta)
        return result

    # Rows are nonnegative at unit shift. Smaller shifts add a nonnegative constant.
    for x in odd:
        lift = point(x, 1, [0] * (k - 1))
        for forms in blocks:
            assert min(dot(v, lift) for v in forms.values()) >= 0
    for y in even:
        active = [forms[pattern(y, *interval)] for forms, interval in zip(
            blocks, intervals, strict=True
        )]
        target = [y.bit_count() - 1]
        target += [1 - 2 * ((y >> i) & 1) for i in range(n)] + [0] * (k - 1)
        assert list(map(sum, zip(*active, strict=True))) == target
        for denom in (1, 3, 2 ** (n * n)):
            scale = k * denom
            padding = scale - k
            lift = point(y, scale, [padding + j for j in range(1, k)])
            assert all(0 <= x <= scale for x in lift)
            for j, forms in enumerate(blocks):
                add = 0 if j else padding
                # At this real lift each active inequality misses by epsilon/k.
                assert dot(active[j], lift) + add == -1
                assert min(dot(v, lift) + add for v in forms.values()) == -1
    return width


if __name__ == "__main__":
    for n in range(3, 10):
        print(f"N={n}, widths at k=1..{n - 2}:",
              [check(n, k) for k in range(1, n - 1)])
