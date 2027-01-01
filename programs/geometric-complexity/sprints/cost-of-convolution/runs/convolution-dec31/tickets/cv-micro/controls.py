"""Exact finite checks of displayed identities. All expected equality sets are specified."""

from itertools import combinations, permutations, product
from math import factorial


def words(n):
    return product((0, 1), repeat=n)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(u, v):
    a, b, c = u
    x, y, z = v
    return b * z - c * y, c * x - a * z, a * y - b * x


def switches():
    for a, b, c in words(3):
        penalty = a * b - 2 * (a + b) * c + 3 * c
        assert penalty >= 0 and (penalty == 0) == (c == a * b)
    selector_checks = 0
    for y, x, switch, count in product(words(3), words(4), (0, 1), range(4)):
        penalty = (sum(y) - switch - count) ** 2 + switch * count
        penalty += (1 - switch) * sum(x)
        expected = (switch == 0 and count == sum(y) and not any(x)) or (
            switch == 1 and sum(y) == 1 and count == 0
        )
        assert penalty >= 0 and (penalty == 0) == expected
        selector_checks += 1
    print("product bits", 8, "selector switches", selector_checks)

    checks = 0
    for a, b, counts, data in product(words(3), words(3), product(range(4), repeat=3),
                                       product(range(3), repeat=3)):
        penalty = (sum(a) - 1) ** 2 + (sum(b) - 1) ** 2
        penalty += sum(a[i] * b[j] for i in range(3) for j in range(i + 1))
        penalty += sum((data[i] - a[i] - counts[i]) ** 2 + (1 - b[i]) * counts[i]
                       for i in range(3))
        expected = sum(a) == sum(b) == 1 and a.index(1) < b.index(1)
        if expected:
            selector, payload = a.index(1), b.index(1)
            expected = all(
                (counts[i] == data[i] if i == payload
                 else counts[i] == 0 and data[i] == int(i == selector))
                for i in range(3)
            )
        assert penalty >= 0 and (penalty == 0) == expected
        checks += 1
    print("three-block count and flag patterns", checks)


def prefixes():
    checks = 0
    for n in range(2, 7):
        for order in permutations(range(n)):
            for x in words(n):
                k = sum(x)
                deficit = sum((2 * i + 1) * x[j] for i, j in enumerate(order)) - k * k
                assert deficit >= 0
                assert (deficit == 0) == all(x[j] == int(i < k) for i, j in enumerate(order))
                checks += 1
    print("prefix deficits", checks)

    # Four bits in each of three blocks. Two groups per block, two positions each.
    # The cross term orientation varies with the singleton, block and group.
    checks = 0
    for i, j in combinations(range(3), 2):
        for p, x in product(range(4), words(4)):
            blocks = [(0,) * 4 for _ in range(3)]
            blocks[i] = tuple(int(q == p) for q in range(4))
            blocks[j] = x
            score = sum(sum(v[l:l+2]) ** 2 for v in blocks for l in (0, 2)) - 1
            for a, b in combinations(range(3), 2):
                for label, l, v in product(range(4), range(2), range(2)):
                    slot = v ^ ((a + b + label + l) % 2)
                    score -= (2 * slot + 1) * blocks[a][label] * blocks[b][2 * l + v]
            expected = all(
                x[2*l + u] >= x[2*l + 1-u]
                for l in range(2) for u in [(i + j + p + l) % 2]
            )
            assert score <= 0 and (score == 0) == expected
            checks += 1
    print("overlapping grouped scores", checks)


def offsets():
    pairs = list(combinations(range(3), 2))
    counts = [0, 0, 0]
    for mask in words(3):
        if not any(mask):
            continue
        eta = mask + tuple(-2 * mask[i] * mask[j] for i, j in pairs)
        for offset in product((-1, 0, 1), repeat=6):
            height = 1 + dot(eta, offset)
            representative = -2 if height >= 0 else 2
            # The contribution from the common reading cancels.
            assert all(-height * representative >= -height * h for h in (-2, 0, 2))
            for x in words(3):
                parts = x + tuple(x[i] * x[j] for i, j in pairs)
                reading = tuple(a + b for a, b in zip(parts, offset, strict=True))
                assert dot(eta, reading) - height == -(1 - dot(mask, x)) ** 2
                counts[1 + (height > 0) - (height < 0)] += 1
    assert all(counts)
    print("offset increments by negative, zero, positive coefficient", *counts)


def pyramids():
    checks = 0
    for p in range(1, 9):
        for x in words(p):
            price = tuple(2 * z - 1 for z in x)
            for y in words(p):
                assert sum(x) - dot(price, y) == sum(a != b for a, b in zip(x, y, strict=True))
                checks += 1
    print("cube pyramid base deficits against apex height", checks)

    incidences = 0
    flags = 0
    for m in range(3, 7):
        seen = set()
        for order in permutations(range(1, m + 1)):
            u = tuple(2 * j - m - 1 for j in order)
            contact = []
            for subset in words(m):
                k = sum(subset)
                if k in (0, m):
                    continue
                # A centered subset ray for the polar face, denominators cleared.
                v = tuple(m * z - k for z in subset)
                right = m * k * (m - k)
                top = all(z == int(j > m - k) for j, z in zip(order, subset, strict=True))
                assert dot(u, v) <= right and (dot(u, v) == right) == top
                incidences += 1
                if top:
                    contact.append(subset)
            assert len(contact) == m - 1
            # Consecutive sorted coordinate differences give the identity on
            # the centered subset rays after removing a common scalar.
            for v in contact:
                for j in range(1, m):
                    assert v[order.index(j + 1)] - v[order.index(j)] == int(j == m - sum(v))
            seen.add(tuple(contact))
        assert len(seen) == factorial(m)
        flags += len(seen)
    print("polar inequalities", incidences, "distinct facet traces", flags)


def restricted_ranks():
    # P is projection to the first coordinate. M has two rows in three coordinates.
    # Test the two ranks computed from kernels against the direct row rank.
    checks = 0
    axes = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for a, b in product(product((-1, 0, 1), repeat=3), repeat=2):
        normal = cross(a, b)
        if any(normal):
            rank, kernel = 2, [normal]
        elif any(a) or any(b):
            v = a if any(a) else b
            rank, kernel = 1, [cross(v, axis) for axis in axes]
        else:
            rank, kernel = 0, axes
        assert all(dot(v, a) == dot(v, b) == 0 for v in kernel)
        visible_kernel = int(any(v[0] for v in kernel))
        hidden = int(any(a[1:] + b[1:])) + int(a[1]*b[2] != a[2]*b[1])
        assert rank + visible_kernel == 1 + hidden
        checks += 1
    print("two-row restricted ranks", checks)


if __name__ == "__main__":
    switches()
    prefixes()
    offsets()
    pyramids()
    restricted_ranks()
