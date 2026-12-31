"""Finite checks of price identities used for the support lower bound."""
from fractions import Fraction
from itertools import combinations, product


def check(u):
    # Label zero is the root. Label one is the selector.
    n = u + 1
    a = (0, 1) + (-1,) * u
    edges = list(combinations(range(n + 1), 2))
    row = {(i, j): a[i] * a[j] if i else -sum(a) * a[j] for i, j in edges}
    weights = [row[edge] for edge in edges]
    assert sum(map(abs, weights)) == (u - 1) * (u + 1) + u * (u + 1) // 2
    q = 1 << n.bit_length()
    assert n + 1 <= q < 2 * (n + 1)
    for i, j in edges:
        assert sum((-1) ** ((mask & (i ^ j)).bit_count())
                   for mask in range(1, q)) == -1
    values = []
    for bits in product((0, 1), repeat=n):
        word = (0,) + bits
        score = sum(coeff * (word[i] ^ word[j]) for (i, j), coeff in row.items())
        assert score == -(bits[0] - sum(bits[1:])) ** 2
        values.append(score)
    assert max(values) == 0 and min(values) == -(u ** 2)
    center = Fraction(-sum(values), len(values))
    assert center == Fraction(u * u - u + 2, 4) == Fraction(-sum(weights), 2)
    # For a switched row, changing variables permutes the cut words.
    if u <= 5:
        for shift in range(len(values)):
            assert max(values[shift ^ i] - values[shift]
                       for i in range(len(values))) == -values[shift]
    return len(values), len(edges)


if __name__ == "__main__":
    counts = [check(u) for u in range(1, 13)]
    print("u = 1..12:", sum(x for x, _ in counts), "words,",
          sum(y for _, y in counts), "edge identities")
