"""Order and sign checks for balance.md."""

from itertools import combinations
from math import gcd

from blocks import cycle, disjoint, edge, theory, witnesses
from torus import switched


def isolated_edges(g, x):
    return len(g[x]) == 1 and len(g[next(iter(g[x]))]) == 1


def has_leaf(g, x):
    return any(len(g[y]) == 1 for y in g[x])


def triangle(g, x):
    return any(g[x] & g[y] for y in g[x])


def accept(g, x):
    # P and not saturation, H has the negative answer.
    return (not g[x] or has_leaf(g, x) or triangle(g, x)) and not witnesses(g, x)


def score(g):
    live = sum(1 - 2*accept(g, x) for x in range(len(g)) if g[x])
    return live, sum(accept(g, x) for x in range(len(g))), len(g)


def two_isolates():
    h = cycle(8)
    h.append(set())
    edge(h, 0, 8)
    link = [{1}, {0}]
    extra = disjoint(cycle(3), cycle(10), *([link] * 7))
    one = disjoint(h, extra, [set(), set()])
    double = disjoint(switched(h, 0, 1), extra, extra, [set(), set()])
    assert score(one) == (2, 19, 38)
    assert score(double) == (0, 38, 74)
    for i in range(36):
        books = [{}, {}, {}]
        j = i if i < 9 else i + 9
        assert theory(one, i, books) == theory(double, j, books)
        assert (accept(one, i) != accept(double, j)) == (i == 0)
    print("live score, accepts, size", score(one), score(double))


def residues():
    # Local negative answer exactly on isolated edges. The extra bit is false there.
    step = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            g = [set() for _ in range(n)]
            for i, (a, b) in enumerate(pairs):
                if mask & (1 << i):
                    edge(g, a, b)
            if max(map(len, g)) > 3:
                continue
            step = gcd(step, sum(isolated_edges(g, x) for x in range(n)))
    assert step == 2
    tested = 0
    for n in range(48, 501, 4):
        for i in range(4):
            tail = n//2 - i
            lengths = [9] * (tail//9-1) + [9+tail % 9]
            g = disjoint([set() for _ in range(i)], *([[{1}, {0}]] * (n//4)),
                         *(cycle(j) for j in lengths))
            assert sum(not ns for ns in g) == i and n == len(g)
            assert sum(isolated_edges(g, x) and not witnesses(g, x)
                       for x in range(n)) * 2 == n
            tested += 1
    print("gcd", step, "balanced graphs", tested)


def promotion():
    # The one port of mixed(True) is itself successful. Its neighbours'
    # other witnesses suffice when this contact stops being an endpoint.
    from blocks import mixed, population
    g = disjoint(mixed(True), mixed(True))
    assert population(g) == (60, 0, 2, 0)
    edge(g, 30, 61)
    assert population(g) == (62, 0, 0, 0)


if __name__ == "__main__":
    two_isolates()
    residues()
    promotion()
