"""Exact checks of split certificates on two cliques and local prefix controls."""

from fractions import Fraction as F
from itertools import combinations, permutations, product


def two_cliques(k):
    """Check every split size up to swapping the cliques, in marginal coordinates."""
    n = 2 * k
    p = F(1, n)
    checked = 0
    for a in range(k + 1):
        for b in range(a, k + 1):
            s = a + b
            if not 1 <= s <= n - 2:
                continue
            # Mass in count l, one and zero, respectively.
            ell = a + 1
            high = F(a * b, ell * (ell - 1)) * p if a else F(0)
            one = s * p - ell * high
            zero = 1 - high - one
            assert high >= 0 and one >= 0 and zero >= p
            assert high * F(ell, s) + one / s == p
            if a:
                choose = ell * (ell - 1) // 2
                assert ell <= s and choose <= a * b
                assert high * F(choose, a * b) == p / 2
            # Coordinates outside the split's singles and internal pairs
            # are zero in both positive-count branches.
            assert 0 <= (p / 2) / zero <= p / zero <= 1
            checked += 1
    # The outer score at every nonempty 0/1 menu is its density times k/4.
    assert k * k * p / 2 == F(k, 4)
    return checked


def controls(t, m):
    """Enumerate the order branches for counts zero and one only."""
    n = t + m
    pairs = list(combinations(range(n), 2))
    for i in range(-1, t):
        for bits in product(range(2), repeat=m):
            y = tuple(int(j == i) for j in range(t))
            w = y + bits
            possible = [(0, 1) if a >= t and w[a] * w[b] else (w[a] * w[b],)
                        for a, b in pairs]
            real = w + tuple(w[a] * w[b] for a, b in pairs)
            for z in product(*possible):
                yield w + z, real


def orders(t, m):
    n = t + m
    pairs = list(combinations(range(n), 2))
    p = 1 + m * m
    points = list(controls(t, m))
    tested = 0
    for menu in product(permutations(range(t, n)), repeat=t):
        w = (p,) * t + (1,) * m + tuple(
            -2 * p if b < t else -2 * menu[a].index(b) - 1 if a < t else 2
            for a, b in pairs
        )
        vals = {z: sum(u * v for u, v in zip(w, z, strict=True)) for z, _ in points}
        assert max(vals.values()) == p
        for z, real in points:
            if z != real:
                missing = [j for j in range(len(z)) if z[j] != real[j]]
                assert all(z[j] == 0 and real[j] == 1 and w[j] == 2 for j in missing)
                assert vals[z] <= p - 2 * len(missing)
                assert any(vals[v] == p and all(v[j] == 0 for j in missing) for v in vals)
        if len(set(menu)) == 1:
            a, b = menu[0][:2]
            j = n + pairs.index(tuple(sorted((a, b))))
            best = max(v + 2 * z[b] - 2 * z[j] for z, v in vals.items())
            ties = [z for z, real in points
                    if z != real and vals[z] + 2 * z[b] - 2 * z[j] == best]
            assert best == p and ties
        tested += 1
    return tested


def old_boundary(t, m):
    """Check the separating row on every count-two candidate, including wrong Y."""
    n = t + m
    pairs = list(combinations(range(n), 2))
    count = 0
    for sel in combinations(range(t), 2):
        for flag in combinations(range(t), 2):
            single = tuple(int(v in sel or v >= t) for v in range(n))
            pair = {e: int(e == flag or e[0] >= t) for e in pairs}
            for j in range(t, n):
                extended = (*range(t), j)
                assert sum(single[v] for v in extended) - sum(
                    pair[e] for e in combinations(extended, 2)
                ) == 2
            count += 1
    return count


if __name__ == "__main__":
    print("split types", sum(two_cliques(k) for k in range(2, 33)))
    print("orders", sum(orders(t, m) for t, m in [(1, 3), (2, 2), (2, 3), (3, 3)]))
    print("boundary points", sum(old_boundary(t, 4) for t in range(2, 9)))
