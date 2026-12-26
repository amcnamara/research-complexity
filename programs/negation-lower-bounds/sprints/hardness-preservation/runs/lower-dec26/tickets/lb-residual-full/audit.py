"""Exact finite tests for the positive preprocessing comparison. Run without -O."""
from itertools import product
from math import isqrt


def paired_words():
    """Prime 11, k=4 and degree below 2. Only nonconstant progressions qualify."""
    m = 11
    domain = range(1 << m)
    winning = {sum(1 << ((a + b * i) % m) for i in range(1, 5))
               for a in range(m) for b in range(1, m)}
    assert len(winning) == 55
    value = [any((w & y) == y for y in winning) for w in domain]
    losing = [w for w in domain if not value[w]
              and all(value[w | (1 << i)] for i in range(m) if not (w >> i) & 1)]
    assert len(losing) == 22 and all(w.bit_count() == 6 for w in losing)

    def pair(shift, gate):
        # Positions 0 and 1 constant one, two binary gates, seven singleton wires.
        def f(w):
            bits = [bool((w >> ((i + shift) % m)) & 1) for i in range(m)]
            supplied = [gate(bits[:2]), gate(bits[2:4]), *bits[4:]]
            word = 3 + sum(1 << i for i, b in enumerate(supplied, 2) if b)
            assert word.bit_count() >= 2
            return value[word]
        t = [f(w) for w in domain]
        assert all(any(t[w | (1 << i)] != t[w] for w in domain) for i in range(m))
        return t

    a, b = pair(0, any), pair(3, all)
    counts = [(sum(y and not v for y, v in zip(t, value)),
               sum(v and not y for y, v in zip(t, value))) for t in (a, b)]
    assert counts == [(528, 7), (322, 81)]
    assert any(x and not y for x, y in zip(a, b)) and any(y and not x for x, y in zip(a, b))
    ordered = sum(all(t[p] <= t[n] for t in (a, b)) for p in winning for n in losing)
    assert ordered == 1144
    print("input words, false positives and negatives, ordered pairs",
          len(domain), counts, ordered, "of", len(winning) * len(losing))

    # Put a maximal loser first. Its first two entries are fixed ones.
    n = min(losing)
    order = sorted(range(m), key=lambda i: not (n >> i) & 1)
    sorted_table = [sum(1 << i for i in order[:w.bit_count() + 2]) for w in domain]
    assert all(value[sorted_table[w]] == (w.bit_count() >= 5) for w in domain)
    assert all(sorted_table[w] != sorted_table[w | (1 << i)] for w in domain
               if w.bit_count() < m - 2 for i in range(m) if not (w >> i) & 1)
    assert all(value[sorted_table[p]] is False for p in winning)
    assert all(value[sorted_table[n]] is True for n in losing)
    print("sorted word detects every available addition below weight", m - 2,
          "and computes threshold 5")


def images(available, m):
    """k=6, degree below 3. Enumerate images via constant second differences."""
    out = set()
    for a, b, c in product(available, repeat=3):
        delta = (a - 2 * b + c) % m
        d = (delta + 2 * c - b) % m
        if d not in available:
            continue
        e = (delta + 2 * d - c) % m
        if e not in available:
            continue
        f = (delta + 2 * e - d) % m
        if f in available:
            image = frozenset((a, b, c, d, e, f))
            if len(image) >= 3:
                out.add(image)
    return out


def replacements(step, expected):
    m = 65537
    assert all(m % i for i in range(2, isqrt(m) + 1))
    rows = [(11431, 13959, 19015), (22648, 28256, 39472),
            (24544, 30176, 41440), (21905, 27305, 38105)]
    lower = [7120, 1796, 4900, 7907, 1571, 1487, 5057, 716]
    upper = [57013, 59316, 60389, 57140, 64663, 56859, 62467, 62927]
    pins = {54698, 55081}
    base = pins.union(*rows)
    universe = base.union(lower, upper)
    terms = images(universe, m)
    assert len(universe) == 30 and terms == set(map(frozenset, rows))

    def seed(w):
        assert w <= universe
        return any(s <= w for s in terms)

    def weights(w):
        return sum(i + 1 for i in w), sum(m - i for i in w)

    def word(pattern):
        w = base.copy()
        for i, j in enumerate(pattern):
            if j < 2:
                x = rows[i][j]
                a, b = lower[2*i+j], upper[2*i+j]
                assert a < x < b
                w.remove(x)
                w.update((a, b))
        assert seed(w) == (2 in pattern)
        return w

    # Two actual h leaves. Each uses three fixed ones, four local data bits,
    # thresholds in opposite orders, and ORs hidden by a common pin.
    def data(w, j):
        slots = {r[0] for r in rows[:3]}
        ordering = (0, 1, 2, 3) if j == 0 else (0, 2, 1, 3)
        dest = rows[0][1:] + rows[1][1:]
        slots.update(y for y, i in zip(dest, ordering) if rows[i][1-j] in w)
        for i, (a, b) in enumerate(zip(weights(w), weights(base))):
            if a >= b + step:
                slots.add(rows[2][1+i])
        for i in range(4):
            if 54698 in w or rows[i][j] in w:
                slots.add(lower[2*i+j])
        assert len(slots) >= 3
        return slots

    def vector(pattern):
        w = word(pattern)
        return tuple(seed(data(w, j)) for j in range(2))

    changes = strict = lines = matches = changed_lines = 0
    for pattern in product(range(3), repeat=4):
        center = word(pattern)
        if 2 not in pattern:
            continue
        for i, letter in enumerate(pattern):
            if letter != 2:
                continue
            for j in range(2):
                v = word(pattern[:i] + (j,) + pattern[i+1:])
                assert all(a < b for a, b in zip(weights(center), weights(v)))
                assert data(center, j) <= data(v, j)
                changes += 1
                strict += seed(data(center, j)) < seed(data(v, j))
        ends = [tuple(j if letter == 2 else letter for letter in pattern) for j in range(2)]
        colors = [vector(w) for w in ends]
        assert all(vector(pattern)[j] <= colors[j][j] for j in range(2))
        lines += 1
        if colors[0] == colors[1]:
            assert all(x <= y for x, y in zip(vector(pattern), colors[0]))
            matches += 1
            changed_lines += vector(pattern) != colors[0]
    assert lines == 65 and changes == 216
    assert (strict, matches, changed_lines) == expected
    print("single replacements, strict observer increases, monochromatic lines",
          changes, strict, matches, "of", lines, "strict lines", changed_lines)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    paired_words()
    replacements(4 * (65537 // 2), (0, 20, 0))
    replacements(5 * (65537 // 4), (21, 50, 20))
