"""Replay the repair on exact subdivisions of paths in the four-chamber fixture.

Each piece checks four identities as linear forms on the ambient space.
The path only locates pieces and links. Extra tests use multiple ties at once.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial

from switch import Row, A, B, C, L, y, v, zero, chamber, extras

n = len(A)
g = 7 + len(extras)  # include a physical comparison of identical arms
D = 32               # direct bound on every old signed row in this fixture
K = g * factorial(n) * D**n + 1
M = 2 * g * (K + 1)**g
targets = [A, B, C, L]


def split(left, right, forms):
    roots = {Q(0), Q(1)}
    for form in forms:
        a, b = form.at(left), form.at(right)
        if a * b < 0:
            roots.add(Q(a, a - b))
    points = [(1-t)*left + t*right for t in sorted(roots)]
    for l, r in zip(points, points[1:]):
        yield l, r, l + r  # midpoint times two, sufficient by homogeneity


def old_weights(s, h):
    out = [[Q(0)] * g for _ in targets]
    out[0][0] = out[2][3] = out[3][4] = Q(1)
    if s > 0:
        # Either F itself or a redundant copy of 2F.
        if h > 0:
            out[1][2] = Q(1)
        else:
            out[1][6] = Q(1, 2)
    elif h > 0:
        out[1][0] = out[1][2] = Q(1, 2)
    else:
        out[1][0] = out[1][1] = Q(1)
    return out


def repaired(mid, rows, groups, b, p, old):
    def val(row):
        return row.at(mid)

    active = [j for j in range(g) if val(b[j]) > 0]
    choose = {}
    for i in range(g):
        assert g * val(rows[i]) <= val(p[i]) <= 2*g*val(rows[i])
        if val(rows[i]) > 0:
            choose[i] = next(j for j in active if i in groups[j] and val(p[i]) <= M*val(b[j]))
        else:
            assert p[i] == zero and all(x[i] == 0 for x in old)
    totals = [zero] * len(old)
    result = {}
    for j in active:
        mass = [sum(weights[i] for i in groups[j]) for weights in old]
        group_words = frozenset(t for t, a in enumerate(mass) if a)
        for i in range(g):
            f = min(p[i], M*b[j], key=val)
            pair = (f, M*b[j] - f)
            for side, form in enumerate(pair):
                if not val(form):
                    assert form == zero
                    continue
                assert val(form) > 0
                positives = set()
                for t, weights in enumerate(old):
                    coeff = mass[t] / (g*M)
                    if side == 0 and choose.get(i) == j:
                        coeff += weights[i]
                    assert coeff >= 0
                    if coeff:
                        positives.add(t)
                        totals[t] = totals[t] + coeff * form
                assert positives == group_words
                result[(j, i, side)] = form, group_words
    assert totals == [2*g*row for row in targets]
    return result


def pieces(left, right):
    # Split at each interior root from each successive stage.
    for u, z, mid in split(left, right, [y, v]):
        s, h = (1 if a.at(mid) > 0 else -1 for a in (y, v))
        rows = chamber(s, h) + [zero]
        assert all(abs(c) <= D for row in rows for c in row)
        assert all(row.at(mid) > 0 for row in rows[:-1])
        old = old_weights(s, h)
        for l, r, m in split(u, z, [a-b for a, b in combinations(rows, 2)]):
            order = sorted(range(g), key=lambda i: rows[i].at(m))
            sorted_rows = [zero] + [rows[i] for i in order]
            delta = [a-K*c for a, c in zip(sorted_rows[1:], sorted_rows)]
            cuts = [row-K*c for row in rows for c in sorted_rows[:-1]]
            for a, e, t in split(l, r, delta + cuts):
                def val(row):
                    return row.at(t)

                b = [max(zero, d, key=val) for d in delta]
                groups = [set(order[j:]) if val(b[j]) else set() for j in range(g)]
                p = []
                for i, row in enumerate(rows):
                    reserve = zero
                    for j in range(g):
                        c = min(b[j], max(zero, row-K*sorted_rows[j], key=val), key=val)
                        assert c == (b[j] if i in groups[j] else zero)
                        reserve += c
                    p.append(2*g*row - reserve)
                for f, q, sample in split(a, e, [x-M*cap for x in p for cap in b]):
                    yield f, q, repaired(sample, rows, groups, b, p, old)


def check_link(pt, before, after):
    count = 0
    for label in before.keys() | after.keys():
        a, words = before.get(label, (zero, None))
        b, next_words = after.get(label, (zero, None))
        assert a.at(pt) == b.at(pt) >= 0
        if a.at(pt) > 0:
            assert words == next_words
            count += 1
    return count


if __name__ == "__main__":
    corners = [Row((5, s, -3, h)) for s, h in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    first = prev = None
    pieces_seen = checks = 0
    for l, r in zip(corners, corners[1:] + corners[:1]):
        for a, e, record in pieces(l, r):
            if prev is not None:
                checks += check_link(a, prev, record)
            else:
                first = record
            pieces_seen += 1
            prev = record
    checks += check_link(corners[0], prev, first)
    for l, r in zip(corners[:2], corners[2:]):
        prev = None
        for a, e, record in pieces(l, r):
            if prev is not None:
                checks += check_link(a, prev, record)
            pieces_seen += 1
            prev = record
    print(f"Four cycle sides and both diagonals: {pieces_seen} intervals, "
          f"{4*pieces_seen} linear identities, {checks} strict channel comparisons")
