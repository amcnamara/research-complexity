"""Exact finite checks for the two representatives and the cut rows. Run with Python 3."""
from fractions import Fraction
from itertools import combinations, product


def rows(g):
    """All test rows with 3g+3 labels and one reference zero."""
    variables = range(g)
    ones = set(range(g, 2 * g))
    for bits in product(range(2), repeat=g):
        chosen = {i for i in variables if bits[i]}
        vertices = chosen | ones | set(range(2 * g, 3 * g + 2 - len(chosen)))
        assert len(vertices) == 2 * (g + 1) and 3 * g + 2 not in vertices
        yield chosen, list(combinations(sorted(vertices), 2))


def balance(g):
    for chosen, edges in rows(g):
        for bits in product(range(2), repeat=g):
            active = {i for i in range(g) if bits[i]}
            high = active | set(range(g, 2 * g))
            crossing = sum((i in high) != (j in high) for i, j in edges)
            assert (g + 1) ** 2 - crossing == (1 - len(active & chosen)) ** 2
    return 4**g


def representatives():
    # Two labels of opposite signs per group. Retain one physical edge per
    # group pair. Its projected coordinate is x for equal signs, z-x otherwise.
    g = 2
    pairs = list(combinations(range(3 * g + 3), 2))
    cases = 0
    for flip in (set(), set(pairs), set(pairs[1::2])):
        # Three heights. The middle height can maximize. Only the extremes
        # may be used as representatives. Variation lives on two edges.
        for deltas in product((-1, 0, 1), repeat=6):
            points = []
            for i, z in enumerate((-7, 2, 15)):
                error = dict(zip(pairs[:2], deltas[2*i:2*i+2]))
                x = {e: z * int(e in flip) + Fraction(error.get(e, 0), 64) for e in pairs}
                y = [z - x[e] if e in flip else x[e] for e in pairs]
                assert sum(t*t for t in y) <= Fraction(3, 4096)
                points.append((z, x))
            for _, edges in rows(g):
                slope = len(flip.intersection(edges)) - (g + 1) ** 2
                scores = [sum(x[e] for e in edges) - z * (g + 1) ** 2 for z, x in points]
                gap = max(scores) - scores[-1 if slope >= 0 else 0]
                assert 0 <= gap <= Fraction(6, 64) < 1
                cases += 1
    return cases


if __name__ == "__main__":
    print(sum(balance(g) for g in range(1, 6)), "balanced row-column pairs")
    print(representatives(), "tilted representative tests")
