"""The two ordinary supports and the exceptional reroutings in boundary.md."""

from blocks import attach, cycle, disjoint, edge, layers, path, theory, witnesses
from exceptions import common


def uniform(n):
    g = cycle(n)
    for x in range(0, n, 2):
        edge(g, x, (x + 5) % n)
    return g


def adjust(yes):
    g = cycle(6)
    if yes:
        path(g, 0, 1, 7)
    for x in range(len(g)):
        if x not in (3, 9) and len(g[x]) == 2:
            attach(g, x)
    return g


def hub(spare):
    # The old six-cycle has poles 0 and 3. A new path goes through site 7.
    g = cycle(6)
    path(g, 2, 4, 4)
    if spare:
        attach(g, 3)
    return g


def twins(shared):
    g = [set() for _ in range(6)]
    for x in (0, 1):
        for j in (2, 3, 4):
            edge(g, x, j)
    if shared:
        g.append(set())
        edge(g, 2, 6)
        edge(g, 3, 6)
        path(g, 6, 5, 2)
    else:
        for j in (2, 3):
            path(g, j, 5, 3)
    path(g, 4, 5, 3)
    return g


def check_class(g):
    for r, a in enumerate(g):
        assert 2 <= len(a) <= 3 and r not in a and all(r in g[x] for x in a)
        b = layers(g, r, 2)[2]
        assert not any(g[x] & a for x in a) and not any(g[x] & b for x in b)
        if len(a) == 2:
            assert all(len(g[x] & a) == 1 for x in b)


def main():
    for i in range(4):
        iso = [set() for _ in range(i)]
        books = [{}, {}, {}]
        h = theory(disjoint(iso, cycle(25)), i, books)
        j = theory(disjoint(iso, uniform(16), cycle(25)), i, books)
        assert h != j
        for n in (16, 18, 24, 26):
            g = uniform(n)
            check_class(g)
            test = disjoint(g, cycle(25), iso)
            for r in range(n):
                assert theory(test, r, books) == j
                assert bool(witnesses(g, r)) == (n < 24)
                assert witnesses(g, r, 3)
            if i == 0:
                print("uniform", n, "fourth-layer count", n if n < 24 else 0)
        for yes in (False, True):
            g = adjust(yes)
            check_class(g)
            test = disjoint(g, iso)
            assert theory(test, 0, books) == j and bool(witnesses(g, 0)) == yes
            assert all(common(g, r) for r in range(1, len(g)))
            assert all(theory(test, r, books) == h for r in range(1, len(g)))
            if i == 0:
                print("one J", len(g), "bit", yes)
    for spare in (False, True):
        g = hub(spare)
        check_class(g)
        assert witnesses(g, 0) == {7}
        assert witnesses(g, 3, 3) == {0, 7}
        assert layers(g, 0, 2)[2] <= g[3]
        g = twins(spare)
        check_class(g)
        assert g[0] == g[1] and (g[2] == g[3]) == spare
        assert witnesses(g, 0) == witnesses(g, 1) == {5}
    for yes, n in [(True, 16), (False, 24)]:
        correction = len(adjust(yes))
        for i in range(4):
            for negative_isolate in (False, True):
                for order in range(22000, 22000 + 2*n, 2):
                    target = order//2 - (i if negative_isolate else 0)
                    count, rem = divmod(target, n)
                    assert order - i - count*n - correction*rem >= 9
    print("coverage and twin cases passed, residue thresholds passed")


if __name__ == "__main__":
    main()
