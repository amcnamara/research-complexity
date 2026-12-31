"""Exact structural checks for sections.md. No asymptotic inference."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def matchings(labels):
    if not labels:
        yield ()
        return
    for i in labels[1:]:
        for rest in matchings(tuple(j for j in labels[1:] if j != i)):
            yield ((labels[0], i),) + rest


def within_block(r):
    # Test the entire row-sum-zero symmetric space by polarization.
    # A four-cycle for each non-anchor edge clears that entry.
    # Swapping the anchors spans the remaining zero-sum differences.
    a, b = r - 2, r - 1
    vectors = []
    for i, j in combinations(range(a), 2):
        for x, y in [(a, b), (b, a)]:
            h = [[0] * r for _ in range(r)]
            for s, t, z in [(i, j, 1), (j, x, -1), (x, y, 1), (y, i, -1)]:
                h[s][t] = h[t][s] = z
            assert all(sum(row) == 0 for row in h)
            vectors.append(h)
    choices = list(matchings(tuple(range(r))))
    for h, g in product(vectors, repeat=2):
        value = 0
        for pairs in choices:
            for (i, j), (s, t) in combinations(pairs, 2):
                value += 2 * prod(
                    m[i][s] - m[i][t] - m[j][s] + m[j][t] for m in (h, g)
                )
        inner = sum(x * y for row, col in zip(h, g) for x, y in zip(row, col))
        assert F(value, len(choices)) == F(r - 2, r - 3) * inner
    return len(choices), len(vectors) ** 2


def change_mean():
    # One surplus block and one balanced block. Check the pinning law
    # including both cross-block and within-block mean corrections.
    r = 4
    n = 2 * r
    h = [F(i, 256) for i in (1, -3, 2, 0, -4, 1, 1, 2)]
    t = [x * F(r - 1, r - 2 if i < r else r) for i, x in enumerate(h)]
    mean = [F(0)] * n
    change = [[F(0)] * n for _ in range(n)]
    draws = 0
    for pins in combinations(range(r), 2):
        free = tuple(i for i in range(r) if i not in pins)
        for first, second in product(matchings(free), matchings(tuple(range(r, n)))):
            pairs = first + second
            for flips in product((-1, 1), repeat=len(pairs)):
                bias = sum(x * (t[i] - t[j]) for x, (i, j) in zip(flips, pairs))
                assert 1 + bias >= 0
                s = [int(i in pins) for i in range(n)]
                for (i, j), x in zip(pairs, flips):
                    s[i], s[j] = x, -x
                assert sum(s[:r]) == 2 and sum(s[r:]) == 0
                for i in range(n):
                    mean[i] += bias * s[i]
                    for j in range(n):
                        change[i][j] += bias * s[i] * s[j]
                draws += 1
    for i in range(n):
        assert mean[i] / draws == h[i]
        assert change[i][i] == 0
        assert sum(change[i][:r]) / draws == 2 * h[i]
        assert sum(change[i][r:]) == 0
    return draws


def measured_edges():
    # Small real mixtures on three blocks of four signs. At signal
    # time a surplus-two block chooses its one minus sign uniformly.
    # Offset selected within- and between-block changes by perturbing
    # the balanced law. Rows are evaluated on all columns.
    p, r = 3, 4
    jitter = F(1, 8 * p**2)
    signal = F(1, 128)
    # Keep the ratio of jitter to signal as in (2).
    jitter *= 4 * signal
    remaining = 1 - p * jitter - signal
    balanced = [z for z in product((-1, 1), repeat=r) if sum(z) == 0]
    rows = [(1, -i, -j) for i, j in product((0, 1), repeat=2) if i + j]
    observed = {}
    entries = 0
    for v in [(1, i, j) for i, j in product((0, 1), repeat=2)]:
        # Fix one internal pair in each block and a cross pair for
        # every two blocks. The centered features under this
        # balanced product law are pairwise orthogonal.
        weights = []
        for z in product(balanced, repeat=p):
            perturbation = -sum(
                F(3, 8) * v[i] * (z[i][0] * z[i][1] + F(1, 3))
                for i in range(p)
            ) - sum(
                F(1, 4) * v[i] * v[j] * z[i][0] * z[j][0]
                for i, j in combinations(range(p), 2)
            )
            w = (remaining + signal * perturbation) / len(balanced) ** p
            assert w >= 0
            weights.append((w, z))
        assert sum(w for w, z in weights) == remaining
        # Signal and jitter are uniform laws at the indicated sums.
        units = [tuple(int(i == j) for i in range(p)) for j in range(p)]
        for law, amount in [(v, signal)] + [(u, jitter) for u in units]:
            blocks = [
                [z for z in product((-1, 1), repeat=r) if sum(z) == 2 * b]
                for b in law
            ]
            mass = amount / prod(map(len, blocks))
            weights.extend((mass, z) for z in product(*blocks))
        assert sum(w for w, z in weights) == 1
        for i in range(p):
            for j in range(i, p):
                value = sum(w * z[i][0] * z[j][int(i == j)] for w, z in weights)
                assert observed.setdefault((i, j), value) == value
        for a in rows:
            slack = sum(w * sum(x * sum(y) for x, y in zip(a, z)) ** 2 / r
                        for w, z in weights)
            expected = sum(x * y for x, y in zip(a, v)) ** 2 + F(sum(map(abs, a)), 2 * p**2)
            assert slack == signal * expected
            entries += 1
    return len(observed), entries


if __name__ == "__main__":
    for size in (4, 6, 8):
        print("size, matchings, polarized pairs:", size, *within_block(size))
    print("pinning trials:", change_mean())
    print("fixed pair readings, price-column checks:", *measured_edges())
