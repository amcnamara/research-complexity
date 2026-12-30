"""Exact tests for short alternating rectangles and two-direction segment masks."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random


def rank(vectors):
    basis = {}
    for vector in vectors:
        v = list(map(F, vector))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in basis:
                basis[i] = [x / v[i] for x in v]
                break
            v = [x - v[i] * y for x, y in zip(v, basis[i], strict=True)]
    return len(basis)


def ball(h, r):
    return sum(comb(h, t) for t in range(min(h, r) + 1))


def dif(x, y):
    return tuple(i - j for i, j in zip(x, y, strict=True))


def test_split(a, b, r, cells):
    xs = list(product((0, 1), repeat=a))
    ys = list(product((0, 1), repeat=b))
    rho = F(len(cells), len(xs) * len(ys))
    near = {}
    rectangles = set()
    for i, j in combinations(range(len(xs)), 2):
        u = dif(xs[i], xs[j])
        if sum(map(abs, u)) > 2 * r:
            continue
        common = [y for y in range(len(ys)) if (i, y) in cells and (j, y) in cells]
        if 2 * len(common) < rho * rho * len(ys):
            continue
        cols = {dif(ys[k], ys[end]) for k, end in combinations(common, 2)}
        cols = {v for v in cols if sum(map(abs, v)) <= 2 * r}
        c_rank = rank(cols)
        assert ball(b - c_rank, r) * len(common) <= len(ys)
        near[u] = c_rank
        for v in cols:
            rectangles.add(tuple(e * f for e in u for f in v))
    row_rank = rank(near)
    assert ball(a - row_rank, r) * rho < 2
    total = rank(rectangles)
    assert total >= row_rank * min(near.values(), default=0)
    return total


def split_tests():
    for mask in range(1, 2**8):
        test_split(2, 1, 1, {(i // 2, i % 2) for i in range(8) if mask >> i & 1})
    rng = Random(7742)
    examples = []
    for bound in (80, 65, 50, 35, 20):
        cells = {
            (i, j)
            for i, j in product(range(16), repeat=2)
            if rng.randrange(100) < bound
        }
        examples.append(test_split(4, 4, 1, cells))
    return examples


def masks(n):
    # Representatives up to sign. Both parts have support at most two.
    for a, b in product((1, 2), repeat=2):
        for x in combinations(range(n), a):
            for y in combinations(set(range(n)) - set(x), b):
                if x[0] > y[0]:
                    continue
                for bits in product((1, -1), repeat=a + b - 2):
                    u = {x[0]: 1, **dict(zip(x[1:], bits[: a - 1], strict=True))}
                    v = {y[0]: 1, **dict(zip(y[1:], bits[a - 1 :], strict=True))}
                    yield {
                        (min(i, j), max(i, j)): s * t
                        for i, s in u.items()
                        for j, t in v.items()
                    }


def hidden(g, k):
    assert sum(g) < 2**k
    c = list(g) + [-(2**j) for j in range(k)]
    seen = {}
    touched = 0
    count = 0
    for mask in masks(len(c)):
        count += 1
        p = [0] * len(c)
        for (i, j), w in mask.items():
            p[i] += w * c[j]
            p[j] += w * c[i]
        projection = [mask.get(e, 0) for e in combinations(range(len(g)), 2)]
        touched += any(projection)
        scale = next((v for v in p if v), None)
        if scale is None:
            if any(projection):
                return False
            continue
        key = tuple(F(x, scale) for x in p)
        value = tuple(F(x, scale) for x in projection)
        if seen.setdefault(key, value) != value:
            return False
    return count, touched


def separate():
    checked = 0
    for a, b in combinations(product(range(-3, 4), repeat=2), 2):
        det = a[0] * b[1] - a[1] * b[0]
        if det:
            u, v = a[1] + b[1], -a[0] - b[0]
            assert a[0] * u + a[1] * v == det and b[0] * u + b[1] * v == -det
            checked += 1
    return checked


if __name__ == "__main__":
    print("255 nonempty small tables and sampled ranks", split_tests())
    print("independent price pairs", separate())
    assert hidden((1, 2), 2) is False
    assert hidden((21, 43), 7) == (2052, 197)
    print("small collision", hidden((1, 2), 2))
    print("spare register masks and visible masks", hidden((21, 43), 7))
