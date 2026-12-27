"""Finite checks for the interleaving proof. No input masks or evaluator."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import factorial


def mul(a, b):
    return tuple((a[2 * i] & b[j]) ^ (a[2 * i + 1] & b[2 + j])
                 for i in range(2) for j in range(2))


def add(*xs):
    return tuple(sum(bits) % 2 for bits in zip(*xs))


def rank(a):
    if not any(a):
        return 0
    return 2 if a[0] * a[3] != a[1] * a[2] else 1


def width_two():
    identity = (1, 0, 0, 1)
    pivot = add(identity, (1, 1, 0, 1))
    assert rank(pivot) == 1
    group = [a for a in product(range(2), repeat=4) if rank(a) == 2]
    assert len(group) == 6
    counts = Counter()
    for u, p, q, v in product(group, repeat=4):
        # All four blocks equal the same rank-one matrix.
        y = mul(mul(add(u, p), pivot), add(q, v))
        counts["shared", 1, rank(y)] += 1

        # Label-zero factors at all four positions gauged to identity.
        # The black order is (x,y) and the white order is (y,x) or (x,y).
        for a in (pivot, identity):
            inner = add(a, mul(mul(p, a), q))
            nested = add(inner, mul(mul(u, inner), v))
            crossed = add(a, mul(mul(u, a), q), mul(mul(p, a), v),
                          mul(mul(mul(mul(u, p), a), q), v))
            counts["nested", rank(a), rank(nested)] += 1
            counts["crossed", rank(a), rank(crossed)] += 1

    for key in (("shared", 1), ("nested", 1), ("crossed", 1),
                ("nested", 2), ("crossed", 2)):
        law = tuple(Fraction(counts[key + (i,)], 6**4) for i in range(3))
        assert sum(law) == 1
        if key[0] == "shared":
            assert law == (Fraction(5, 9), Fraction(4, 9), 0)
        expected = {
            ("nested", 1): (19, 34, 28, 81),
            ("crossed", 1): (16, 43, 22, 81),
            ("nested", 2): (5, 7, 6, 18),
            ("crossed", 2): (5, 9, 10, 24),
        }
        if key in expected:
            *weights, den = expected[key]
            assert law == tuple(Fraction(weight, den) for weight in weights)
        print(*key, "->", *(str(p) for p in law))


def coverage():
    # All 127 nonempty choices of marked edges of a 2 by 3 rectangle.
    edges = ((0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5))
    masks = [(1 << a) | (1 << b) for a, b in edges]
    orders = list(permutations(masks))
    assert len(orders) == factorial(len(edges))
    @cache
    def misses(k, untouched):
        if not k:
            return Fraction(1)
        if not untouched:
            return Fraction(0)
        frontier = [e for e in masks if any(e & m for m in untouched)]
        return sum((misses(k - 1, tuple(m for m in untouched if not m & e))
                    for e in frontier if e not in untouched), Fraction(0)) / len(frontier)

    worst = Counter()
    for flag in range(1, 1 << len(edges)):
        marked = [m for i, m in enumerate(masks) if flag & (1 << i)]
        active = 0
        for m in marked:
            active |= m
        failures = Counter()
        for order in orders:
            seen = trials = 0
            for edge in order:
                trial = any(not (m & seen) and (m & edge) for m in marked)
                trials += int(trial)
                seen |= edge
                assert (active & seen).bit_count() <= 16 * trials
                if any(m & seen == m for m in marked):
                    break
                if trial:
                    failures[trials] += 1
            else:
                raise AssertionError("no complete marked edge")
        for j in range(1, len(edges) + 1):
            p = Fraction(failures[j], len(orders))
            assert p <= misses(j, tuple(marked)) <= Fraction(7, 8)**j
            if p:
                worst[j] = max(worst[j], p)
    print("subsets, orders =", (1 << len(edges)) - 1, len(orders))
    print("largest positive failure rates by trial =",
          ", ".join(f"{j}: {worst[j]}" for j in sorted(worst)))


if __name__ == "__main__":
    width_two()
    coverage()
