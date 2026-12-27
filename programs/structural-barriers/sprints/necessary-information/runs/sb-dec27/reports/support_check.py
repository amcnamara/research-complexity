"""Finite controls for the supervisor's support refinement, independent of costs."""

from itertools import combinations, product


def test_domains():
    # Column (y,z) is a subset of the two suppliers, encoded as a mask.
    tags = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 1, 2)]
    totals = [0] * 4
    tests = 0
    for masks in product(range(4), repeat=6):
        edges = {
            (i, j)
            for i, j in combinations(range(3), 2)
            for z in range(2)
            if (a := masks[2 * i + z]) and (b := masks[2 * j + z]) and a != b
        }
        best = 4
        for tag in tags:
            proper = all(tag[i] != tag[j] for i, j in edges)
            exact = True
            for z, color in product(range(2), set(tag)):
                group = [i for i in range(3) if tag[i] == color]
                # Project onto (color,z), then multiply by the active observer set.
                projected = 0
                for i in group:
                    projected |= masks[2 * i + z]
                for i in group:
                    original = masks[2 * i + z]
                    if (projected if original else 0) != original:
                        exact = False
            assert proper == exact
            if exact:
                best = min(best, len(set(tag)))
            tests += 1
        assert best <= 3
        totals[best] += 1
    print("domain/partition tests", tests, "minimum colors 1,2,3", totals[1:])


def test_paired_words(n):
    words = list(product(range(2), repeat=n))
    # Fixed row. Different observer words have incompatible supports at some bit.
    for v, w in combinations(words, 2):
        assert any({x for x in words if x[0] == v[i]} !=
                   {x for x in words if x[0] == w[i]} for i in range(n))
    tests = 0
    for x, other in combinations(words, 2):
        u = next(j for j in range(n) if x[j] != other[j])
        # A merged first message would have to support these demands jointly.
        for v, w in combinations(words, 2):
            def demands(table):
                return {(i, table[i]) for i in range(n) for a in (x, other)
                        if a[u] == table[i]}

            assert any((i, 1 - bit) in demands(w) for i, bit in demands(v))
            tests += 1
    print("word length", n, "merged supplier pair/observer pair tests", tests)


if __name__ == "__main__":
    test_domains()
    for length in range(1, 5):
        test_paired_words(length)
