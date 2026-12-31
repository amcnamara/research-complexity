"""Small exact checks for the cap, the class supports and the cube product."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def test(n):
    pairs = list(combinations(range(n), 2))
    size = len(pairs)
    dim = n + size
    q = [3] * n + [-2] * size
    groups = {p: [] for p in pairs}
    for x in product((0, 1), repeat=n):
        on = [i for i in range(n) if x[i]]
        p = tuple(on[:2]) if len(on) >= 2 else pairs[0]
        groups[p].append([*x, *(x[i] * x[j] for i, j in pairs)])
    for p, words in groups.items():
        assert [dot(x, q) for x in words].count(4) == 1
        assert max(dot(x, q) for x in words) == 4

    beta = [Q(i + 1, 8 * dim**2) for i in range(2 * dim)]
    scale = 4 / beta[0]
    penalty = dim * scale + 1

    def clip(w):
        length = Q(w[0], 3)
        bounds = [beta[2 * i + j] * length + (-1)**j * (w[i] - length * q[i])
                  for i in range(dim) for j in range(2)]
        g = max(0, min(bounds))
        z = [max(0, v - scale * g) - max(0, -v - scale * g) for v in w]
        return g, z

    def score(w):
        g, z = clip(w)
        values = []
        for p, words in groups.items():
            vertex = next(x for x in words if dot(q, x) == 4)
            linear = dot(vertex, w)
            raw = max(dot(x, w) for x in words)
            if g:
                assert linear == raw
            assert max(linear, max(dot(x, z) for x in words) - penalty * g) == raw
            values.append(raw)
        return values

    # Test inside, through the clipping transition and outside on each axis.
    assert clip(q) == (beta[0], [0] * dim)
    partial = False
    for i in range(dim):
        for sign in (1, -1):
            for weight in (Q(0), Q(1, 4), Q(7, 8), Q(1), Q(2), Q(10), Q(10000)):
                w = q[:]
                w[i] += sign * weight * beta[2 * i + int(sign > 0)]
                g, z = clip(w)
                partial |= bool(g and any(z) and w != z)
                score(w)
    assert partial
    score([-x for x in q])

    # At q, the first-order list on pair perturbations is the input cube.
    step = beta[0] / 3
    for pattern in product((0, 1), repeat=size):
        w = q[:n] + [-2 + step * x for x in pattern]
        assert clip(w)[1] == [0] * dim
        assert [(v - 4) / step for v in score(w)] == list(pattern)
        for d in range(1, size + 1):
            parts = [pattern[i:i+d] for i in range(0, size, d)]
            assert max(map(max, parts)) == max(pattern)
            assert prod(1 - max(block) for block in parts) == int(not any(pattern))
    print(f"n={n}: {size} classes, all {2**size} perturbations, transition verified")


if __name__ == "__main__":
    for nbits in (3, 4, 5):
        test(nbits)
