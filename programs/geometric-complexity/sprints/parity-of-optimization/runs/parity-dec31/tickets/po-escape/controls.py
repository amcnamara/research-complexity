"""Small exact controls. No optimization oracle or data from another run."""

from itertools import combinations, combinations_with_replacement, permutations, product


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def test_triple():
    # For every nonempty subset of a binary 3-cube, list all alternatives,
    # including doubles. At most one member can survive the inside condition.
    cube = list(product(range(2), repeat=3))
    checked = 0
    for k in range(1, len(cube) + 1):
        for a in combinations(cube, k):
            c = {plus(plus(x, y), z) for x, y, z in product(a, repeat=3)}
            counts = {}
            for x, y in combinations_with_replacement(c, 2):
                s = plus(x, y)
                counts[s] = counts.get(s, 0) + 1
            possible = [x for x in c if counts[plus(x, x)] == 1]
            assert all(counts[plus(x, y)] > 1 for x, y in combinations(possible, 2))
            checked += 1
    return checked


def test_box_and_star(d):
    box = set(product(range(3), repeat=d))
    residues = {tuple(a % 2 for a in v) for v in box}
    assert len(residues) == 2**d
    extremes = set(product((0, 2), repeat=d))
    for v in box - extremes:
        i = v.index(1)
        lo = v[:i] + (0,) + v[i + 1:]
        hi = v[:i] + (2,) + v[i + 1:]
        assert lo in box and hi in box and plus(lo, hi) == plus(v, v)
    assert all(not any(a % 2 for a in v) for v in extremes)
    directions = set()
    for w in product((-1, 1), repeat=d - 1):
        v = tuple(int(a > 0) for a in w)
        first = sum(max(0, a) for a in w)
        assert first == sum(a * b for a, b in zip(w, v, strict=True))
        directions.add((1,) + v)
    assert len(directions) == 2**(d - 1)
    return len(residues), len(extremes), len(directions)


def test_matching():
    # Two disjoint 2-by-2 swaps in K4,4. The two diagonals have equal sums.
    rows = [(0, 1, 2, 3), (1, 0, 3, 2), (0, 1, 3, 2), (1, 0, 2, 3)]
    assert len(set(rows)) == 4 and set(rows) <= set(permutations(range(4)))
    a, b, c, d = [tuple(int(p[i] == j) for i, j in product(range(4), repeat=2))
                  for p in rows]
    assert plus(a, b) == plus(c, d)
    assert plus(a, b) != plus(a, a)


if __name__ == "__main__":
    print("Triple sets checked", test_triple())
    print("Box residues, even vertices, star directions", test_box_and_star(7))
    test_matching()
    print("Matching collision verified")
