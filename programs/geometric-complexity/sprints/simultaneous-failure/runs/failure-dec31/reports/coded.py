"""Exact small checks of subset encoding, calibrated zeros and two-draw transfer."""
from fractions import Fraction
from itertools import product


def encoding(n=3):
    choices = list(product(range(2), repeat=n))
    matrices = list(product(choices, repeat=n))
    # Test every nonzero balanced ternary column against every prescribed value.
    vectors = [v for v in product((-1, 0, 1), repeat=n) if any(v) and sum(v) == 0]
    for v in vectors:
        counts = {}
        for rows in matrices:
            out = tuple(sum(a * b for a, b in zip(w, v)) for w in rows)
            counts[out] = counts.get(out, 0) + 1
        assert max(counts.values()) * 2 ** n <= len(matrices)
    return len(matrices) * len(vectors)


def masks(n=2):
    words = list(product(range(n), repeat=3))
    positions = list(product(range(n), repeat=2))
    labels = list(product(range(2), repeat=n))

    def loss(e, s, w):
        j, a, b = w
        h, k = e
        x, y = int(h == a), int(k == b)
        v = x * y + s[j] * (1 - x - y)
        assert v == (x - s[j]) * (y - s[j])
        return v

    def opposite(s):
        return tuple(1 - z for z in s)

    # Negative diagnostic points are arbitrary signed combinations of two words.
    trials = 0
    for z, w in product(words, repeat=2):
        for e in positions:
            scores = {(s, i): i * loss(e, s, z) + (1 - i) * loss(e, s, w)
                      for s in labels for i in range(-1, 3)}
            low = {s: min(scores[s, i] for i in range(-1, 3)) for s in labels}
            d = {(s, i): x - low[s] for (s, i), x in scores.items()}
            for i, j, s, t in product(range(-1, 3), range(-1, 3), labels, labels):
                assert scores[s, i] + scores[opposite(s), i] == (
                    scores[t, i] + scores[opposite(t), i])
                for eps in (Fraction(1, 4), 1, 2):
                    if (d[s, i] + d[opposite(s), i] <= eps and
                            d[t, j] + d[opposite(t), j] <= eps):
                        assert d[s, j] + d[opposite(s), j] <= 2 * eps
                trials += 1
    return trials


if __name__ == "__main__":
    print("encoded columns", encoding())
    print("transfer cases", masks())
