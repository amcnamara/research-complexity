"""Finite controls for the span argument on prescribed indicator lists."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

checks = Counter()


def histories():
    # One bit pair per round. 2 denotes an interior bit and 3 an
    # inactive suffix. Test the coordinate upper bounds before any LP.
    n = 4
    for m, j in product(range(1, n+1), repeat=2):
        for live in product(range(3), repeat=m):
            marked = live + (3,)*(n-m)
            possible = []
            for i, digit in enumerate(marked):
                x, y = ((0, 1), (1, 0), (1, 1), (0, 0))[digit]
                if i < j:
                    possible.append([e for e in (0, Q(1, 3), 1)
                                     if 1-e <= 1-x and e <= 1-y])
                else:
                    possible.append([None] if x+y == 0 else [])
            if all(possible):
                assert m <= j and 2 not in live
                assert possible[:m] == [[x] for x in live]
            else:
                assert m > j or 2 in live
            checks["prefix guards"] += 1
    for x, y, a in product(range(2), range(2), range(4)):
        assert a*x*(1-y) == a*(x-y)+a*(1-x)*y
        checks["dual products"] += 1


def rank(rows):
    rows = [list(map(Q, r)) for r in rows]
    count = 0
    for j in range(len(rows[0])):
        pivot = next((i for i, r in enumerate(rows) if r[j]), None)
        if pivot is None:
            continue
        count += 1
        r = rows.pop(pivot)
        for v in rows:
            if v[j]:
                c = v[j]/r[j]
                for i in range(j, len(v)):
                    v[i] -= c*r[i]
        if not rows:
            break
    return count


def independence():
    for b in (5, 7, 8, 10, 11):
        labels = list(combinations(range(b), 2))
        labels.extend(tuple((i+j) % b for j in range(3)) for i in range(b))
        indices = [(i,) for i in range(b)] + list(combinations(range(b), 2))
        system = [[int(set(s) <= set(a)) for s in indices] for a in labels]
        assert rank(system) == len(indices)
        for i, j in combinations(range(b), 2):
            assert sum(i in a and j not in a for a in labels) > 1
        assert all(min(len(a), b-len(a)) > 1 for a in labels)
        checks["product bases"] += 1


def inverse(matrix):
    n = len(matrix)
    out = [[Q(i == j) for j in range(n)] for i in range(n)]
    a = [list(map(Q, r)) for r in matrix]
    for i in range(n):
        scale = a[i][i]
        assert scale > 0
        for row in (a[i], out[i]):
            for j in range(n):
                row[j] /= scale
        for j in range(n):
            if i != j:
                f = a[j][i]
                for t in range(n):
                    a[j][t] -= f*a[i][t]
                    out[j][t] -= f*out[i][t]
    assert a == [[int(i == j) for j in range(n)] for i in range(n)]
    return out


def projector():
    # One common filler and disjoint pairs, plus an outside column.
    r, k = 3, 9
    inside = ((0, 1, 2), (0, 3, 4), (0, 5, 6))
    extra = (2, 7, 8)
    for m in (1, 2, 3):
        cols = inside[:m]
        gram = [[len(set(a) & set(b)) for a in cols] for b in cols]
        inv = inverse(gram)
        for exponent in (160, 321, 512):
            data = [(2**(exponent+23*h), a) for h, a in enumerate(cols)]
            data.append((1, extra))
            s = 2**(k*k//6)
            matrix = [[s*(i == j)+sum(w for w, a in data if i in a and j in a)
                       for j in range(k)] for i in range(k)]
            reg = inverse(matrix)
            for i, j in product(range(k), repeat=2):
                approx = (i == j)-s*reg[i][j]
                true = sum((inv[u][v] for u, v in product(range(m), repeat=2)
                            if i in cols[u] and j in cols[v]), Q(0))
                # Use a direct small-size Gram determinant bound here.
                assert abs(approx-true) < Q(1, 2*r**(2*m))
                assert approx.limit_denominator(r**m) == true
                checks["projector entries"] += 1


if __name__ == "__main__":
    histories()
    independence()
    projector()
    print(dict(sorted(checks.items())))
