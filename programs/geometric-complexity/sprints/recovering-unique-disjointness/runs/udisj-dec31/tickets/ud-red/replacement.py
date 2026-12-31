"""Exact finite checks of the shared factors in replacement.md. No optimization."""

from itertools import combinations, product
from math import comb


def choose_two(t):
    return t * (t - 1) // 2


def cost(t):
    return 1 - t + choose_two(t)


def row(a, extra):
    """Entries of U. Expand signed parts even for inactive center sizes."""
    n = len(a)
    labels = range(n)
    s = sum(a)
    u = {}
    for g in range(n + 1):
        for sign in [-1, 1]:
            u["level", g, sign] = max(0, sign * (1 - choose_two(s - g)))
            for i in labels:
                u["size", g, sign, i] = max(0, sign * (2 - (s - g))) * a[i]
    for i in labels:
        u["miss", i] = 1 - a[i]
        u["weighted", i] = s * (1 - a[i])
        for j in labels:
            if i != j:
                u["cross", i, j] = (1 - a[i]) * a[j]
    for i, j in combinations(labels, 2):
        u["both", i, j] = (1 - a[i]) * (1 - a[j])
        u["pair", i, j] = a[i] * a[j]
        u["extra", i, j] = extra[i, j]
    assert len(u) == 2 * (n + 1) ** 2 + 2 * n + 5 * comb(n, 2)
    assert min(u.values()) >= 0
    return u


def signed(center, word):
    """Column V minus the offset, using a sparse representation."""
    labels = range(len(word))
    g = sum(center)
    b = sum(c * w for c, w in zip(center, word))
    v = {}
    for sign in [-1, 1]:
        v["level", g, sign] = sign * cost(b)
        for i in labels:
            if not center[i]:
                v["size", g, sign, i] = sign * (b - 1) * word[i]
    for i in labels:
        if center[i]:
            v["miss", i] = g * cost(b) + (2 - b) * word[i]
            v["weighted", i] = -cost(b)
            for j in labels:
                if not center[j]:
                    v["cross", i, j] = -(b - 1 + word[i]) * word[j]
    for i, j in combinations(labels, 2):
        if center[i] and center[j]:
            v["both", i, j] = -cost(b) + word[i] * word[j]
        if not center[i] and not center[j]:
            v["pair", i, j] = cost(b + word[i] + word[j])
        v["extra", i, j] = word[i] * word[j]
    return v


def dot(u, x):
    return sum(u[key] * val for key, val in x.items())


def translated(center, words):
    columns = [signed(center, w) for w in words]
    keys = set().union(*columns)
    minima = {key: min(x.get(key, 0) for x in columns) for key in keys}
    offset = {key: max(0, -v) for key, v in minima.items()}
    vectors = [{key: x.get(key, 0) + offset[key] for key in keys} for x in columns]
    assert min(min(v.values()) for v in vectors) >= 0
    return offset, minima, vectors


def check_all(n):
    masks = list(product([0, 1], repeat=n))
    extra = {(i, j): (i + 2 * j) % 4 for i, j in combinations(range(n), 2)}
    rows = [row(a, extra) for a in masks]
    all_cases = own = 0
    for center in masks:
        offset, _, vectors = translated(center, masks)
        for a, u in zip(masks, rows):
            active = (sum(a) - sum(center) == 2
                      and all(x >= y for x, y in zip(a, center)))
            shift = dot(u, offset)
            if active:
                assert shift == 0
            for w, v in zip(masks, vectors):
                hits = sum(x * y for x, y in zip(a, w))
                expected = cost(hits) + sum(d * w[i] * w[j] for (i, j), d in extra.items())
                assert dot(u, v) == expected + shift
                all_cases += 1
                own += active
    return all_cases, own


def check_literals(k):
    """All groups on k free bits. Also keep one pinned bit."""
    n = 2 * (k + 1) + 2
    counts = [0] * 3
    for signs in product([0, 1], repeat=k):
        selected = [2 * i + sign for i, sign in enumerate(signs)]
        for pin in [0, 1]:
            words = []
            for bits in product([0, 1], repeat=k):
                physical = [b ^ s for b, s in zip(bits, signs)] + [pin]
                words.append([v for x in physical for v in (x, 1 - x)] + [0, 0])
            for a0 in product([0, 1], repeat=k):
                labels = [i for i, val in zip(selected, a0) if val]
                if not labels:
                    continue
                a = [int(i in labels or i >= n - 2) for i in range(n)]
                extra = {(i, j): (i + j) % 5 if i in labels and j in labels else 0
                         for i, j in combinations(range(n), 2)}
                u = row(a, extra)
                for count in range(3):
                    for removed in combinations(labels, count):
                        center = a.copy()
                        for i in removed:
                            center[i] = 0
                        center[-2:] = [1] * count + [0] * (2 - count)
                        assert sum(a) - sum(center) == 2
                        offset, lower, vectors = translated(center, words)
                        assert dot(u, offset) == dot(u, lower) == 0
                        for word, v in zip(words, vectors):
                            hits = sum(word[i] for i in labels)
                            value = dot(u, v)
                            assert value >= 0
                            if hits <= 1:
                                assert value == 1 - hits
                            counts[count] += 1
    return counts


if __name__ == "__main__":
    print("all triples and own-group triples", check_all(5))
    print("literal tests by number of additions", check_literals(3))
