"""Finite checks for the simultaneous construction. Use python3 -B checks.py."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod


def refresh():
    # Two components, two colors each, or inactive. Five equiprobable outcomes.
    parts = ((0, 3), (1, 4), (2,))
    vertices = range(5)
    edges = [e for e in combinations(vertices, 2) if not any(set(e) <= set(p) for p in parts)]
    marks = list(product(range(5), repeat=5))
    comp = (0, 1, 1, 2, 2)

    def graph(a):
        return frozenset((v, w) for v, w in edges
                         if a[v] != a[w] and comp[a[v]] == comp[a[w]])

    @lru_cache(None)
    def question(g, y):
        # Alternatives are paths of signed edge tests. Return the first witness.
        if not y:
            paths = [[(0, 1, True)]]
        elif len(y) == 1:
            paths = ([[(0, 2, True), (1, 2, False)], [(3, 4, True)]]
                     if y[0] else [[(3, 4, False)]])
        elif y[0] != y[1]:
            paths = [[(0, 1, True), (2, 3, True)]]
        else:
            paths = [[(1, 2, False), (2, 4, False)]]
        for path in paths:
            if all(((v, w) in g) == sign for v, w, sign in path):
                return path
        return None

    @lru_cache(None)
    def history(g):
        y = ()
        for _ in range(3):
            y += (question(g, y) is not None,)
        return y

    def touches(path, vs):
        return any(v in vs or w in vs for v, w, _ in path)

    graphs = {a: graph(a) for a in marks}
    pair = Counter()
    family = {g for g in graphs.values()}
    stats = Counter()
    for a in marks:
        g = graphs[a]
        y = history(g)
        inactive = {v for v in vertices if not a[v]}
        for x in product(*parts):
            if set(x) <= inactive:
                clique = set(combinations(sorted(x), 2))
                assert g | clique not in family
                for t, old in enumerate(y):
                    p = question(g | clique, y[:t])
                    if old or p is None:
                        continue
                    stats["insertions"] += 1
                    for j in (1, 2):
                        deleted = {v for v in vertices if comp[a[v]] == j}
                        base = frozenset(e for e in g if not deleted.intersection(e))
                        if question(base | clique, y[:t]) is None:
                            stats["spoiled"] += 1
                            assert touches(p, deleted)
        for j in (1, 2):
            free = [v for v in vertices if comp[a[v]] in (0, j)]
            unit = 3 ** (5 - len(free))
            for fresh in product((0, 2*j-1, 2*j), repeat=len(free)):
                b = list(a)
                for v, value in zip(free, fresh):
                    b[v] = value
                b = tuple(b)
                pair[a, b] += unit
                h = graphs[b]
                z = history(h)
                frozen = tuple(question(h, y[:t]) is not None for t in range(3))
                assert (y != frozen) == (y != z)
                if frozen != z:
                    stats["different_questions"] += unit
                if y == z:
                    continue
                t = next(t for t in range(3) if y[t] != z[t])
                if not y[t]:
                    stats["gain"] += unit
                    continue
                stats["loss"] += unit
                path = question(g, y[:t])
                affected = {v for v in vertices if comp[a[v]] == j or comp[b[v]] == j}
                assert touches(path, affected)
                if all(not sign for _, _, sign in path):
                    stats["negative_loss"] += unit

    denom = len(marks) * 2 * 3**5
    assert sum(pair.values()) == denom
    assert all(pair[b, a] == mass for (a, b), mass in pair.items())
    assert stats["gain"] == stats["loss"] > stats["negative_loss"] > 0
    assert stats["different_questions"] and stats["insertions"] > stats["spoiled"] > 0
    print("refresh", len(marks), "states", len(pair), "pairs", denom, "total weight",
          "first loss and gain each", F(stats["loss"], denom),
          "negative-only loss", F(stats["negative_loss"], denom),
          "frozen vs actual", F(stats["different_questions"], denom),
          "deletion losses", stats["spoiled"])


def weighted():
    # One common vertex and two variable parts. Inactive weight three,
    # each of three colors weight one. A gate can omit the common vertex.
    xs = list(product((0,), (1, 2), (3, 4)))
    js = [(1,), (0, 1, 4), (2, 3), (0, 2, 4)]
    assert all(set(j) <= set(x) for j, x in zip(js, xs))
    rows = [(a, prod(3 if v == 0 else 1 for v in a[1:]))
            for a in product(range(1, 4), *[range(4)]*4)]
    den = 3 * 6**4
    assert sum(w for _, w in rows) == den

    def gate(a, j):
        colors = [a[v] for v in sorted(set(j) | {0})]
        return 0 not in colors and len(set(colors)) == len(colors)

    p = [F(sum(w for a, w in rows if gate(a, j)), den) for j in js]
    assert p == [F(1, 3), F(1, 18), F(1, 18), F(1, 18)]
    for common_color in range(1, 4):
        colored = [(a, w) for a, w in rows if a[0] == common_color]
        assert [F(sum(w for a, w in colored if gate(a, j)), den//3)
                for j in js] == p
    for j in js:
        law = Counter()
        for a, w in rows:
            if gate(a, j):
                law[tuple(a[v] for v in j)] += w
        assert len(set(law.values())) == 1
        assert len(law) == prod(3-i for i in range(len(j)))
    cov = Counter()
    loss = Counter()
    low = variance = error = 0
    for a, w in rows:
        weights = [gate(a, j)/prob for j, prob in zip(js, p)]
        mass = sum(weights) / len(xs)
        variance += w*(mass-1)**2
        low += w*(mass < F(1, 2))
        for i, j in enumerate(js):
            for h, z in enumerate(weights):
                cov[i, h] += w*(weights[i]-1)*(z-1)
            # Stress color conditioning with a loss that singles out one color.
            broken = a[j[0]] == 1
            error += w*weights[i]*broken
            for x in xs:
                touch = j[-1] in x[1:]
                loss[x] += w*weights[i]*(broken or touch)
        for x in xs:
            fails = all(not weights[i] or a[j[0]] == 1 or j[-1] in x[1:]
                        for i, j in enumerate(js))
            if fails:
                loss["fail", x] += w
    expected = den * len(xs)
    assert error * 3 == expected
    overlaps = [(i, h) for i, j in enumerate(js) for h, u in enumerate(js)
                if (set(j) & set(u)) - {0}]
    assert all(value == 0 for pair, value in cov.items() if pair not in overlaps)
    assert variance * len(xs)**2 == sum(cov.values())
    assert variance * len(xs)**2 <= den * len(overlaps) / min(p)**2
    assert low <= 4*variance
    x = min(xs, key=lambda y: loss[y])
    assert loss[x] <= error + F(expected, 2)
    assert loss["fail", x] <= low + 2*loss[x]/len(xs)
    print("gates", len(rows), "rows, variance", variance/den, "recipient", x,
          "lost weight", loss[x]/expected, "failure", F(loss["fail", x], den))


def switches():
    # Two equal caps, then two larger equal caps. All triangular Boolean tables.
    choices = tuple(product(range(2), repeat=4))
    for a, b in product(range(2), repeat=2):
        for u, v in product(choices, repeat=2):
            def test(x):
                code = 2*x[0] + x[1]
                return (a, b, u[code], v[code])

            fixed = [x for x in choices if test(x) == x]
            assert len(fixed) == 1
            for order in product(((0, 1), (1, 0)), ((2, 3), (3, 2))):
                working = [0]*4
                for j in order[0] + order[1]:
                    working[j] = test(working)[j]
                assert tuple(working) == fixed[0]
    # All single-bit tests at the zero setting can miss an interaction.
    def bad(x):
        return x[1] and x[2]

    assert not any(bad(x) for x in choices if sum(x) <= 1)
    assert bad((0, 1, 1, 0))
    assert not any(x == 1-x for x in range(2))
    print("switches", 4 * len(choices)**2, "tables, four tie orders, two adverse controls")


def recursive_data():
    # Independent fair bits. Event j forbids 3j zeros starting at bit j-1.
    # Its support extends past j. The j-th unconditional probability is 8^(-j).
    def interval(w, n):
        partial = 0
        for j in range(1, n+1):
            seen = w[j-1:4*j-1]
            if not any(seen):
                partial += F(1, 2**(3*j-len(seen)))
        return partial, partial + F(2**len(w), 7*8**n)

    prefix = ()
    for _ in range(96):
        children = [prefix + (bit,) for bit in (0, 1)]
        for precision in range(1, 80):
            bounds = [interval(w, precision) for w in children]
            assert sum(lo for lo, _ in bounds) == 2*interval(prefix, precision)[0]
            eligible = [w for w, (_, up) in zip(children, bounds) if up < F(1, 2)]
            if eligible:
                prefix = eligible[0]
                break
        else:
            raise AssertionError("no certified child in test budget")
    checked = (len(prefix)+1)//4
    assert all(any(prefix[j-1:4*j-1]) for j in range(1, checked+1))
    assert 0 < sum(prefix) < len(prefix)
    print("prefix", len(prefix), "bits,", sum(prefix), "ones,", checked, "determined events")


def sizes():
    count = 0
    # Keep exponents, never materialize T, D, B or W.
    for b in [*range(64, 201), 256, 511, 1024, 2048, 4096]:
        m = 1 << b
        assert 7200*b**3 <= m
        for d in (range(4, b+1) if b <= 200 else (4, b//2, b)):
            h, k, r = d*m, 8*d*d+3, 4*d*d
            width, labels, mix = h*h, m*m, 200*k*h
            ell = 2*labels+2*m+b+d+b+4  # largest i
            assert 2*labels <= ell <= 3*labels <= width
            assert h.bit_length()**3 <= h
            assert k <= 9*b*b < m
            assert k == 2*r + 3
            assert 4*mix <= labels and 1+mix+13*h <= labels
            assert 2*(1+mix-labels) <= -labels
            assert h+width+(1+mix-labels)*(r+1) <= h-width < -16*h
            assert h-mix+82*k*h+4*h <= -100*h
            assert h*800 <= labels
            count += 1
    # Check all ceilings just around powers of two, including the zero clock.
    for a in range(1, 2049):
        for t in (2**a-2, 2**a-1, 2**a):
            ell = (t+1).bit_length()
            assert 2**(ell-1) < t+2 <= 2**ell
    # Isolated spike time may depend on a later setting. Include both sides
    # of an endpoint and gaps with no spike. Use small actual integers here.
    windows = []
    for b in (4, 7, 11, 16, 20):
        cut = 1 << (1 << b)
        for offset in (-1, 0, 1):
            t = cut + offset
            j = (t.bit_length()-1).bit_length()-1
            assert j == b - (offset < 0)
            m = 1 << j
            assert (1 << m) <= t < (1 << (2*m)) <= (1 << (3*m))
            assert (t+1).bit_length() >= m
            windows.append(j)
    print("sizes", count, "block pairs,", 3*2048, "ceilings,", len(windows), "sparse endpoints")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    refresh()
    weighted()
    switches()
    recursive_data()
    sizes()
