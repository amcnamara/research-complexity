"""Quotient of the actual shared-D matrix for the field.py fixture."""

from itertools import combinations, product


def primes(rows):
    out = set()
    for row in rows:
        union = 0
        for other in rows:
            if row != other and other & ~row == 0:
                union |= other
        if row != union:
            out.add(row)
    return out


def check():
    q, k = 13, 3
    groups = [range(3*i, 3*i + 3) for i in range(k)]
    fits = []
    for a, b in product(range(q), repeat=2):
        colors = [((a + b*x) % q) % (k - 1) for x in range(k*k)]
        if all(any(colors[i] != colors[j] for i, j in product(g, h))
               for g, h in combinations(groups, 2)):
            fits.append(q*a + b)
    # A given fit can occur by using its own data and two markers.
    # A transversal clique witnesses no fit, with either selector.
    types = list(product((0, 1), [None] + fits))
    rows = []
    for sel, p in types:
        r = 0
        for j, (other, u) in enumerate(types):
            entry = (sel or other) and (p is None or p != u)
            if entry:
                r |= 1 << j
        rows.append(r)
    cols = [sum(((r >> j) & 1) << i for i, r in enumerate(rows))
            for j in range(len(types))]
    assert rows == cols
    expected = {row for row, (_, p) in zip(rows, types) if p is not None}
    assert len(set(rows)) == len(types) and primes(rows) == primes(cols) == expected

    # Union the rectangles of an explicit binary inequality cover.
    rectangles = []
    for axis in (0, 1):
        selector = {i for i, (s, _) in enumerate(types) if s}
        all_idx = set(range(len(types)))
        nofit = {i for i, (_, p) in enumerate(types) if p is None}
        tests = [(nofit, all_idx), (all_idx, nofit)]
        for bit in range((q*q - 1).bit_length()):
            parts = [{i for i, (_, p) in enumerate(types)
                      if p is not None and (p >> bit) & 1 == b} for b in range(2)]
            tests.extend([tuple(parts), tuple(reversed(parts))])
        for pair in tests:
            left, right = pair
            if axis == 0:
                left = left & selector
            else:
                right = right & selector
            if left and right:
                rectangles.append((left, sum(1 << j for j in right)))
    covered = [0] * len(rows)
    for left, right in rectangles:
        for i in left:
            covered[i] |= right
    assert covered == rows

    # Each transversal clique occupies a different diagonal position
    # in the guard-zero test. A collision means two touched vertices
    # in a common class. Use the same two marker slots and selector one.
    cliques = [set(vertices) for vertices in product(*groups)]
    for i, x in enumerate(cliques):
        for j, y in enumerate(cliques):
            collision = any(len(set(g) & (x | y)) > 1 for g in groups)
            assert (not collision) == (i == j)
    print("fits, types, primes each way, rectangles, low diagonal",
          len(fits), len(rows), len(expected), len(rectangles), len(cliques))


if __name__ == "__main__":
    check()
