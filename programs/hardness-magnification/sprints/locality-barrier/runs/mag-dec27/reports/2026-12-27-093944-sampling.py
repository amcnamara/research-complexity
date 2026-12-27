"""Finite checks for the two sampling transfers. Run with Python 3."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def shifted():
    vertices = range(4)
    # Multiplication table in the four-element field, addition is XOR.
    times = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
    count = 0
    for walk in product(vertices, repeat=4):
        for i, j in combinations(vertices, 2):
            pairs = Counter((walk[i] ^ times[a][i] ^ b, walk[j] ^ times[a][j] ^ b)
                            for a, b in product(vertices, repeat=2))
            assert len(pairs) == 16 and max(pairs.values()) == 1
            count += 1
    # One common shift on a constant path would hit a diagonal pair too often.
    assert sum((b, b) == (1, 1) for b in vertices) == 1
    return count


def adaptive():
    # Two stages of two layers. A uniform start followed by stay probability 3/4.
    # For density 1/2 the contraction is sqrt(5/8) < 4/5.
    paths = list(product(range(2), repeat=2))
    law = {x: Fraction(3 if x[0] == x[1] else 1, 8) for x in paths}
    rho = Fraction(4, 5)
    patterns = list(product([None, 0, 1], repeat=2))
    factors = {}
    for pattern in patterns:
        j = sum(z is not None for z in pattern)
        factors[pattern] = {
            x: p / rho**j if all(u != v for u, v in zip(x, pattern)) else 0
            for x, p in law.items()
        }
    stage = {a: sum(w.values()) for a, w in factors.items()}
    count = 0
    for a, w in factors.items():
        for policy in product(patterns, repeat=4):
            assert sum(w[x] * stage[b] for x, b in zip(paths, policy)) <= 1
            count += 1
    # A same-stage choice can always avoid the sampled point.
    assert sum(factors[(1-x[0], None)][x] for x in paths) > 1
    return count


def thinning():
    # Exhaust every undirected conflict graph on five sampled positions.
    edges = list(combinations(range(5), 2))
    for graph in range(1 << len(edges)):
        losses = 0
        for kept in range(32):
            deleted = 0
            for k, (i, j) in enumerate(edges):
                pair = (1 << i) | (1 << j)
                if graph >> k & 1 and (kept & pair) == pair:
                    deleted |= pair
            losses += deleted.bit_count()
        assert losses <= 16 * graph.bit_count()
    return 1 << len(edges)


if __name__ == "__main__":
    print("path and layer pairs", shifted())
    print("two-stage policies", adaptive())
    print("conflict graphs", thinning())
