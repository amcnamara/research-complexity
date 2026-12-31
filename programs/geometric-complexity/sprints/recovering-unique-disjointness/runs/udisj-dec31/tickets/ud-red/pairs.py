"""Small deterministic, integer checks. No optimization oracle is used."""
from itertools import combinations, product
from math import comb
from random import Random


def pairs(n):
    return list(combinations(range(n), 2))


def phi(wires):
    return sum((i + 1) * x for i, x in enumerate(sorted(wires)))


def level(u):
    return sum((4 * i + 3) * x for i, x in enumerate(sorted(u)))


def clique(edges, mask):
    return [int((mask >> i) & (mask >> j) & 1) for i, j in edges]


def signed_order(u):
    order = sorted(range(len(u)), key=lambda i: abs(u[i]))
    point = [0] * len(u)
    for rank, index in enumerate(order):
        point[index] = (4 * rank + 3) * (1 if u[index] >= 0 else -1)
    return point


def chains(k):
    parts = [[0]]
    for i in range(k):
        out = []
        for c in parts:
            out.append(c + [c[-1] | (1 << i)])
            if len(c) > 1:
                out.append([x | (1 << i) for x in c[:-1]])
        parts = out
    return parts


def raw(k):
    edges = pairs(k)
    parts = chains(k)
    assert len(parts) == comb(k, k // 2)
    assert sorted(x for c in parts for x in c) == list(range(1 << k))
    for c in parts:
        prices = [[-2 * x for x in clique(edges, a)] for a in c]
        q = signed_order([sum(z) for z in zip(*prices)])
        for w in prices:
            assert sum(x * y for x, y in zip(w, q)) == level(list(map(abs, w)))
    masks = [a for a in range(1 << k) if a.bit_count() == k // 2]
    rows = [clique(edges, a) for a in masks]
    for u, v in combinations(rows, 2):
        both = [x + y for x, y in zip(u, v)]
        loss = level(u) + level(v) - level(both)
        assert loss == 4 * (both.count(1) // 2) ** 2 >= 4 * (k // 2 - 1) ** 2
    return comb(len(masks), 2)


def relaxed(values, rng):
    # A true sort followed by an optional relaxing comparator on the extremes.
    b = sorted(values, reverse=True)
    error = rng.randrange(8)
    b[0] += error
    b[-1] -= error
    return b


def payment(k, rng):
    edges = pairs(k)
    d = [rng.randrange(8) for _ in edges]
    stars = [[] for _ in range(k)]
    for pair, weight in zip(edges, d):
        for i in pair:
            stars[i].append(weight)
    winners, dropped = [], []
    for star in stars:
        winner, *rest = relaxed(star, rng)
        dropped.extend(rest)
        winners.append(winner)
    b = relaxed(winners, rng)
    v = relaxed(b + dropped, rng)
    assert phi(v) - level(d) >= phi(b) - phi(winners)
    if sum(d) < sum(i * x for i, x in enumerate(b)):
        return 0
    for word in range(1 << k):
        score = sum(x for i, x in enumerate(winners) if word >> i & 1)
        score -= sum(x * y for x, y in zip(d, clique(edges, word)))
        assert score + level(d) <= b[0] + phi(v)
    return 1 << k


def two_levels(k, rng):
    edges = pairs(k)
    total = 0
    for a in range(1, 1 << k):
        support = clique(edges, a)
        for flips in range(1 << k):
            scale = 3
            d = [(scale + rng.randrange(11)) * x for x in support]
            signs = [1 - 2 * (((flips >> i) ^ (flips >> j)) & 1) for i, j in edges]
            w = [-x * y for x, y in zip(d, signs)] + [rng.randrange(-13, 14) for _ in range(3)]
            base = [max(-scale, min(x, scale)) for x in w]
            extra = [x - y for x, y in zip(w, base)]
            point = signed_order(w)
            for s in (w, base, extra):
                u = list(map(abs, s))
                assert sum(x * y for x, y in zip(s, point)) == level(u) == phi(u + u)
            for word in range(1 << k):
                y = word ^ flips
                t = (y & a).bit_count()
                score = scale * t - sum(x * z for x, z in zip(d, clique(edges, y)))
                assert score <= scale
                if t < 2:
                    assert scale - score == scale * (1 - t) ** 2
                total += 1
    return total


def exposure(n):
    # Each cross block sums to zero. Absolute values are all distinct.
    edges = pairs(n)
    weights = {}
    blocks = [(i, i + 1) for i in range(0, n - 1, 2)]
    for index, (a, b) in enumerate(combinations(blocks, 2)):
        for edge, c in zip(product(a, b), (1, 2, 4, -7)):
            weights[edge] = c * 8 ** index
    if n % 2:
        for i in range(n - 1):
            weights[i, n - 1] = 8 ** (len(edges) + i)
    penalty = 1 + sum(map(abs, weights.values()))
    single = [0] * n
    for index, (i, j) in enumerate(blocks):
        single[i] = single[j] = -(penalty + index)
        weights[i, j] = -2 * single[i]
    if n % 2:
        single[-1] = -penalty
    assert len({abs(weights[e]) for e in edges} - {0}) == len(edges)
    for bits in product((0, 1), repeat=n):
        score = sum(x * y for x, y in zip(bits, single))
        score += sum(weights[i, j] * bits[i] * bits[j] for i, j in edges)
        wins = all(bits[i] == bits[j] for i, j in blocks) and not (n % 2 and bits[-1])
        assert score <= 0 and (score == 0) == wins
    return 1 << n


if __name__ == "__main__":
    rng = Random(7391)
    print("pairs of middle rows", sum(raw(k) for k in range(4, 11)))
    print("relaxed columns", sum(payment(k, rng) for k in range(3, 7) for _ in range(1000)))
    print("complemented scores", sum(two_levels(k, rng) for k in range(2, 7)))
    print("exposure scores", sum(exposure(n) for n in range(2, 13)))
