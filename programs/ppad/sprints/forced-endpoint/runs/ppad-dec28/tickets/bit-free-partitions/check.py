"""Finite controls for the synthetic face. Run with ordinary assertions enabled."""

from collections import Counter
from itertools import combinations, product
from math import comb


def words(length):
    return product((0, 1), repeat=length)


def printed(pairs, data, a, b, c, k):
    """Explicit padded records. Use zero-based big-endian wire names."""
    n, ell = len(data), len(pairs)
    m0 = 3 + n + 2 * ell
    m = m0 + k - 2
    extra = tuple(range(m0, m))
    width = (m - 1).bit_length()
    tags = (1, 2)
    skip = (0, 0, 0, 0)
    s = [(tags, (a, b, 0, 0)), (tags, (0, 1, 0, 0)), (tags, (1, 0, 0, 0))]
    p = [(tags, (0, 0, c, 0)), (tags, skip), (tags, (0, 0, 1, 0))]
    s.extend((tags, (0, x, 0, 0)) for x in data)
    p.extend((tags, skip) for _ in data)
    s.extend((tags, skip) for _ in pairs)
    p.extend(((3 + i, 3 + j), (0, 0, 0, 1)) for i, j in pairs)
    for r in range(ell):
        z = 3 + n + r
        h = z + ell
        s.append(((z, h), (0, 0, 1, 0)))
        p.append(((1, h), (0, 1, 0, 1)))
    for entries in s, p:
        entries.extend((tags, skip) for _ in extra)
    assert len(s) == len(p) == m
    result = []
    for inputs, table in s + p:
        names = inputs + extra
        assert list(names) == sorted(set(names))
        result.extend(format(i, f"0{width}b") for i in names)
        # Extra registers equal zero on every incident vertex.
        result.extend(str(x) + "0" * (2 ** (k - 2) - 1) for x in table)
    return "".join(result)


def read_records(bits, k, m):
    width = (m - 1).bit_length()
    size = k * width + 2**k
    assert len(bits) == 2 * m * size
    records = []
    for r in range(0, len(bits), size):
        indices = tuple(
            int(bits[j : j + width], 2) for j in range(r, r + k * width, width)
        )
        assert len(set(indices)) == k and max(indices) < m
        records.append((indices, tuple(map(int, bits[r + k * width : r + size]))))
    return records[:m], records[m:]


def apply_records(records, vertex):
    value = []
    for names, table in records:
        row = 0
        for name in names:
            row = 2 * row + vertex[name]
        value.append(table[row])
    return tuple(value)


def face(n, pairs, k):
    m = 3 + n + 2 * len(pairs) + k - 2
    blank = (0,) * m
    base = int(printed(pairs, (0,) * n, 0, 0, 0, k), 2)
    positions = []
    for i in range(n + 3):
        single = tuple(int(i == j) for j in range(n + 3))
        delta = base ^ int(printed(pairs, single[3:], *single[:3], k), 2)
        assert delta.bit_count() == 1 and delta not in positions
        positions.append(delta)
    counts = Counter()
    for assignment in words(n + 3):
        a, b, c, *data = assignment
        bits = printed(pairs, data, a, b, c, k)
        assert base ^ int(bits, 2) == sum(v * d for v, d in zip(assignment, positions))
        s, p = read_records(bits, k, m)
        assert apply_records(p, blank) == blank
        actual = set()
        for v in words(m):
            w = apply_records(s, v)
            if apply_records(p, w) == v:
                actual.add((v, w))
        ok = not any(data[i] and data[j] for i, j in pairs)
        middle = (a, 0, 1) + blank[3:]
        start2 = (c, 0, 1) + blank[3:]
        end2 = (b, 1, 0) + tuple(data) + blank[n + 3 :]
        expected = {(blank, middle)}
        if ok:
            expected.add((start2, end2))
        assert actual == expected
        tails, heads = map(set, zip(*actual))
        answers = (tails ^ heads) - {blank}
        colours = {v[0] for v in answers}
        if ok and a != c:
            assert len(answers) == 3 and colours == {0, 1}
            counts["mixed"] += 1
        else:
            assert len(answers) == 1 and colours == {b if ok else a}
            counts["red" if 1 in colours else "blue"] += 1
        if a == c and b != a:
            assert colours == {int(ok) ^ a}
    print(f"K={k} n={n} m={m} N={len(bits)} rows={sum(counts.values())} "
          f"vertex tests={2**(m+n+3)}", dict(sorted(counts.items())))


