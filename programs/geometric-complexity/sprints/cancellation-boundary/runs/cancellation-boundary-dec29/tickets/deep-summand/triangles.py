"""Exact small checks of aligned cut faces and their two types of exposure."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product


def edge(i, j):
    return tuple(sorted((i, j)))


def arc(m):
    # All vertices in common units 1/(4*m^2).
    unit = 4 * m * m
    base = {(0, 0, 0)}
    for i in range(m + 1):
        base.update(permutations((unit, 2 * m * i, unit - i * i)))
    for x, y, z in base:
        assert max(x, y, z) <= unit
        assert x + y >= z and 4 * (x + y + z) <= 9 * unit
    for h in range(2 * m + 1):
        best = max(2 * m * h * x + unit * (y + z) for x, y, z in base)
        assert best == unit * (2 * unit + (h // 2) * ((h + 1) // 2))
    return len(base), 2 * m + 1


def rank(rows):
    echelon = {}
    for row in rows:
        v = {e: F(x) for e, x in row.items() if x}
        while v:
            key = min(v)
            scalar = v[key]
            if key not in echelon:
                echelon[key] = {e: c / scalar for e, c in v.items()}
                break
            for e, c in echelon[key].items():
                v[e] = v.get(e, 0) - scalar * c
                if v[e] == 0:
                    del v[e]
    return len(echelon)


def balanced(t):
    # Both signs on t labels. Check every coefficient of the triangle bound.
    alpha = F(3, 4 * (t - 1))
    beta = (F(1, 2) - alpha) / (t - 2)
    assert alpha > 0 and beta > 0
    total = defaultdict(F)
    equalities = []
    for p, q in ((0, t), (t, 0)):
        for i, j in combinations(range(t), 2):
            for k in range(t):
                weight = alpha if k in (i, j) else beta
                row = {
                    edge(p + i, p + j): 1,
                    edge(p + i, q + k): -1,
                    edge(p + j, q + k): -1,
                }
                equalities.append(row)
                for e, c in row.items():
                    total[e] += weight * c
    for i, j in combinations(range(2 * t), 2):
        expected = F(1, 2) + alpha if (i < t) == (j < t) else -1 - F(j - i == t, 2)
        assert total[i, j] == expected
    # Tight triangles leave one scalar. A perimeter fixes it.
    count = len(total)
    assert rank(equalities) == count - 1
    assert rank(equalities + [{(0, 1): 1, (0, 2): 1, (1, 2): 1}]) == count

    # The extremal distances are in units of an eighth.
    def distance(i, j):
        return 6 if (i < t) == (j < t) else 3

    assert all(sum(c * distance(*e) for e, c in row.items()) == 0 for row in equalities)
    return count


def shift_basis(t, shifts):
    groups = [(j + a) % t for a in (0, *shifts) for j in range(t)]
    basis = {e: {} for e in combinations(range(t), 2)}
    for i, j in combinations(range(len(groups)), 2):
        if groups[i] != groups[j]:
            basis[edge(groups[i], groups[j])][(i, j)] = 1
    return tuple(basis.values())


def spaces(t, k):
    spaces = [shift_basis(t, a) for a in product(range(t), repeat=k)]
    m = t * (t - 1) // 2
    counts = []
    for s in range(1, k + 1):
        w = [space[0] for space in spaces[:s]]
        assert rank(w) == s
        hits = sum(rank(w + list(space)) < s + m for space in spaces)
        assert s <= hits <= (t - 1) * t ** (s - 1)
        counts.append(hits)
    return counts


def cuts(t, k):
    checked = 0
    for shifts in product(range(t), repeat=k):
        groups = [
            [j] + [i * t + (j - a) % t for i, a in enumerate(shifts, 1)]
            for j in range(t)
        ]
        pairs = [g[:2] for g in groups]
        extras = [(g[0], label) for g in groups for label in g[2:]]
        for x in product((0, 1), repeat=t * (k + 1)):
            within = sum(x[i] != x[j] for g in groups for i, j in combinations(g, 2))
            # A signed difference on one cross block orthogonal to all repeat rows.
            v = (x[0] != x[1]) - (x[pairs[0][1]] != x[pairs[1][1]])
            assert (v - 3 * within == 0) == (within == 0) and v - 3 * within <= 0
            balance = sum(x[i] - x[j] for i, j in pairs)
            loss = (
                2 * balance**2
                + sum(x[i] != x[j] for i, j in pairs)
                + 2 * sum(x[i] != x[j] for i, j in extras)
            )
            assert (loss == 0) == (within == 0)
            checked += 1
    return checked


if __name__ == "__main__":
    print("arc vertices and samples", arc(64))
    print("checked coefficients and equality ranks", [balanced(t) for t in range(3, 9)])
    print("cut assignments", cuts(3, 2))
    print("intersections for dimensions 1,2,3", spaces(3, 3))
