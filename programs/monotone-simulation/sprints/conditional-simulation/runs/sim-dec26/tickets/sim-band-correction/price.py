"""Finite controls for the price of the links between successive swaps."""
from itertools import permutations, product
from math import ceil, exp, fsum, log2, sqrt
from random import Random

R_STAR = 3 - 2 * sqrt(2)
EPS = 1e-10


def posterior_checks():
    # A single observed context can have an arbitrary posterior on the roles.
    rng = Random(261226)
    counts = [0, 0, 0]
    cases = 0
    for p in [2, 3]:
        b = p**3
        maps = [pi for pi in permutations(range(b), p)
                if len({j // p for j in pi}) == p]
        q = 1 / len(maps)
        assert len(maps) * 2 >= b**p
        for concentration, K in product([1, 4, 9, 50], [2, 4, 9, 16]):
            for _ in range(3):
                raw = [rng.random()**3 / (pi[0] + 1)**concentration for pi in maps]
                norm = fsum(raw)
                post = [a / norm for a in raw]
                info = fsum(a * log2(a / q) for a in post if a)
                probs = [0.] * b
                for pi, a in zip(maps, post):
                    probs[pi[0]] += a
                heavy = {j for j, a in enumerate(probs) if K * a >= 1}
                assert len(heavy) <= K
                light, hit, marks, price = [], [], [], []
                for pi in maps:
                    lam = sum(probs[j] for j in pi if j not in heavy)
                    x = sum(probs[j] for j in pi)
                    g = max(0, 1 - x) * rng.random()**15
                    cost = 3 if pi[0] in heavy or g >= 1 / K else (
                        2 if any(j in heavy for j in pi) else 0)
                    light.append(lam)
                    hit.append(x)
                    marks.append(g)
                    price.append(cost)
                    counts[[0, 2, 3].index(cost)] += 1
                moment = q * fsum(p**(K * l) for l in light)
                assert moment <= 2 * exp(K / p) + EPS
                loss_light = fsum(a * l for a, l in zip(post, light))
                assert K * log2(p) * loss_light <= info + log2(moment) + EPS
                mean = fsum(a * c for a, c in zip(post, price))
                null = q * fsum(marks)
                for base in [1.2, 2, p, p**2]:
                    mgf = q * fsum(base**c for c in price)
                    assert log2(base) * mean <= info + log2(mgf) + EPS
                    assert mgf <= 1 + base**3 * K * (1 / b + null) + base**2 * p * K / b + EPS
                t, w = [fsum(a for a, c in zip(post, price) if c == val)
                        for val in (2, 0)]
                assert abs(mean - (3 - t - 3 * w)) <= EPS
                saved = fsum(a * (x + g) for a, x, g in zip(post, hit, marks))
                assert saved <= 1 - w - t * (t + w) + loss_light + 1 / K + EPS
                assert saved <= 2 * R_STAR * mean + loss_light + 1 / K + EPS
                cases += 1
    assert min(counts) > 0
    return cases, counts


def links():
    # Small flows on three links. Each tuple gives (gain in eighths,
    # joint comparison failed, left failure, right failure).
    checked = 0
    for h, erased in product(range(2, 23), range(5)):
        W = 8 * h
        options = [(-W, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
                   (0, 0, 1, 1), (max(0, 8 * (h - erased) - 10), 0, 0, 0)]
        for samples in product(options, repeat=3):
            gain, bad, first, last = map(sum, zip(*samples))
            den = 8 * h * len(samples)
            mark = min(den, gain + bad * W)
            assert mark >= 0
            assert (mark + (bad + first + last) * 8 * h
                    + (8 * erased + 10) * len(samples)) >= den
            checked += 1
    return checked


def mixtures():
    t = R_STAR
    h2 = -t * log2(t) - (1 - t) * log2(1 - t)
    count = 0
    for L, k, budget in product(range(2, 180), range(2, 12), [0, .2, 1, 3]):
        p = 2**L
        alpha = budget / ((3 - t) * L)
        assert 0 <= alpha <= 1
        assert alpha * (3 * L - h2 - t * log2(p - 1)) <= budget + EPS
        miss = (1 - 1 / k) * (1 - alpha + alpha * t**2)
        assert abs(miss - (1 - 1 / k) * (1 - 2 * t * budget / L)) < EPS
        K = ceil(log2(p))**2
        z = 2**sqrt(L) / p**3
        base = p / (K * (2 + p**3 * z))
        if base > 1:
            assert base**3 * K * (1 / p**3 + z) + base**2 * K / p**2 <= 2 / K
        count += 1
    return count


def singleton():
    # Triangle as an ordinary example on the graphs with five vertices.
    edges = [(i, j) for i in range(5) for j in range(i)]
    triangle = [sum(1 << edges.index(e) for e in [(i, j), (j, k), (i, k)])
                for i, j in edges for k in range(j)]
    counts = [[0, 0] for _ in range(len(edges) + 1)]
    for x in range(1 << len(edges)):
        w = x.bit_count()
        label = int(any(x & y == y for y in triangle))
        total = 0
        for layer in range(len(edges) + 1):
            # True above layer, false below, ordinary bit on it.
            cut = w > layer or (w == layer and label == 1)
            assert cut == (w + label > layer)
            total += cut
        assert total == w + label
        counts[w][label] += 1
    return sum(a * b for a, b in counts)


if __name__ == "__main__":
    print("equal-weight pairs", singleton())
    print("posteriors and class counts", posterior_checks())
    print("link trials", links(), "mixtures", mixtures())
