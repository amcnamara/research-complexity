"""Exact checks of path transport on given colors. Standard library, Python 3.12+."""

from functools import cache, reduce
from itertools import permutations


@cache
def mul(a, b):
    return tuple(a[i] for i in b)


@cache
def inv(a):
    return tuple(a.index(i) for i in range(len(a)))


def power(g, n):
    return reduce(mul, [g if n >= 0 else inv(g)] * abs(n), tuple(range(len(g))))


def frame(value, path):
    return mul(mul(inv(path), value), path)


def perm(*cycles):
    result = list(range(5))
    for cycle in cycles:
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            result[i - 1] = j - 1
    return tuple(result)


ONE = perm()
A = perm((1, 2), (3, 4))
M = perm((1, 2), (3, 5))
B = perm((1, 3), (2, 4))


def test_pairs():
    # No assumption about simultaneous conjugacy, signs or commuting labels.
    group = list(permutations(range(5)))
    even = {g for g in group if sum(g[j] < g[i] for j in range(5) for i in range(j)) % 2 == 0}
    assert len(even) == 60
    for x in group:
        for y in group:
            for s in (1, -1):
                a, b, u, v = x, y, ONE, ONE
                for steps in range(1, 121):
                    if s == 1:
                        a, b, u, v = b, frame(a, b), v, mul(u, b)
                    else:
                        a, b, u, v = frame(b, inv(a)), a, mul(v, inv(a)), u
                    if steps == 60 and (x in even) == (y in even):
                        assert (a, b) == (x, y)
                        assert (u, v) == (power(x, 30), power(y, 30))
                        if x in even:
                            assert u == v == ONE
                assert (a, b, u, v) == (x, y, ONE, ONE)
    # The transposition and B centralize A but do not commute with each other.
    c = perm((1, 2))
    assert frame(A, c) == frame(A, B) == A and frame(c, B) != c
    print("S5 ordered pairs in each direction:", len(group) ** 2)


def reverse(word):
    return [-i for i in reversed(word)]


def read(labels, word):
    return reduce(mul, (labels[i - 1] if i > 0 else inv(labels[-i - 1]) for i in word), ONE)


def internal_words(t):
    j, odd = divmod(t, 2)
    h = [1, 2] * j if j >= 0 else [-2, -1] * (-j)
    centers = ([2], [-2, 1, 2]) if odd else ([1], [2])
    return [reverse(h) + v + h for v in centers]


def expand(slots):
    return [i if e > 0 else -i for i, e in slots for _ in range(abs(e))]


def compare_cuts(top, slots, other):
    """At every internal cut read both printed words from the opposite entry."""
    colors = list(top)
    old_entries = []
    for port, e in slots:
        i = port - 1
        a, b = colors[i:i + 2]
        old_entries.append((a, b))
        for _ in range(abs(e)):
            a, b = (b, frame(a, b)) if e > 0 else (frame(b, inv(a)), a)
        colors[i:i + 2] = a, b

    new = list(top)
    for old, (pos, _), (port, e) in zip(old_entries, slots, other, strict=True):
        assert pos == port
        i = port - 1
        a, b = new[i:i + 2]
        assert (a, b) == old
        for t in range(1, abs(e) + 1):
            a, b = (b, frame(a, b)) if e > 0 else (frame(b, inv(a)), a)
            words = internal_words(t if e > 0 else -t)
            assert [a, b] == [read(old, w) for w in words]
        new[i:i + 2] = a, b
    assert colors == new


