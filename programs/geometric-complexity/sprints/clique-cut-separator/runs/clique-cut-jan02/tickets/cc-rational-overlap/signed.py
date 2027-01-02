"""Exact checks for the mixed-coefficient branches. No factor is passed to the readout."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from directions import inverse, operators, relations, sparse, split

TRI = (-1, 0, 1)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y) if a and b)


def rows(A, I, J):
    return [[A[i][j] for j in J] for i in I]


def left(v, A):
    return [dot(v, u) for u in zip(*A)]


def independent(A):
    """Indices of independent rows in a small array."""
    piv = {}
    out = []
    for i, v in enumerate(A):
        v = list(map(Q, v))
        for j, u in piv.items():
            if v[j]:
                v = [a-b*v[j] for a, b in zip(v, u)]
        if any(v):
            j = next(k for k, a in enumerate(v) if a)
            piv[j] = [a/v[j] for a in v]
            out.append(i)
    return out


def crossing(M):
    I, J = [], []
    R = list(range(len(M)))
    while True:
        inv = inverse(rows(M, I, J))
        a = {i: tuple(left([M[i][j] for j in J], inv)) for i in R}
        b = {j: tuple(M[i][j] for i in I) for j in R}
        scalar = lru_cache(None)(dot)
        nxt = next(((i, j) for i in R for j in R
                    if i != j and scalar(a[i], b[j]) != M[i][j]), None)
        if nxt is None:
            return I, J, R
        i, j = nxt
        I.append(i)
        J.append(j)
        R.remove(i)
        R.remove(j)


def ternary(A, d):
    """Ternary vectors in the image of a row map of rank d."""
    base = independent(A)
    assert len(base) == d
    if not d:
        yield (0,)*len(A)
        return
    cols = independent(list(zip(*A)))
    U = rows(A, range(len(A)), cols)
    B = inverse(rows(A, base, cols))
    for y in product(TRI, repeat=d):
        c = [dot(row, y) for row in B]
        x = [dot(row, c) for row in U]
        if all(v in TRI for v in x):
            yield tuple(map(int, x))


def small(M, limit):
    I, J, R = crossing(M)
    p = len(I)
    rules = []
    for l in range(limit-p+1):
        for E in combinations(R, l):
            F = [i for i in R if i not in E]
            A = rows(M, F, J)
            rest = I+J+list(E)
            # Store the Cartesian products without materializing the free coordinates.
            rules.append((F, set(ternary(A, len(independent(A)))), 3**len(rest)))
    return p, rules


def cubic(M):
    I, J, R = crossing(M)
    p = len(I)
    C = [R[i] for i in independent(rows(M, R, J))]
    assert p and len(C) == p
    inv = inverse(rows(M, I, C))
    cols = rows(M, range(len(M)), J)
    for a, j in enumerate(J):
        cols[j][a] = dot(left([M[j][k] for k in C], inv), [M[i][j] for i in I])
    B = inverse(rows(M, I, J))
    U = [left(row, B) for row in cols]
    axes = range(p)

    def identities():
        # The pivot rows are the coordinate forms, hence c_j = T_jjj.
        for v in set(map(tuple, U)):
            r = defaultdict(int)
            for i, a in sparse(v).items():
                r[i, i, i] -= a
                for j, b in sparse(v).items():
                    for k, c in sparse(v).items():
                        r[tuple(sorted((i, j, k)))] += a*b*c
            yield r

    tensors = relations(combinations_with_replacement(axes, 3), identities())
    squares = []
    for T in tensors:
        for a in axes:
            X = {i: T[tuple(sorted(i+(a,)))] for i in combinations_with_replacement(axes, 2)
                 if tuple(sorted(i+(a,))) in T}
            if X:
                squares.append(X)
    ops = operators(p, squares)
    parts = split(p, ops)
    found = {(0,)*len(M)}
    for W in parts:
        A = [[sum(v[i]*c for i, c in w.items()) for w in W] for v in U]
        found.update(ternary(A, len(W)))
    return found, (p, len(tensors), len(ops), [len(W) for W in parts])


def coeff(law):
    """Return C, L and M for 8P in sign variables. Mixed coefficients are 2M."""
    h = len(law[0][0])
    C = 0
    L = [0]*h
    for t, w in law:
        k = sum(map(abs, t))
        C += w*(k*k-5*k+8)
        for i, x in enumerate(t):
            L[i] += 2*w*(k-3)*x
    patterns = list(zip(*(t for t, w in law)))
    weights = [w for t, w in law]

    @lru_cache(None)
    def pair(a, b):
        return dot([w*x for w, x in zip(weights, a)], b)
    M = [[pair(a, b) if i != j else None for j, b in enumerate(patterns)]
         for i, a in enumerate(patterns)]
    return C, L, M

def shared():
    laws = [[], []]
    for bits in product((0, 1), repeat=3):
        for s in (-1, 1):
            t = (-1, s, 1, 1)+tuple(int(z == a) for z in bits for a in (0, 1)
                                      for _ in range(2))
            laws[sum(bits) % 2].append((t, 1))
    C, L, M = coeff(laws[0])
    assert (C, L, M) == coeff(laws[1]) and M[1][2] == 0
    h = len(L)
    for law in laws:
        assert all(sum(bool(t[i]) for t, _ in law) >= 2 for i in range(h))
        assert len(independent([t for t, _ in law])) == 5
    p, rules = small(M, 5)
    for law in laws:
        for t, _ in law:
            assert any(tuple(t[i] for i in F) in options for F, options, _ in rules)
    count = sum(len(options)*mult for _, options, mult in rules)
    isolated = [i for i, row in enumerate(M) if not any(row)]
    assert isolated == [1]
    use = [i for i in range(h) if i not in isolated]
    found, info = cubic(rows(M, use, use))
    assert info == (4, 17, 1, [4]) and 3*len(found) == 129
    assert all(tuple(t[i] for i in use) in found for law in laws for t, _ in law)
    assert not set(laws[0]).intersection(laws[1])
    origin = C-sum(L)+2*sum(M[i][j] for i, j in combinations(range(h), 2))
    assert origin == 0 and origin-8 == -8
    for x in product((0, 1), repeat=h):
        readings = []
        for law in laws:
            val = 0
            for t, w in law:
                hits = sum(1 for a, b in zip(t, x) if a == 2*b-1)
                val += w*(hits-1)*(hits-2)//2
            readings.append(val)
        assert readings[0] == readings[1] >= 0
    print("parity, h, pivot, general count, trimmed count, common readings, loss",
          h, p, count, 3*len(found), 2**h, -1)


def repeated(d):
    pattern = []
    for n in (2, 3):
        for S in combinations(range(d), n):
            for signs in product((-1, 1), repeat=n):
                row = dict(zip(S, signs))
                pattern += [tuple(row.get(i, 0) for i in range(d))]*(2*d+1)
    cols = list(zip(*pattern))
    law = [(t, 3) for t in cols]+[(tuple(-x for x in t), 1) for t in cols]
    C, L, M = coeff(law)
    assert M[0][2*d+1] == 0
    assert min(sum(abs(x) for x in row) for row in pattern) == 2
    found, info = cubic(M)
    assert info == (d, d, d, [1]*d)
    found.remove((0,)*len(pattern))
    assert found == {t for t, w in law}
    # Recover weights of each orientation using only visible coefficients.
    terms = sorted(t for t in found if t > tuple(-a for a in t))
    k = [sum(map(abs, t)) for t in terms]
    P = list(zip(*terms))
    piv = independent(P)
    tilt = [dot(row, [L[i] for i in piv]) for row in inverse([P[i] for i in piv])]
    tilt = [u/(2*(a-3)) for u, a in zip(tilt, k)]
    I, J, _ = crossing(M)
    B = inverse([P[i] for i in I])
    D = inverse([P[j] for j in J])
    W = [left(row, rows(M, I, J)) for row in B]
    total = [dot(row, drow) for row, drow in zip(W, D)]
    recovered = {}
    for t, a, b in zip(terms, total, tilt):
        recovered[t] = (a+b)/2
        recovered[tuple(-x for x in t)] = (a-b)/2
    assert recovered == dict(law) and (C, L, M) == coeff(list(recovered.items()))
    print("signed rows, mixed pairs, (rank, cubics, operators, dims)",
          len(pattern), len(M)*(len(M)-1)//2, info)


if __name__ == "__main__":
    shared()
    for d in (3, 4, 5):
        repeated(d)
