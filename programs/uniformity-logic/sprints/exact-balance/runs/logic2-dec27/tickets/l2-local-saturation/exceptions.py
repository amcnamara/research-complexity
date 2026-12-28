"""Checks on ordinary types, induced selections and degree restoration."""

from itertools import combinations
from random import Random

from blocks import (attach, chorded, cycle, disjoint, edge, layers, mixed,
                    path, theory, twos, witnesses)


def common(g, r):
    _, a, b, c = layers(g, r, 3)
    return (len(a) >= 2 and
            all(not g[x] & a and g[x] & b and b - g[x] for x in a) and
            all(not g[x] & b and a - g[x] and g[x] & c for x in b) and
            all(b - g[x] and g[x] - b for x in c))


def ball(g, roots):
    result = set(roots)
    for _ in range(4):
        result.update(set().union(*(g[x] for x in result)))
    return result


def classify(g, iso, sample):
    # Compare the local test to full three-round supports with external padding.
    pad = disjoint(g, cycle(23), [set() for _ in range(iso)])
    books = [{}, {}, {}]
    h = theory(pad, len(g), books)
    for r in sample:
        assert common(g, r) == (theory(pad, r, books) == h)


def add_cap(g, x, positive):
    if not positive:
        attach(g, x)
        return
    base = len(g)
    g.extend({v + base for v in a} for a in mixed(True))
    edge(g, x, base + 30)


def induced(g, selected, positive):
    old = sorted(selected)
    inv = {v: i for i, v in enumerate(old)}
    d = [{inv[w] for w in g[v] & selected} for v in old]
    for i, v in enumerate(old):
        for _ in range(len(g[v]) - len(d[i])):
            add_cap(d, i, positive)
    return old, d


def check_selection(g, seed, extra, promote, positive):
    exceptions = {x for x in range(len(g)) if not common(g, x)}
    core = ball(g, exceptions)
    old, d = induced(g, core | set(seed), positive)
    for i, v in enumerate(old):
        if promote and v not in core and len(d[i]) == 2:
            add_cap(d, i, positive)
    for i, v in enumerate(old):
        assert common(d, i) == common(g, v)
        if v in exceptions:
            assert len(g[v]) == len(d[i])
            assert bool(witnesses(g, v)) == bool(witnesses(d, i))
            books = [{}, {}, {}]
            # Both graphs are evaluated in the same stratum.
            assert (theory(disjoint(g, cycle(23)), v, books) ==
                    theory(disjoint(d, cycle(23)), i, books))
        elif witnesses(d, i):
            assert witnesses(g, v)
    for i in range(len(old), len(d)):
        assert common(d, i) and bool(witnesses(d, i)) == positive
    if extra and d:
        classify(d, 2, range(min(12, len(d))))
    return len(old), len(d) - len(old)


def shortcut():
    g = cycle(8)
    edge(g, 0, 3)
    for x in (1, 2, 5, 6, 7):
        attach(g, x)
    assert common(g, 0) and not witnesses(g, 0)
    g[0].remove(3)
    g[3].remove(0)
    for x in (0, 3):
        attach(g, x)
    assert common(g, 0) and witnesses(g, 0) == {4}


def prism(n):
    g = disjoint(cycle(n), cycle(n))
    for i in range(n):
        edge(g, i, i+n)
    return g


def main():
    shortcut()
    g = mixed(True)
    assert all(witnesses(g, x) - {30} for x in range(len(g)))
    checked = 0
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            g = [set() for _ in range(n)]
            for i, (a, b) in enumerate(edges):
                if mask >> i & 1:
                    edge(g, a, b)
            if max(map(len, g)) <= 3:
                classify(g, mask % 4, range(n))
                checked += n
    print("small supports", checked)
    # One defect centred on a subdivided rung of a long prism.
    bad = prism(18)
    bad[0].remove(18)
    bad[18].remove(0)
    path(bad, 0, 18, 2)
    bad.append(set())
    edge(bad, 36, 37)
    bad_centres = {x for x in range(len(bad)) if not common(bad, x)}
    assert bad_centres and len(ball(bad, bad_centres)) < len(bad)
    print("exception count, protected order", len(bad_centres), len(ball(bad, bad_centres)))
    rng = Random(104)
    old = new = plus = 0
    for g in [prism(15), bad, chorded(30), mixed(True), mixed(False), twos(3), cycle(8)]:
        size = len(g)
        classify(g, 0, range(size))
        for i in range(8):
            seed = {x for x in range(min(46, size)) if rng.randrange(3) <= i % 2}
            for positive in (False, True):
                a, b = check_selection(g, seed, i == 1, i % 3 == 0, positive)
                old += a
                if positive:
                    plus += b
                else:
                    new += b
    print("retained and added vertices tested, negative and positive", old, new, plus)


if __name__ == "__main__":
    main()