def trace(top, letters, first=0):
    """Walk the plat using physical wiring. Determine directions from both caps."""
    n = len(top)
    assert all(top[i] == inv(top[i ^ 1]) for i in range(n))
    at = list(range(n))
    colors = list(top)
    records = [[] for _ in top]
    for letter in letters:
        i = abs(letter) - 1
        s = 1 if letter > 0 else -1
        u, o = (i, i + 1) if s == 1 else (i + 1, i)
        y = colors[o]
        records[at[u]].append((s, at[o], y))
        colors[u] = frame(colors[u], power(y, s))
        at[i], at[i + 1] = at[i + 1], at[i]
        colors[i], colors[i + 1] = colors[i + 1], colors[i]
    if any(colors[i] != inv(colors[i ^ 1]) for i in range(n)):
        return None
    tour = {}
    i, direction = first, 1
    while i not in tour:
        tour[i] = direction
        i = at[at.index(i) ^ 1] if direction == 1 else i ^ 1
        direction = -direction
    assert (len(tour), i, direction) == (n, first, 1)
    x = top[first]
    raw = preferred = power(x, 0)
    writhe = 0
    for i, eps in tour.items():
        assert x == (top[i] if eps == 1 else inv(colors[at.index(i)]))
        for s, o, y in records[i][::eps]:
            r = s * eps * tour[o]
            writhe += r
            factor = power(power(y, tour[o]), r)
            assert factor == power(y, s * eps)
            preferred = mul(mul(preferred, power(x, -r)), factor)
            raw = mul(raw, factor)
            x = frame(x, factor)
        assert x == (colors[at.index(i)] if eps == 1 else inv(top[i]))
    assert x == top[first] and preferred == mul(power(x, -writhe), raw)
    return tuple(at), tuple(tour.items()), raw, preferred, writhe


def pairs(*down):
    return [g for x in down for g in (x, inv(x))]


def six(d, p, q):
    # Comb the three adjacent cap pairs into three down and three up strands.
    comb = [2, 3, 4, 5, 3, 4]
    return ([(i, 1) for i in comb] + [(1, -1), (2, d), (1, 1), (1, p), (2, q)]
            + [(-i, -1) for i in reverse(comb)])


def test_closure():
    top = pairs(A, M, B)
    assert power(mul(A, M), 3) == power(mul(M, B), 5) == ONE
    assert mul(A, B) == mul(B, A) != ONE
    for d in (0, 30, 60, 90, -30):
        _, _, _, longitude, w = trace(top, expand(six(d, 3, 5)))
        assert longitude == (A if d % 60 else ONE)
        assert w == 8 + d
        print("inserted, writhe, filling:", d, w, mul(A, power(longitude, 15)) == ONE)
    slots = six(30, 3, 5)
    changed = [(i, e + 60 * (-1)**j) for j, (i, e) in enumerate(slots)]
    # Change one more slot to guarantee a nonzero change of writhe.
    changed[0] = (2, 121)
    before, after = (trace(top, expand(t)) for t in (slots, changed))
    assert before[:4] == after[:4] and before[4] != after[4]
    compare_cuts(top, slots, changed)
    compare_cuts(top, changed, slots)
    for g in permutations(range(5)):
        relabeled = [frame(x, g) for x in top]
        assert trace(relabeled, expand(changed))[3] == frame(A, g)
    print("six-plat writhe and all relabelings:", before[4], after[4], 120)


def test_counts():
    # Finite control for the closed formula at fixed first meridian.
    doubles = [g for g in permutations(range(5)) if g == inv(g)
               and sum(i == j for i, j in enumerate(g)) == 1]
    assert len(doubles) == 15
    for d in (0, 30):
        for p in (1, 3, 5, 15):
            for q in (1, 3, 5, 15):
                letters = expand(six(d, p, q))
                count = 0
                for m in doubles:
                    for b in doubles:
                        result = trace(pairs(A, m, b), letters)
                        if result is not None:
                            count += mul(A, power(result[3], 15)) == ONE
                terms = sum(p % i == q % j == 0 for i, j in ((3, 5), (5, 3), (5, 5)))
                assert count == (8 * terms if d == 30 else 0)
    print("six-plat fixed-meridian count checks:", 32)


