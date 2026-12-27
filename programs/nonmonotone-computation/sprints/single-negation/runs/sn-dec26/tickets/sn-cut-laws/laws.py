"""Exhaust the sign convention and two tempting weakenings of saturation."""

from fractions import Fraction as Q
from itertools import combinations, product


def tables(n):
    vertices = range(n)
    pairs = [2**i + 2**k for i, k in combinations(vertices, 2)]
    masks = [u for u in range(1 << n) if abs(2*u.bit_count()-n) <= 1]
    # All positive entries precede all negative entries.
    rows = [tuple(int(bool(e & group)) for group in (u, ~u) for e in pairs)
            for u in masks]
    return pairs, masks, rows


def increasing(table, n):
    return all(table[v] <= table[v | (1 << i)]
               for v in range(1 << n) for i in range(n))


def test_signs():
    n = 3
    words = range(1 << n)
    monotone = [a for a in product(range(2), repeat=1 << n) if increasing(a, n)]
    assert len(monotone) == 20
    pairs, masks, rows = tables(n)
    sources = checks = 0
    for A, D in product(monotone, repeat=2):
        if any(a > d for a, d in zip(A, D)):
            continue
        for G in monotone:
            if not increasing([A[x] if G[x] else D[x] for x in words], n):
                continue
            sources += 1
            for x in words:
                if A[x] or not D[x]:
                    continue
                for mask, row in zip(masks, rows):
                    insert = 0
                    for i in range(n):
                        bit = 1 << i
                        signal = D[x & ~bit] if mask & bit else A[x | bit]
                        if not signal:
                            insert |= bit
                    for j, pair in enumerate(pairs):
                        after = (x & ~pair) | (pair & insert)
                        covered = row[len(pairs)*G[x] + j]
                        assert not covered or G[x] == G[after]
                        checks += 1
    print(sources, "monotone source tables,", checks, "draw and pivot tests")


def negative_controls():
    pairs, masks, rows = tables(4)
    # The actual positive side is {0,1}. Its negative coverage misses
    # just {0,1}. The artificial positive coverage misses {0,2}.
    actual = rows[masks.index(3)]
    target = tuple(int(e != 5) for e in pairs) + actual[len(pairs):]
    assert sum(actual) == sum(target) == 10 and target not in rows
    assert sum(actual[:6]) == sum(target[:6]) == 5
    assert not all(a >= p for a, p in zip(actual, target))
    print("A non-cut table meets the numerical ceiling. Aggregate positive tests tie.")


def check_weak():
    # Distinct real lists, rational instances including arbitrarily small masses.
    # N=4, t=2. Test all balanced tables against every target obtained by
    # permuting the positive pair labels through a single transposition.
    pairs, _, rows = tables(4)
    count = feasible = infeasible = 0
    for w in (Q(1, 2), Q(2, 5), Q(1, 2**160)):
        values = {tuple(w*a+(1-w)*b for a, b in zip(r1, r2))
                  for r1, r2 in product(rows, repeat=2)}
        for original in values:
            for i, j in combinations(range(len(pairs)), 2):
                p = list(original)
                p[i], p[j] = p[j], p[i]
                p = tuple(p)
                assert sum(p) == 10
                both = False
                for actual in values:
                    if all(x >= y for x, y in zip(actual[6:], p[6:])):
                        pos = all(x >= y for x, y in zip(actual[:6], p[:6]))
                        assert pos == (actual == p)
                        both |= pos
                        count += 1
                assert both == (p in values)
                feasible += both
                infeasible += not both
    print(count, "weak tests with negative coverage,", feasible, "realizable,",
          infeasible, "unrealizable demands")


if __name__ == "__main__":
    test_signs()
    negative_controls()
    check_weak()
