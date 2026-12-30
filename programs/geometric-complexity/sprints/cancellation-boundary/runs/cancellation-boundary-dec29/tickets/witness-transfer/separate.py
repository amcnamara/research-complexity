"""Separate-side inputs, exposed product summands, and small additive lists."""
from itertools import combinations, product
from collections import Counter

from squares import BITS, LABELS, dot, path, report


def probe(side, x, y):
    # Columns control the two outer letters, rows the middle two.
    outer = 1, 0, 0, 0, y, side*y
    inner = x, 0, side, 0, 1-side, 0
    return outer, inner, inner, outer


def signed(letter):
    b, _, v, _, s, t = letter
    return 2*b-1, -1, 2*v-1, -1, 2*s-1, 0, 2*t-1


def block_tests():
    total = 0
    for side in BITS:
        sources = {}
        for x, y in product(BITS, repeat=2):
            letters = probe(side, x, y)
            old = list(path(side, letters))
            new = list(path(1-side, letters))
            assert all(q == r == 0 for q, _, r in old)
            assert [r for _, _, r in new] == [y, x ^ y, y, 0]
            sources[x, y] = Counter(enumerate(old))
            for l in letters:
                price = signed(l)
                best = dot(price, report(l))
                # A second copy of P as common summand.
                extra = report((*l[:4], 0, 0))
                support = dot(price, extra)
                for other in LABELS:
                    loss = best - dot(price, report(other))
                    qloss = support - dot(price, report((*other[:4], 0, 0)))
                    assert qloss >= 0
                    assert loss >= int((l[0], l[2], *l[4:]) !=
                                       (other[0], other[2], *other[4:]))
                    total += 1
        assert sources[0, 0] + sources[1, 1] == sources[1, 0] + sources[0, 1]
    print("gap and product-factor tests", total)


def test_code(n):
    words = tuple(product(BITS, repeat=n))
    first = {}
    for x, y, s in product(words, repeat=3):
        # A common column can supply at most one difference per row pair.
        # Choose zero in every differing position to test the code capacity.
        if any(a != b and c != 0 for a, b, c in zip(x, y, s, strict=True)):
            continue
        key = x, tuple(c if a == b else None for a, b, c in zip(x, y, s, strict=True))
        assert key not in first
        first[key] = x, y, s
    assert len(first) == 6**n
    return len(first)


def test_capacity(n):
    # Explicit exact scalar formulas on a common subset.
    if n == 1:
        a, b = [(0,), (-2,)], [(1,), (-1,)]
    else:
        a = [(0, 0), (-2, 0), (0, -2), (-2, 2)]
        b = [(1, 1), (-1, 1), (1, -1), (3, -1)]
    entries = tuple(product(range(2**n), repeat=2))
    good = [(x, y) for x, y in entries if all(
        a[x][i] + b[y][i] == (-1)**(((x ^ y) >> i) & 1) for i in range(n))]
    assert len(good) == (3 if n == 1 else 10)
    count = 0
    for subset in combinations(entries, len(good)+1):
        cells = set(subset)
        assert any((x ^ u) & (y ^ v) and (x, v) in cells and (u, y) in cells
                   for (x, y), (u, v) in combinations(subset, 2))
        count += 1
    print("pairs, exact sign-vector capacity, larger subsets excluded", n, len(good), count)


if __name__ == "__main__":
    block_tests()
    print("collision codes", [test_code(n) for n in range(1, 6)])
    for groups in (1, 2):
        test_capacity(groups)
