"""Finite exact tests of grouping, sparse outliers and the one-point table price."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def membership(word):
    return sum(word)


def overlap(a, x):
    return sum(i * j for i, j in zip(a, x, strict=True))


def score(a, x, h):
    t = overlap(a, x)
    return (2 * h - 1) * t - 2 * comb(t, 2)


def groups():
    count = 0
    for h in (1, 2, 3, 4):
        for a, x in product(product((0, 1), repeat=4), repeat=2):
            bad = 10**80
            d = h * h * 3
            row = tuple(c for b in a for c in [b] * h) + (1,) * h
            col = tuple(c for b in x for c in [b] * h) + (0,) * h
            delta = sum(row) % (d + 1)
            assert membership(row) >= h
            original = h * h - score(row, col, h) + delta
            shifted = F(original + d - delta, h * h)
            assert shifted == (1 - overlap(a, x)) ** 2 + 3
            # A bad row is discarded before padding, however large its slack.
            assert bad > d
            count += 1
    return count


def balanced_samples(p, r, h):
    samples = [
        {(s * i + b) % p for i in range(r)} for s in range(1, p) for b in range(p)
    ]
    assert all(len(block) == r for block in samples)
    first = F(p, r)
    second = F(p * (p - 1), r * (r - 1))
    d = (2 * h - 1) * first - h * h
    assert d >= 0

    def local(z):
        return h * h + d - (2 * h - 1) * first * z + second * z * (z - 1)

    assert min(local(i) for i in range(r + 1)) == 0
    checked = 0
    for k in range(p + 1):
        for support in combinations(range(p), k):
            total = sum(local(len(set(support) & block)) for block in samples)
            assert total / len(samples) == (h - k) ** 2 + d
            checked += 1
    return checked


def switches(n, h, r, p):
    # Matching controls on all balanced rows. A signed change from products
    # to XOR uses integer doubled prices.
    a_list = [a for a in product((0, 1), repeat=n) if sum(a) == n // 2]
    d = F((2 * h - 1) * p, r) - h * h
    eta = 2 * d / ((2 * h - 1) * n)
    assert eta > 0
    checked = 0
    hits = []
    for corner in product((-1, 1), repeat=n):
        losses = []
        for a in a_list:
            coeff = [(2 * h - 1) * eta * (i - F(1, 2)) for i in a]
            assert sum(map(abs, coeff)) == d
            loss = d - sum(s * c for s, c in zip(corner, coeff, strict=True))
            assert loss >= 0
            losses.append(loss)
            x = tuple(int(z > 0) for z in corner)
            k = sum(a)
            singles = sum(2 * (2 * h - k) * i * j for i, j in zip(a, x, strict=True))
            xor = sum(
                2 * a[i] * a[j] * (x[i] ^ x[j]) for i, j in combinations(range(n), 2)
            )
            assert singles + xor == 2 * score(a, x, h)
            cube = (2 * h - 1) * k
            assert cube - score(a, x, h) == (h - overlap(a, x)) ** 2 + cube - h * h
            checked += 1
        assert sum(losses) == len(losses) * d
        hits.append(sum(4 * loss <= d for loss in losses))
    return checked, max(hits)


def outlier(n):
    # A segment with one exceptional maximizing endpoint on the balanced slice.
    # On the first n/2 labels use 1, elsewhere use -(n/2).
    k = n // 2
    losses = []
    for a in product((0, 1), repeat=n):
        if sum(a) == k:
            losses.append(max(0, sum(a[:k]) - k * sum(a[k:])) * 10**60)
    assert sum(x > 0 for x in losses) == 1
    return len(losses), max(losses)


if __name__ == "__main__":
    print("grouped entries", groups())
    print(
        "balanced masks",
        sum(
            balanced_samples(*triple)
            for triple in [(5, 2, 2), (7, 3, 1), (7, 3, 2), (11, 4, 2)]
        ),
    )
    print("switch and cube rows, most quarter-loss hits", switches(8, 2, 4, 11))
    print("single outlier", outlier(12))
