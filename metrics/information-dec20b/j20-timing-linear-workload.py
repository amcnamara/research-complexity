"""Exact small sequential channels for the paired transcript proof."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def record(theta, time, t, seed):
    # Last column is the null letter. Allow changing the favored subset
    # adaptively after each reply and even ignoring the next user.
    p = [t * bit for bit in theta] + [1 - t * sum(theta)]
    paths = {1: F(1)}
    for step in range(time):
        children = {}
        for history, mass in paths.items():
            rates = [
                F(4 + 2 * (((history + seed) * (j + 1) + step) % 7 < 3), 10)
                for j in range(len(p))
            ]
            assert max(rates) <= F(3, 2) * min(rates)
            assert 1 - min(rates) <= F(3, 2) * (1 - max(rates))
            yes = sum(a * b for a, b in zip(p, rates))
            children[2 * history] = mass * (1 - yes)
            children[2 * history + 1] = mass * yes
        paths = children
    assert sum(paths.values()) == 1
    return paths


def run(d, n, seed):
    t = F(1, 2 * isqrt(n))
    assert d * t <= 1 and n * t * t == F(1, 4)
    laws = {b: record(b, n, t, seed) for b in product((0, 1), repeat=d)}
    rows = list(product((-1, 1), repeat=d)) + [(0,) * d, (1,)*d]
    count, checks = 0, 0
    for b, p in laws.items():
        for j, bit in enumerate(b):
            if bit:
                continue
            q = laws[b[:j] + (1,) + b[j + 1:]]
            a = sum(min(p[x], q[x]) for x in p)
            assert a >= F(1, 2)
            common = {x: min(p[x], q[x]) / a for x in p}
            g0 = {x: 2 * common[x] / (t * p[x]) for x in p}
            g1 = {x: -2 * common[x] / (t * q[x]) for x in q}
            assert max(max(g0.values()), -min(g1.values())) <= 4/t
            count += 1
            for i, row in enumerate(rows):
                a0 = t * sum(v * u for v, u in zip(row, b))
                a1 = a0 + t * row[j]
                # Deliberately biased estimates depend on the row and path.
                estimate = {x: F((17 * x + i + seed) % 13 - 6, 6) for x in p}
                assert sum(
                    p[x] * g0[x] * (estimate[x] - a0)
                    + q[x] * g1[x] * (estimate[x] - a1) for x in p
                ) == 2 * row[j]
                checks += 1
    return count, checks


if __name__ == "__main__":
    totals = [run(d, n, seed) for d, n in [(2, 1), (3, 4), (4, 4), (2, 9)]
              for seed in range(3)]
    print("edges, paired rows", *map(sum, zip(*totals)))