def pair_mask(i, j):
    return 2**i | 2**j


def path_masks(order):
    return [pair_mask(i, j) for i, j in zip(order, order[1:])]


def paths():
    # A small bipartite example used only for finite controls.
    q = (0, 5, 8, 1, 6, 9, 2, 7, 4, 3)
    n = len(q)
    assert sorted(q) == list(range(n))
    assert all(i % 2 == j % 2 for i, j in enumerate(q))
    f = path_masks(range(n))
    g = path_masks(q)
    records = f + g
    graph = set(records)
    sites = (1 << n) - 1
    sets = [x for x in range(1 << n) if all(x & e != e for e in graph)]
    zeros = [sum(not (x & h) for x in sets) for h in range(1 << n)]
    assert all(sum(bool(e & 2**i) for e in records) <= 4 for i in range(n))
    for h in range(1 << n):
        for i in range(n):
            if h & 2**i == 0:
                assert 17 * zeros[h | 2**i] <= 16 * zeros[h]
    min_cross = n
    for a in range(1 << n):
        if n <= 3 * a.bit_count() <= 2 * n:
            cross = max(sum((a & e).bit_count() == 1 for e in path) for path in (f, g))
            min_cross = min(min_cross, cross)
    min_boundary = n
    classes = 0
    labels = list(graph)
    for size in range(len(labels) + 1):
        for group in combinations(labels, size):
            subset = set(group)
            if not len(records) <= 3 * sum(e in subset for e in records) <= 2 * len(records):
                continue
            classes += 1
            left = right = 0
            for e in labels:
                if e in subset:
                    left |= e
                else:
                    right |= e
            assert left | right == sites
            min_boundary = min(min_boundary, (left & right).bit_count())
    assert 2 * min_boundary >= min_cross > 0
    # Check all histories for disjoint pairs on one side (history by actual bits).
    tests = 0
    for side in range(2):
        parity = sum(2**i for i in range(side, n, 2))
        for i, j in combinations(range(side, n, 2), 2):
            pair = pair_mask(i, j)
            hist = Counter(x & (parity ^ pair) for x in sets)
            hits = Counter(x & (parity ^ pair) for x in sets if x & pair == pair)
            for k, freq in hist.items():
                assert 1024 * hits[k] >= freq
                tests += 1
    # Erasing positive literals of (x_0 OR I) AND (NOT x_0 OR I).
    assert any(e & 1 == 0 for e in graph)
    for y in range(1 << n):
        test = y in sets
        assert bool((y & 1 or test) and (not y & 1 or test)) == test
        if y in graph and y & 1 == 0:
            assert not test and (not y & 1 or test)
    print(f"n={n} edges={len(graph)} independent={len(sets)} "
          f"min crossings={min_cross} balanced classes={classes} "
          f"min boundary={min_boundary} conditional tests={tests}")


def transitions():
    for n in range(24, 24 * 21, 24):
        t = 2 * sum(comb(n - 1, j) for j in range(n // 64 + 1))
        assert t**2 < 2 ** (n // 2)
        assert (n // 3 - n // 64 - 1) * 4 >= n
        assert comb(n // 2, n // 8) ** 2 >= 2 ** (n // 2)
    print("transition bounds on the first 20 multiples of 24")


if __name__ == "__main__":
    face(2, ((0, 1), (0, 1)), 2)
    face(2, ((0, 1), (0, 1)), 3)
    face(3, ((0, 1), (1, 2), (0, 2)), 2)
    paths()
    transitions()
