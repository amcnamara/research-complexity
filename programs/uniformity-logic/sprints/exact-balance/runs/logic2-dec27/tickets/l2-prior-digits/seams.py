"""Small free-square checks and exact rational tests for the source comparison."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

CARRIES = range(-1, 3)
MODES = ((2, 1), (1, 3))


def square(w):
    """Index all adjacent row pairs by the complete multiplier and carry data."""
    rows = list(product(range(1, 7), repeat=w))
    edges = defaultdict(list)
    for u, v in product(rows, repeat=2):
        for p, q in MODES:
            for a in CARRIES:
                b = a
                for x, y in zip(u, v):
                    b += p * x - q * y
                    if b not in CARRIES:
                        break
                else:
                    edges[u].append((v, p, q, a, b))

    # Count the first interface with all later rows summed out. Both digit
    # boundaries are free and no relation joins the first and last carries.
    suffix = dict.fromkeys(rows, 1)
    for _ in range(w - 2):
        suffix = {u: sum(suffix[e[0]] for e in edges[u]) for u in rows}
    table = Counter()
    for u in rows:
        for v, p, q, a, b in edges[u]:
            table[p, q, a, b] += suffix[v]

    left, right = Counter(), Counter()
    for (p, q, a, b), count in table.items():
        assert table[p, q, 1 - b, 1 - a] == count
        left[a] += count
        right[b] += count
    assert all(left[c] == right[1 - c] for c in CARRIES)
    x, y = left[-1] + left[0], left[1] + left[2]
    matches = sum(right[c] * left[c] for c in CARRIES)
    z = table.total()
    assert 2 * matches <= 4 * x * y <= z**2
    assert all(sum(table[p, q, a, b] for a, b in product(CARRIES, repeat=2))
               for p, q in MODES)
    a_free = 2 * 4**(w + 1) * z
    print("width, Z, A, left counts, matched pairs", w, z, a_free,
          [left[c] for c in CARRIES], matches)
    return a_free


def check_estimates():
    tests = 0
    for j in range(2, 101):
        t = 2**j
        # Same product, distinct integer factors and one common report.
        product_value = t * (t - 1) * (2 * t + 3)
        z = Fraction(2 * product_value, 2 * t - 1)
        for h in (t - 1, t):
            factor, rem = divmod(product_value, h)
            assert not rem
            assert abs(z / factor - 1) == Fraction(1, 2 * t - 1) < Fraction(1, t)
        # The tighter history cap, with both signs near the requested edge.
        cap = 2**(j // 4)
        assert 2 * cap + 1 <= t
        for a, h, sign in product((1, 192, 73728, 113906688), (0, 1, cap), (-1, 1)):
            report = a * (1 + sign * Fraction(t - 1, t**2))
            assert abs(report / a - 1) < Fraction(1, t)
            assert abs(a * h / report - h) < Fraction(1, 2)
            tests += 1
    print("symmetric near-endpoint trials", tests)


if __name__ == "__main__":
    assert square(2) == 73728
    assert square(3) == 113906688
    check_estimates()
