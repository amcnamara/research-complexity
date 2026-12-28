"""Exact checks of projection slack and adverse tests. Only the standard library."""

from fractions import Fraction as F
from itertools import combinations, product


def nonempty_subsets(items):
    for size in range(1, len(items) + 1):
        yield from combinations(items, size)


def budgets():
    for j in range(128):
        b = 2**j
        r = 2**16 * b**3
        assert r == 2 ** (16 + 3*j)  # length of coordinate name
        # Divide the upper bound on 2 p'/r by w^(3/4)/2 and take fourth powers.
        assert F(4, r)**4 * (4*r*b)**3 == F(1, 4)
        assert 4*r*b == 2**18 * b**4  # fourth power of scale in cost transfer
    return 128


def pairs():
    # Allow arbitrary dependence on a second coordinate and include a dummy.
    h = 5
    words = tuple(product(range(h + 1), range(2)))
    edges = tuple(combinations(range(h), 2))
    cases = 0
    for left in nonempty_subsets(words):
        values = {x for x, _ in left}
        right = [e for e in edges if values <= set(e)]
        assert len(right) <= h - 1
        assert sum(values == set(e) for e in right) <= 1
        for e in edges:
            if e not in right:
                continue
            for u, v in product(range(2), repeat=2):
                hits = int((e[0], u) in left) + int((e[1], v) in left)
                assert hits <= 1 + int(values == set(e))
                cases += 1
    return cases


def indexing():
    cases = 0
    for h in (2, 3, 4):
        rows = range(3)
        words = tuple(product(range(h), repeat=3))
        for right in nonempty_subsets(tuple(product(rows, range(h)))):
            s = len(right)
            count = sum(all(word[j] == v for j, v in right) for word in words)
            assert F(count, len(words)) <= F(1, h**s)
            if s >= 2:
                assert F(s * count, len(words)) <= F(2, h**2)
            cases += 1
    return cases


def colors():
    # Include even the empty-side cuts when checking the upper bound on load.
    cases = 0
    for n in (4, 6, 8):
        color = range(n)
        cuts = [(set(t), F(16, 3) * F(3, 4)**len(t) * F(1, 4)**(n-len(t)))
                for size in range(n+1) for t in combinations(color, size)]
        assert sum(a for _, a in cuts) == F(16, 3)
        for v in color:
            assert sum(a for t, a in cuts if v not in t) == F(4, 3)
            for u in color:
                assert sum(a for t, a in cuts if u in t and v not in t) == int(u != v)
                cases += 1
    return cases


if __name__ == "__main__":
    print("budgets", budgets(), "pair contributions", pairs(),
          "indexing right sides", indexing(), "color incidences", colors())
