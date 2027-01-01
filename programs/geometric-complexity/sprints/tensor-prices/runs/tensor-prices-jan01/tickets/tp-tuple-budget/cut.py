"""Recover the two spaces in cut.md from pivot records, exactly over Q."""
from fractions import Fraction as Q


def rref(rows, columns):
    rows = [[Q(row[j]) for j in columns] for row in rows]
    names = list(range(len(rows)))
    chosen = []
    for c, idx in enumerate(columns):
        k = len(chosen)
        i = next((i for i in range(k, len(rows)) if rows[i][c]), None)
        if i is None:
            continue
        rows[k], rows[i] = rows[i], rows[k]
        names[k], names[i] = names[i], names[k]
        chosen.append((names[k], idx))
        a = rows[k][c]
        rows[k] = [x / a for x in rows[k]]
        for j in range(len(rows)):
            if j != k and rows[j][c]:
                rows[j] = [x - rows[j][c]*y for x, y in zip(rows[j], rows[k])]
    return chosen, tuple(tuple(v) for v in rows[:len(chosen)])


def image(rows, cols, readings):
    piv, echelon = rref(rows, cols)
    basis, values, kept = dict(piv), [], []
    targets = range(len(readings))
    for j, name in enumerate(cols):
        if name not in basis.values():
            vec = [row[name] - sum(row[p] * rr[j] for p, rr in zip(basis.values(), echelon))
                   for row in readings]
            if len(rref(values+[vec], targets)[0]) > len(values):
                kept.append(name)
                values.append(vec)
    return rref(values, targets)[1], (tuple(basis), tuple(basis.values()), tuple(kept))


def check(C, T):
    h, d, a = len(C[0]), len(T[0]), len(C) + len(C[0])
    # Slack coordinates x_N followed by x_B = C*x_N + T*y. Projection = y.
    units = [[int(i == j) for j in range(h+d)] for i in range(h+d)]
    coords = units[:h] + [list(c)+list(t) for c, t in zip(C, T)]
    readings = units[h:]
    assert len(rref(coords, range(h+d))[0]) == h+d
    n = adapted = full = 0
    for mask in range(1 << a):
        active = [i for i in range(a) if mask >> i & 1]
        truth, _ = image([coords[i] for i in active], list(range(h+d)), readings)
        # Hidden basis: h-dimensional. Omit N positions forced to zero.
        b = [coord for i, coord in enumerate(coords) if i >= h and i in active]
        free = [i for i in range(h+d) if i not in active or i >= h]
        hidden = [i for i in free if i < h]
        r = len(rref(b, hidden)[0])
        ans, (R, P, L) = image(b, free, readings)
        assert len(P) <= r+d and len(L) <= d
        assert truth == ans == image([b[i] for i in R], list(P+L), readings)[0]
        # The M record uses a fixed independent set of full coordinate rows.
        # Also exercise the exceptional adaptive choice putting active rows first.
        fixed = list(range(a))
        for order in (fixed, active + [i for i in fixed if i not in active]):
            pivots = rref(list(zip(*[coords[i] for i in order])), range(a))[0]
            N = [order[k] for _, k in pivots]
            # Extract coefficients on the new coordinate basis by row operations
            # on the transpose augmented with all desired linear forms.
            augmented = [coords[i] for i in N]+coords+readings
            _, mat = rref(list(zip(*augmented)), list(range(len(augmented))))
            sys = list(zip(*mat))[h+d:]
            rhs = sys[a:]
            dep = [i for i in fixed if i not in N]
            act = [i for i in dep if i in active]
            free = [j for j, i in enumerate(N) if i not in active]
            ans, (R, P, L) = image([sys[i] for i in act], free, rhs)
            assert truth == ans == image([sys[act[i]] for i in R], list(P+L), rhs)[0]
            assert len(P) <= len(free) and len(L) <= d
            if order is fixed:
                full += bool(P)
            else:
                assert not P
                adapted += 1
        n += 1
    return n, full, adapted


if __name__ == "__main__":
    cases = [
        ([[1, 1, 0], [2, 2, 0], [0, 1, -1], [1, 0, 0]], [[1, 1], [2, 2], [-1, 0], [1, 1]]),
        ([[1, 2], [1, -1], [4, 0], [1, 0]], [[1, 2], [3, 2], [0, 3], [2, -3]]),
    ]
    print("supports, nonzero fixed ranks, adapted zero ranks:", [check(*case) for case in cases])
