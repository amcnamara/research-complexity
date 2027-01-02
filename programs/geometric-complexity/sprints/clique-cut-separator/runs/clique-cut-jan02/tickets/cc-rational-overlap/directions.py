"""Exact linear identities used by the small signed and saturated examples."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, lcm


def sparse(values):
    return {i: x for i, x in enumerate(values) if x}


def echelon(equations):
    rows = {}
    for eq in equations:
        row = {i: Q(v) for i, v in eq.items() if v}
        while row:
            i = min(row)
            if i not in rows:
                rows[i] = {j: x/row[i] for j, x in row.items()}
                break
            c = row[i]
            for j, val in rows[i].items():
                v = row.get(j, 0)-c*val
                if v:
                    row[j] = v
                else:
                    row.pop(j, None)
    return rows


def relations(axes, equations):
    piv = echelon(equations)
    out = []
    for i in axes:
        if i in piv:
            continue
        v = {i: Q(1)}
        for j in sorted(piv, reverse=True):
            vj = -sum(a*v[k] for k, a in piv[j].items() if k in v)
            if vj:
                v[j] = vj
        out.append(v)
    return out


def sym(i, j):
    return (i, j) if i <= j else (j, i)


def operators(n, squares):
    # A X = X A^T for every retained symmetric reading X, in pivot coordinates.
    def identities():
        for X in squares:
            for i, j in combinations(range(n), 2):
                eq = {}
                for k in range(n):
                    if sym(k, j) in X:
                        eq[i, k] = X[sym(k, j)]
                    if sym(k, i) in X:
                        eq[j, k] = -X[sym(k, i)]
                if eq:
                    yield eq
    mats = relations([(i, j) for i in range(n) for j in range(n)], identities())
    out = []
    for A in mats:
        d = lcm(*(a.denominator for a in A.values()))
        out.append([[int(d*A.get((i, j), 0)) for j in range(n)] for i in range(n)])
    return out


def eigenvalues(A):
    """Integer eigenvalues on the examples, via shifted sign counts."""
    n = len(A)
    I = range(n)
    P = A
    traces = [0]
    coeff = [1]
    for i in range(1, n+1):
        traces.append(sum(P[j][j] for j in I))
        val = -sum(coeff[i-j]*traces[j] for j in range(1, i+1))
        assert val % i == 0
        coeff.append(val//i)
        if i < n:
            P = [[sum(P[j][a]*A[a][l] for a in I) for l in I] for j in I]
    coeff.reverse()

    def greater(p):
        terms = [sum(coeff[j]*comb(j, i)*p**(j-i) for j in range(i, n+1))
                 for i in range(n+1)]
        signs = [v > 0 for v in terms if v]
        return sum(a != b for a, b in zip(signs, signs[1:]))

    limit = 1+max(sum(map(abs, row)) for row in A)
    ans = []
    stack = [(-limit, limit, n)]
    while stack:
        lo, hi, total = stack.pop()
        if hi-lo == 1:
            assert sum(v*hi**i for i, v in enumerate(coeff)) == 0
            ans.append(hi)
            continue
        mid = (lo+hi)//2
        right = greater(mid)-greater(hi)
        assert 0 <= right <= total
        if right:
            stack.append((mid, hi, right))
        if total > right:
            stack.append((lo, mid, total-right))
    return ans


def split(n, operators_list):
    parts = [[]]
    for A in operators_list:
        new = []
        for v in eigenvalues(A):
            rows = [sparse([a-v*int(i == j) for j, a in enumerate(row)])
                    for i, row in enumerate(A)]
            for past in parts:
                if len(echelon(past+rows)) < n:
                    new.append(past+rows)
        assert 1 <= len(new) <= n
        parts = new
    pieces = [relations(range(n), eq) for eq in parts]
    assert sum(len(v) for v in pieces) == n == len(echelon(sum(pieces, [])))
    return pieces


def inverse(A):
    n = len(A)
    T = [list(map(Q, row))+[Q(i == j) for j in range(n)] for i, row in enumerate(A)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if T[i][j])
        T[j], T[pivot] = T[pivot], T[j]
        T[j] = [x/T[j][j] for x in T[j]]
        for i in range(n):
            if i != j and T[i][j]:
                T[i] = [u-T[i][j]*v for u, v in zip(T[i], T[j])]
    return [row[n:] for row in T]


def pivot_rows(size, moment):
    """Greedy principal basis and row coordinates from a visible Gram matrix."""
    basis = []
    for i in range(size):
        if basis:
            v = [moment(i, j) for j in basis]
            val = sum(x*c*y for x, row in zip(v, inv) if x for c, y in zip(row, v) if c and y)
            if moment(i, i) == val:
                continue
        elif moment(i, i) == 0:
            continue
        basis.append(i)
        inv = inverse([[moment(i, j) for j in basis] for i in basis])
    rows = []
    for i in range(size):
        v = [moment(i, j) for j in basis]
        rows.append(sparse([sum(x*c for x, c in zip(v, row) if x and c) for row in inv]))
    return basis, rows
