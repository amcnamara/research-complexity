"""Finite tests of coordinate partitions, rounded volumes and padding costs."""
from collections import Counter
from itertools import product
from math import prod


def partition(width, used, cuts):
    lo = 0
    while lo < width:
        hi = lo + 1
        if lo not in used:
            while hi < width and hi not in used:
                hi += 1
        top = (1 << (hi - lo)) - 1
        keys = {top, *((c >> lo) & top for c in cuts)}
        assert len(keys) <= 9
        pieces = []
        start = 0
        for k in sorted(keys):
            if start < k:
                pieces.append(range(start, k))
            pieces.append(range(k, k + 1))
            start = k + 1
        assert start == top + 1 and len(pieces) <= 19
        yield lo, top, pieces
        lo = hi


def axis(limit, cuts, used):
    """Compare compressed digit classes with every valid cell coordinate."""
    width = limit.bit_length()
    parts = list(partition(width, used, cuts))
    assert len(parts) <= 2 * len(used) + 1
    visible = sum(1 << k for k in used)
    counts = Counter()
    features = {}
    for x in range(limit):
        key = tuple(next(piece for piece in pieces if (x >> lo) & top in piece)
                    for lo, top, pieces in parts)
        sig = (tuple(x >= c for c in cuts), x & visible, (x + 1) & visible)
        assert features.setdefault(key, sig) == sig
        counts[key] += 1

    # Decode by propagating carries and overriding comparisons at higher digits.
    for key in product(*(p[2] for p in parts)):
        ge = [True] * len(cuts)
        after = before = 0
        carry = 1
        for (lo, top, _), piece in zip(parts, key):
            d = piece.start
            for j, c in enumerate(cuts):
                e = (c >> lo) & top
                if d != e:
                    ge[j] = d > e
            if lo in used:
                assert top == 1 and len(piece) == 1
                before |= d << lo
                after |= (d ^ carry) << lo
            carry &= int(d == top)
        if ge[-1]:
            assert not counts[key]
            continue
        assert features[key] == (tuple(ge), before, after)
        assert counts[key] == prod(map(len, key))
        yield tuple(len(piece) for piece in key)


def score(sizes, step):
    return step * sum((t.bit_length() - 1) // step for t in sizes)


def check_axes():
    total = pairs = 0
    for w in (72, 108, 144, 252, 288):
        for side in (0, 1):
            limit = w if side else 2 * w
            cuts = ((0, 1, w - 1, w) if side else
                    (0, 1, w - 2, w - 1, w, w + 1, 2 * w - 1, 2 * w))
            for mask in range(1 << limit.bit_length()):
                used = {j for j in range(limit.bit_length()) if mask >> j & 1}
                for sizes in axis(limit, cuts, used):
                    total += 1
                    for step in (1, 2, 5):
                        value = score(sizes, step)
                        assert 1 << value <= prod(sizes) < 1 << (value + step * len(sizes))
                    if mask == 2:
                        for other in ((1,), (3, 7, 8), (13, 16)):
                            z = sizes + other
                            assert score(z, 3) == score(sizes, 3) + score(other, 3)
                            pairs += 1
    print("Axis classes and product checks", total, pairs)


def check_growth():
    checked = 0
    for step in range(1, 5):
        for dims in product((1, 2, 3, 7, 8, 15, 16, 17), repeat=3):
            for level in range(3):
                for q in range(1, 6):
                    weight = score(dims, step)
                    if prod(dims) >= (1 << (level*q + q + 3*step)):
                        assert weight >= (level + 1)*q
                        checked += 1
    assert checked
    print("Rounded growth cases", checked)


def check_prices():
    """Exact integer checks of large-print inequalities, without building the grid."""
    tested = 0
    for j, b, t in product((1, 2, 3, 7), (3, 4, 5), (10, 20, 40)):
        # t is a log length. Model a predicate cost of at most t^(b-1).
        g = t**(b-1) + 100*j
        n = t**(b-1)
        length = 1 << (128*t)
        h = j*length + 2
        r = h + (2*j + 1).bit_length()
        inputs = 2*r + 15
        index = (inputs + g + 1).bit_length()
        header = 2*(r + 6 + 2 + 1) + 3
        N = header + 2*inputs + 3 + g*(5 + 2*index) + 2*index
        slack = N.bit_length()**b
        assert N - slack <= 6*j*(length - n - 2)
        count = 4*g + 6
        cap = 48*j*(2*j + 1)
        step = (N + cap*count - 1) // (cap*count)
        q = N // (6*j + 3)
        assert (N-slack)//(6*j) >= q + 5*count + 1 + count*step
        assert inputs // step <= cap*count
        assert (j+1)*q > r + 9  # 6W = 432 times 2^r
        tested += 1
    print("Length and rounding budgets", tested)


if __name__ == "__main__":
    check_axes()
    check_growth()
    check_prices()
