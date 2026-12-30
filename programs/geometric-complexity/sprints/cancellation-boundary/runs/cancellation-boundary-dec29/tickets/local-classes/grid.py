"""Finite arithmetic controls for grid.md. Only fixed small matching instances."""

from collections import Counter
from itertools import combinations, product
from math import factorial

from branches import read


def dot(x, p):
    return sum(a*b for a, b in zip(x, p, strict=True))


def axes():
    words = list(product((0, 1), repeat=2))
    count = 0
    equality = 0
    for a, *s in product(range(-2, 3), repeat=5):
        if not a:
            continue
        levels = [2*max(max(abs(a+s[2*j+c]), abs(s[2*j+1-c])) for j, c in enumerate(w))
                  for w in words]
        assert sum(g < abs(a) for g in levels) <= 1
        equality += sum(g <= abs(a) for g in levels) > 1
        count += 1
    assert equality
    print("axis tables", count, "failures with strict large-axis test", equality)


def price(word, x, y, m, p):
    row = [p+m*sum(x)]
    for j, b in enumerate(word):
        for c in (0, 1):
            row.extend((m*(x[j] if c == b else -1-y[j]), 0, 0))
        row.append(0)
    return row


def grids():
    words = list(product((0, 1), repeat=2))
    r, budget = 5, 3
    # A path test uses one old indicator, with both boundary states.
    m = 5*r
    varying = [read(0, w) for w in words]
    used = read(1, words[0])
    normals = [[a-b for a, b in zip(used, y)] for y in varying]
    biases = (-2*m, -3*m, -4*m)
    probes = list(range(-r, r+1))
    surviving = 0
    grid = list(product(range(budget+1), repeat=4))
    for g in grid:
        x, y = g[:2], g[2:]
        rows = [price(words[-1], x, y, m, p) for p in probes]
        for p, scores in zip(probes, rows):
            assert dot(used, scores) == m*sum(x)+p
            assert dot(varying[-1], scores) == m*sum(x)
            assert all(dot(z, scores) <= m*sum(x)-m for z in varying[:-1])
        # The fourth difference would still see a varying input. The first
        # three, including their original offsets, avoid this word jointly.
        assert [dot(normals[-1], w) for w in rows] == probes
        tests = [[dot(v, w)+bias for w in rows] for v, bias in zip(normals, biases)]
        if all(min(t) > 0 or max(t) < 0 for t in tests):
            surviving += 1
    assert len(grid) > surviving >= (budget+1)**3
    print("grid", len(grid), "safe", surviving, "connector probes", len(probes))


def square():
    square_points = [(1, 0, 0, 1), (0, 1, 1, 0)]
    w = (1, 0)
    patterns = {read(0, v) for v in product((0, 1), repeat=2)}
    full = [(x, z) for x in square_points
            for z in product(*({read(1, w)} if b else patterns for b in x))]
    assert len(full) == 32
    for p in product((-5, 0, 5), repeat=4):
        scores = [price(w, (j, 3-j), (j % 2, 1), 100, p[j]) for j in range(4)]
        table = [(sum(dot(b, t) for b, t in zip(z, scores)), x, z) for x, z in full]
        best = max(dot(x, p) for x in square_points)
        assert max(a for a, _, _ in table) == best+1200
        assert {(x, z) for a, x, z in table if a == best+1200} == {
            (x, tuple(read(b, w) for b in x)) for x in square_points if dot(x, p) == best}
    print("masked square", len(full), "matchings", 81, "tie probes")


def slice_test():
    # All matchings on four labels as restrictions of perfect matchings on eight.
    edges = list(combinations(range(4), 2))
    points = [x for x in product((0, 1), repeat=6)
              if all(sum(a for a, e in zip(x, edges) if i in e) <= 1 for i in range(4))]
    assert len(points) == 10
    counts = Counter()
    for selected in combinations(combinations(range(8), 2), 4):
        if len({a for edge in selected for a in edge}) == 8:
            counts[tuple(int(edge in selected) for edge in edges)] += 1
    assert set(counts) == set(points) and sum(counts.values()) == 105
    for x, count in counts.items():
        j = sum(x)
        assert count == factorial(4) // (2**j * factorial(j))
    print("terminal projection", sum(counts.values()), "completions", sorted(counts.values()))
    q, d = 4, len(edges)
    t = 16*q*(d+1)
    # The sampled prices are T times a ternary vector. The slopes below
    # are in units of 1/T. The tilted pieces meet the error bound sharply
    # at sign vectors and every slope coordinate misses by exactly 2/T.
    signs = {x: tuple(2*a-1 for a in x) for x in points}
    pieces = [(tuple(t*a for a in x), -1) for x in points]
    for x in points:
        v = tuple(t*a+2*s for a, s in zip(x, signs[x]))
        pieces.append((v, 1-2*d))
    for p in product((-1, 0, 1), repeat=d):
        target = max(t*dot(p, x) for x in points)
        envelope = max(dot(v, p)+c for v, c in pieces)
        assert abs(target-envelope) <= 1
    for x in points:
        p = signs[x]
        best = max(dot(v, p)+c for v, c in pieces)
        assert best == t*dot(x, p)+1
        for v, c in pieces:
            if dot(v, p)+c == best:
                assert c >= -1-2*d and all(abs(z-t*a) == 2 for z, a in zip(v, x))
                assert all(0 <= t*a <= z+2 for z, a in zip(v, x))
    # For each piece the projected nonnegative box has largest corner v+2.
    for v, c in pieces:
        assert c >= -1-2*d
        for p in product(range(3), repeat=d):
            top = max(dot(x, p) for x in points)
            assert 2*q*dot(tuple(z+2 for z in v), p) <= (2*q+1)*t*top
    print("slice", len(points), "vertices", len(pieces), "pieces", 3**d, "signed probes")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    axes()
    grids()
    square()
    slice_test()
