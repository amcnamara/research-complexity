"""Local exact checks, confined to the common-zero mixture geometry."""
from fractions import Fraction as F
from itertools import combinations, product
from math import floor


def code(x, m, t, rho):
    z = (1 << m) * x + t
    v = z
    digits = 0
    for j in range(m, -1, -1):
        b = min(1, max(0, (v - (1 << j) + rho) / rho))
        if b not in (0, 1):
            assert z - floor(z) > 1 - rho
            return None
        v -= (1 << j) * b
        digits += (1 << j) * int(b)
    assert digits == floor(z)
    c = (digits - t) / (1 << m)
    assert c <= x < c + F(1, 1 << m)
    return c


def charts():
    total = bad = 0
    for d, m in ((3, 4), (10, 3), (36, 2)):
        rho = F(1, 2 * (d + 1))
        phases = [F(i, d + 1) for i in range(d + 1)]
        bins = (1 << m) * (d + 1) * 4
        for i in range(bins + 1):
            out = [code(F(i, bins), m, t, rho) for t in phases]
            assert out.count(None) <= 1
            total += len(out)
            bad += out.count(None)
        # Each coordinate forbids a different chart. Only the last survives.
        xs = [(1 - t - rho / 2) / (1 << m) for t in phases[:-1]]
        assert [j for j, t in enumerate(phases)
                if all(code(x, m, t, rho) is not None for x in xs)] == [d]
    print("chart samples, fractional cases", total, bad)


def g(j):
    return (j - 1) * (j - 2) // 2


def examine():
    # s = 1. Exact separation by the sum of the positive residual demands.
    # The row samples include ties and a full-support law. Evaluate with
    # integer numerators. The positive-demand subset is itself a dual witness.
    k = 9
    labels = range(k)
    d = k * (k - 1) // 2
    masks = [sum(1 << i for i in combo) for combo in combinations(labels, 3)]
    a, b = masks[0], masks[-1]
    m = 18
    checked = good = gaps = tight = 0
    for law in ({a: 1}, {a: 1, b: 2}, dict.fromkeys(masks, 1)):
        den = sum(law.values())
        edges = {(i, j): sum(w for A, w in law.items() if A >> i & 1 and A >> j & 1)
                 for i in labels for j in labels if i != j}
        singles = [sum(edges[i, j] for j in labels if i != j) // 2 for i in labels]
        for flags in product(range(3), repeat=k):
            U = [i for i in labels if flags[i] == 1]
            D = [i for i in labels if flags[i] == 2]
            u = sum(1 << i for i in U)
            cap = den - sum(singles[i] for i in U) + sum(edges[e] for e in combinations(U, 2))
            assert cap == sum(w * g((A & u).bit_count()) for A, w in law.items())
            diffs = {i: singles[i] - sum(edges[i, j] for j in U) for i in D}
            W = [i for i in D if diffs[i] > 0]
            gap = sum(diffs[i] for i in W) - cap
            x = u + sum(1 << i for i in W)
            pair = sum(edges[e] for e in combinations(W, 2))
            assert pair - gap == sum(w * g((A & x).bit_count()) for A, w in law.items())
            if gap > 0:
                # Here the dual uses <= 1+k rows, all unit coefficients.
                assert gap * (1 << m) > den * 2 * 4 * d * (1 + k)
                gaps += 1
            else:
                assert sum(max(0, v) for v in diffs.values()) <= cap
                good += 1
                tight += int(gap == 0)
            checked += 1
    print("leaf tests, feasible, exact boundary, separated", checked, good, tight, gaps)


def boundary():
    # A, B differ only at the last optional label and one filler.
    # A closed box can meet a rejected leaf even with truthful bits.
    count = 0
    for r in range(3, 11):
        d = (3*r) * (3*r - 1) // 2
        for s in range(1, r):
            A = set(range(r))
            B = (A - {s}) | {r}
            D = set(range(s + 1))
            for m in (3, 13, 51):
                t = F(1, 8 * (d + 1) * (1 << m))
                assert (1 - t) * len(B & D) + t * len(A & D) > s
                tau = F(1, d + 1)
                for i, j in combinations(range(3 * r), 2):
                    x = int({i, j} <= B)
                    y = (1 - t) * x + t * int({i, j} <= A)
                    z = code(y, m, tau, tau / 2)
                    assert z is not None and abs(z - x) <= F(1, 1 << m)
                count += 1
    print("genuine near-boundary pairs", count)


if __name__ == "__main__":
    charts()
    examine()
    boundary()