def test_reverse():
    # Four-plat with both middle strands traversed backward and order-three colors.
    x, y = perm((1, 2, 3)), perm((3, 4, 5))
    top = [x, inv(x), inv(y), y]
    old = [(1, 0), (2, 5), (3, 0)]
    new = [(1, 120), (2, -115), (3, 120)]
    before, after = (trace(top, expand(t)) for t in (old, new))
    assert dict(before[1]) == {0: 1, 1: -1, 2: -1, 3: 1}
    assert before[:4] == after[:4] and before[3] != ONE
    assert (before[4], after[4]) == (5, -355)
    compare_cuts(top, old, new)
    compare_cuts(top, new, old)
    print("reverse travel, preferred longitude (zero-based):", after[3])


def test_padding():
    # n=2 padding-only instance from based-plat/source.md, revision 7f34ea533.
    # Check the table at the actual down ports rather than searching over actions.
    top = pairs(*([A] * 5), perm((2, 3), (4, 5)), perm((1, 5), (3, 4)))
    old = []
    for start in (1, 3, 5):
        for j in [start, start + 1] * 5:
            old.extend([(2 * j - 1, -1), (2 * j, 1), (2 * j - 1, 1)])
    new = [(i, e + (60 if i % 2 else -60)) for i, e in old]
    for slots in (old, new):
        longitude = trace(top, expand(slots))[3]
        assert longitude == A and mul(A, power(longitude, 15)) == ONE
    h = []
    marks = []
    for start in (1, 3, 5):
        p = [start, start + 1, start + 2]
        marks.append(h + p * 5 + reverse(h) + [-1] * 15)
        h += reverse(p)
    tests = marks + [marks[0] + reverse(marks[1])]
    assert [read(top[::2], w) for w in tests] == [ONE, ONE, A, ONE]
    print("padding-only, crossings before and after:", len(expand(old)), len(expand(new)))


def capped_example(x, y, r):
    """Build the overlapping closed braids of degrees.md from right to left."""
    fixed = x.index(0)
    assert fixed == 0
    edges = [(i, j) for i, j in enumerate(x) if i < j]
    down = [x, y]
    for t in range(0, len(edges), 2):
        (i, k), (j, l) = edges[t:t + 2]
        b = down[0]
        assert b[i] == k and b[j] == l and b[fixed] == fixed
        # The embedded triple A,M,B with the same cyclic coloring outside.
        a, m = list(b), list(b)
        a[i], a[j], a[k], a[l] = j, i, l, k
        m[i], m[j], m[k], m[l], m[fixed] = j, i, fixed, l, k
        down = [tuple(a), tuple(m)] + down
    n = len(down)
    comb = [i for j in range(n - 1) for i in range(j + 2, 2 * n - j)]
    prefix = []
    for k in range(1, n - 1, 2):
        prefix += [-k] + [k + 1] * 30 + [k] * 4 + [k + 1] * 5

    def closed(q):
        return trace(pairs(*down), comb + prefix + [n - 1] * q + reverse(comb),
                     first=2 * (n - 2))

    p = next(i for i in range(3, r + 1, 2) if r % i == 0)
    assert closed(r // p) is None
    result = closed(r)
    assert result[3] == x and mul(x, power(result[3], 15)) == power(x, 0)


def test_reflections():
    for r in (3, 5, 7, 9, 11, 13, 25, 27, 49):
        swap = (r + 1, r) if r % 4 == 3 else ()
        x = tuple(-i % r for i in range(r)) + swap
        y = tuple((1 - i) % r for i in range(r)) + swap
        capped_example(x, y, r)
        assert x == inv(x) and y == inv(y)
        assert sum(i != j for i, j in enumerate(x)) % 4 == 0
        a, b = x, y
        for t in range(1, r + 1):
            a, b = b, frame(a, b)
            assert ((a, b) == (x, y)) == (t == r)
    print("nine capped plats with rotation orders between 3 and 49")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    test_closure()
    test_counts()
    test_reverse()
    test_padding()
    test_reflections()
    test_pairs()
