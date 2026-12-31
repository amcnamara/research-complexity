"""Exact signed-edge comparisons, tie handling and exposed removal."""
from fractions import Fraction as F
from itertools import combinations, permutations, product


def value(word, weights, constant, mask, close):
    i, r, s, y = word
    v = mask * i - constant - weights[0] * r - weights[1] * s
    return v ** 2 if close else v * (v + 1) // 2 - v * y


def signed_score(pair, signs, weights, constant, mask, close):
    # Four times the Walsh coefficient of this pair, by direct evaluation.
    total = 0
    for z in product((-1, 1), repeat=4):
        bits = tuple((1 - a * b) // 2 for a, b in zip(z, signs))
        total += value(bits, weights, constant, mask, close) * z[pair[0]] * z[pair[1]]
    assert total % 4 == 0
    return total // 4


def reversal():
    n, count = 8, 0
    for a, b in product(range(-3, 4), repeat=2):
        for c in range(-6, 7):
            if not set(range(3)) <= {c, c + a, c + b, c + a + b}:
                continue
            assert 1 <= abs(a) <= 2 and 1 <= abs(b) <= 2
            for signs, close in product(product((-1, 1), repeat=4), (False, True)):
                f = 2 if close else 1
                for mask in (0, 1):
                    score = lambda pair: signed_score(pair, signs, (a, b), c, mask, close)
                    rs, ri = score((1, 2)), score((1, 0))
                    assert rs == f * a * b * signs[1] * signs[2]
                    assert ri == -f * a * mask * signs[1] * signs[0]
                    gap = abs(rs) - 2 * n * abs(ri)
                    assert (1 - 2 * mask) * gap >= f
                    count += 1
    return count


def swap():
    # Old faces fix all ranks outside the tie. Include an unrelated tied atom.
    count = 0
    for other in range(-2, 6):
        prices = [(1, 0, other), (1, 4, other)]
        ranks = list(permutations((2, 3, 4)))
        costs = [[sum(a * b for a, b in zip(w, z)) for z in ranks] for w in prices]
        for first, last in permutations(costs):
            gaps = [f - min(first) for f, l in zip(first, last) if l == min(last)]
            assert min(gaps) >= 1 and F(sum(gaps), len(gaps)) >= 1
            count += len(gaps)
    return count


def dense_pin():
    # Label order u, v, i, s. The price pins only the spare s to zero.
    words = list(product((0, 1), repeat=4))

    def cost(x):
        u, v, i, s = x
        return s * (1 + u + 2 * v + 3 * i)

    assert {x for x in words if cost(x) == 0} == {x for x in words if not x[3]}
    for anchor, signs in product((-1, 1), product((-1, 1), repeat=3)):
        star = (anchor + F(signs[0], 8), F(signs[1], 8), F(signs[2], 8))
        # Coordinates ui, uv, us. Only the last has nonzero price.
        assert star[2] != 0
    for mate in (1, 2):
        for flips in product((-1, 1), repeat=4):
            # Project the price onto the signed pair using all cube words.
            coefficient = sum(
                cost(x) * flips[0] * flips[mate] * (1 - 2 * x[0]) * (1 - 2 * x[mate])
                for x in words
            )
            assert coefficient == 0


def count_face(n):
    b = n.bit_length()
    k = n - b
    cap = 2 ** b - 1
    u = (k - cap,) + (-1,) * k + tuple(2 ** i for i in range(b))
    base = 64 * n * (cap + 1) + 1
    v = tuple(base ** i for i in range(n + 1))
    den = base * sum(v)
    prices = {
        scale * (2 * den * u[i] * u[j] + u[i] * v[j] + v[i] * u[j])
        for i, j in combinations(range(n + 1), 2)
        for scale in (4, -4, 8 * n, -8 * n)
    }
    assert len(prices) == 2 * n * (n + 1) and 0 not in prices
    if n > 14:
        return 0
    winners = set()
    for bits in product((0, 1), repeat=n):
        z = (1,) + tuple(1 - 2 * t for t in bits)
        x = sum(a * t for a, t in zip(u, z))
        h = sum(a * t for a, t in zip(v, z))
        score = den * x * x + x * h
        assert score >= 0
        valid = sum(bits[:k]) == sum(t << i for i, t in enumerate(bits[k:]))
        assert (score == 0) == valid
        if valid:
            assert bits[:k] not in winners
            winners.add(bits[:k])
    assert len(winners) == 2 ** k
    return 2 ** n


if __name__ == "__main__":
    dense_pin()
    print("Dense perturbation fixed. Both free signed pairs tie.")
    print("Signed comparisons and optimal swaps", reversal(), swap())
    print("Binary words at the count face", sum(count_face(n) for n in range(4, 15)))
    for n in (16, 31, 32, 64, 95):
        count_face(n)
    print("All signed atom scores distinct through the extra size checks.")
