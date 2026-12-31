"""Exact finite controls for deletion.md. Run with python3 -B deletion.py."""
from fractions import Fraction as F
from itertools import combinations, product


def rank(rows):
    rows = [[F(v) for v in row] for row in rows]
    if not rows:
        return 0
    r = 0
    for j in range(len(rows[0])):
        pivot = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[pivot], rows[r] = rows[r], rows[pivot]
        for i in range(r+1, len(rows)):
            if rows[i][j]:
                t = rows[i][j] / rows[r][j]
                rows[i] = [x-t*y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def parameters(rows):
    supports = [{i for i, row in enumerate(rows) if row[j]} for j in range(len(rows[0]))]
    q = max(sum(bool(v) for v in row) for row in rows)
    k = min(map(len, supports))
    t = max((len(s & u) for s, u in combinations(supports, 2)), default=0)
    return q, k, t


def small_designs():
    designs = cuts = 0
    for m, n in product(range(1, 4), repeat=2):
        for cells in product((0, 1), repeat=m*n):
            a = [cells[i*n:(i+1)*n] for i in range(m)]
            r = rank(a)
            q, k, t = parameters(a)
            if k:
                dsw = F(n, 1) / (1 + F(q*(q-1)*m*t, n*k*k))
                assert dsw <= min(r, F(n*k, q))
                assert F(n*k, q) <= m
                designs += 1
            for mask in range(1 << (m+n)):
                rows = [i for i in range(m) if (mask >> i) & 1]
                cols = [j for j in range(n) if (mask >> (m+j)) & 1]
                residual = [[a[i][j] for j in cols] for i in rows]
                assert r <= m-len(rows) + n-len(cols) + rank(residual)
                cuts += 1
    print(designs, "nonzero-column designs,", cuts, "cuts")


def energies():
    def inverse(a):
        n = len(a)
        return n*n / sum(min(F(1), a[i][j]*a[j][i]/(a[i][i]*a[j][j]))
                         for i, j in product(range(n), repeat=2))

    for n in range(2, 21):
        for off, answer in [(F(1), 1), (F(0), n), (F(1, n), F(n, 1+(n-1)*F(1, n*n)))]:
            a = [[F(1) if i == j else off for j in range(n)] for i in range(n)]
            assert inverse(a) == answer
            if off == F(1, n):
                assert answer >= F(n, 2)
    e = F(1, 7)
    assert inverse([[1, e, 1/e], [1/e, 1, e], [e, 1/e, 1]]) == 1
    print("57 symmetric energies and one 3-cycle")


def tiny_terms():
    for n in range(2, 21):
        # The whole A is M*ones + I. Keep each of its n+1 terms.
        big = 10**30
        r = F(1, 1+big)
        old = [[int(i == j) for j in range(n)] for i in range(n)]
        new = [[1-r]*n] + [[r*v for v in row] for row in old]
        assert all(sum(col) == 1 for col in zip(*new))
        assert parameters(new) == (n, 2, 1)
        assert parameters(new[1:]) == (1, 1, 0)
        assert rank(new) == rank(old) == rank(new[1:]) == n
        assert rank([[int(v >= F(1, 1000)) for v in row] for row in new]) == 1
    print("19 tiny-term rank controls")


if __name__ == "__main__":
    small_designs()
    energies()
    tiny_terms()
