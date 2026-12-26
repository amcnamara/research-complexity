"""Exact controls for the 2026-12-26 opening report. No optimization or search oracle."""

from functools import cache
from itertools import combinations, product
from math import comb, factorial, prod


def changes(z):
    """Skip zero layers, starting with a virtual negative layer at zero."""
    prev = -1
    for j, value in enumerate(z, 1):
        if value and value * prev < 0:
            yield j
            prev *= -1


def moments(z, d):
    return [sum(comb(j, k) * w for j, w in enumerate(z, 1)) for k in range(1, d + 1)]


def test_prefix(z):
    # Compute products at the integer points, not by the coefficient recurrence.
    roots = list(changes(z))
    d = len(roots)
    values = [prod(r - j for r in roots) for j in range(len(z) + 1)]
    assert all(w * q <= 0 for w, q in zip(z, values[1:]))
    coeff = []
    for k in range(d + 1):
        coeff.append((-1) ** k * values[0])
        values = [y - x for x, y in zip(values, values[1:])]
    assert not any(values)
    assert coeff[-1] > 0 and all(x >= y for x, y in zip(coeff, coeff[1:]))
    prefix = [0]
    for k, moment in enumerate(moments(z, d), 1):
        prefix.append(prefix[-1] + (-1) ** (k + 1) * moment)
    assert sum(z) <= max(prefix)


def sharpness(m, d):
    # Points are nonempty subsets of [m] of size at most d.
    w = [(-1) ** (j + 1) * sum(comb(m - j, t) for t in range(d - j + 1))
         for j in range(1, d + 1)]
    for k in range(1, d + 1):
        mass = sum(comb(m - k, j - k) * w[j - 1] for j in range(k, d + 1))
        assert mass == (-1) ** (k + 1)
    z = [comb(m, j) * v for j, v in enumerate(w, 1)]
    assert list(changes(z)) == list(range(1, d + 1))
    assert sum(z) == sum(comb(m, k) for k in range(1, d + 1))
    test_prefix(z)


def occupancies(total, slots):
    if slots == 1:
        yield (total,)
    else:
        for a in range(total + 1):
            for rest in occupancies(total - a, slots - 1):
                yield (a, *rest)


def pigeonhole(n):
    # Potechin and Zhang, ICALP 2024, Definition 15. Scale D by n**n.
    # The number of injectively mapped j-row subsets is the jth elementary
    # symmetric sum of the hole occupancies, including 1 at j=0.
    z = [0] * comb(n + 1, 2)
    for counts in occupancies(n + 1, n):
        e = [1]
        for a in counts:
            e = [x + a * y for x, y in zip(e + [0], [0] + e)]
        value = sum((-1) ** (n - j) * factorial(n - j) * n**j * a
                    for j, a in enumerate(e))
        copies = factorial(n + 1) // prod(factorial(a) for a in counts)
        collisions = sum(comb(a, 2) for a in counts)
        z[collisions - 1] += copies * value
    assert sum(z) == factorial(n) * n ** (n + 1)
    assert not any(moments(z, n // 2))
    test_prefix(z)
    d = len(list(changes(z)))
    assert d >= n // 2 + 1
    return d


def tournament_control():
    """Read the orbit table from ge-order/five.md as data. Split ternary faces directly."""
    labels = range(5)
    pairs = list(combinations(labels, 2))
    numerators = {(0, 1, 2, 3, 4): 4, (0, 1, 3, 3, 3): 12,
                  (0, 2, 2, 3, 3): -4, (1, 1, 2, 2, 4): -3, (2,) * 5: 2}
    masses = [0] * 5
    feasible_faces = []

    @cache
    def visit(face):
        wins = [set() for _ in labels]
        for (i, j), side in zip(pairs, face):
            if side == 1:
                wins[i].add(j)
            elif side == -1:
                wins[j].add(i)
        degrees = [len(row) for row in wins]
        v = degrees.count(4)
        for i, j, k in combinations(labels, 3):
            v += j in wins[i] and k in wins[j] and i in wins[k]
            v += k in wins[i] and j in wins[k] and i in wins[j]
        if 0 in face:
            i = face.index(0)
            weight = sum(visit(face[:i] + (s,) + face[i + 1:]) for s in (-1, 1))
        else:
            scores = tuple(sorted(degrees))
            weight = numerators.get(scores, 0)
            if scores == (1, 1, 2, 3, 3):
                low = {j for j in labels if degrees[j] == 1}
                weight = 4 if len(wins[degrees.index(2)] & low) == 1 else 0
            assert 1 <= v <= 5
            masses[v - 1] += weight
        if v:
            feasible_faces.append(weight)
        return weight

    for face in product((-1, 0, 1), repeat=10):
        visit(face)
    assert visit((0,) * 10) == 27 * 24
    assert (len(feasible_faces), min(feasible_faces), max(feasible_faces)) == (31259, -18, 24)
    assert masses == [24 * w for w in (40, -20, 5, 0, 2)]
    assert moments(masses, 3) == [25 * 24, 15 * 24, 25 * 24]
    test_prefix(masses)
    print("Ordering: 31,259 distinct nonempty refinements. Layer totals:", [w // 24 for w in masses])


if __name__ == "__main__":
    for layers in product((-1, 0, 1), repeat=8):
        test_prefix(layers)
    for size in range(1, 13):
        for depth in range(1, size + 1):
            sharpness(size, depth)
    print("Passed 6561 sign patterns and 78 intersection-only equality examples.")
    print("Pigeonhole sign changes with initial negative sign, n = 1..8:",
          [pigeonhole(n) for n in range(1, 9)])
    tournament_control()
