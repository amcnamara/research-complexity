"""Integer overlap tests for the sparse-change lemma in the third hourly review."""
from itertools import product
from math import comb


def check(q, n, k):
    words = list(product(range(q), repeat=n))
    zero = words[0]
    ball = [u for u in words if sum(v != 0 for v in u) <= k]
    size = sum(comb(n, j) * (q - 1) ** j for j in range(k + 1))
    assert size == len(ball)

    def translate(x, u):
        return tuple((v + w) % q for v, w in zip(x, u))

    shifts = [[translate(x, u) for x in words] for u in ball]
    assert all(sorted(xs) == words for xs in shifts)

    def bound(joint, model):
        left = dict.fromkeys(words, 0)
        right = left.copy()
        bad = 0
        for x, y, w in joint:
            left[x] += w
            right[y] += w
            if sum(v != z for v, z in zip(x, y)) > k:
                bad += w
        # Probabilities have a common denominator, even for unequal input totals.
        a, b = sum(left.values()), sum(model.values())
        assert a > 0 and b > 0
        overlap = sum(min(right[y] * b, a * model[y]) for y in words)
        terms = [sum(min(left[x] * b, a * model[y]) for x, y in zip(words, ys))
                 for ys in shifts]
        assert overlap <= bad * b + sum(terms) <= bad * b + size * max(terms)
        return overlap, bad * b, sum(terms), size * max(terms)

    uniform = {x: int(x in ball) for x in words}
    point = [(zero, y, 1) for y in ball]
    assert bound(point, uniform) == (size**2, 0, size**2, size**2)
    # The second outcome, the offset and its weight may all depend on the first.
    joint = [(x, translate(x, ball[(i*i + j) % size]), (i + 3*j) % 7 + 1)
             for i, x in enumerate(words) for j in range(3)]
    joint += [(x, translate(x, (1,) * n), 1) for x in words[::5]]
    for i in range(17):
        bound(joint, {x: (j*j + i*j + 1) % 13 for j, x in enumerate(words)})
    if k < n:
        # Dropping the tail charge fails even for deterministic measures.
        far = (1,) * n
        assert bound([(zero, far, 1)], {x: int(x == far) for x in words}) == (1, 1, 0, 0)
    print(f"q={q} n={n} k={k} offsets={size} passed")


if __name__ == "__main__":
    for alphabet in (2, 3):
        for radius in range(5):
            check(alphabet, 4, radius)
