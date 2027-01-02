"""Finite checks for repairs.md. Run with Python 3 and assertions on."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, prod


def loss(j):
    return (j - 1) * (j - 2) // 2


def trade(T, a, b, f, h):
    return Counter({T: 1, T - {f} | {a}: -1, T - {h} | {b}: -1,
                    T - {f, h} | {a, b}: 1})


def pairs(measure):
    result = Counter()
    for mask, x in measure.items():
        for edge in combinations(sorted(mask), 2):
            result[edge] += x
    return result


def check_affine(Q, E, k, T):
    mat = [[0] * (k + 1) for _ in range(k + 1)]
    for A, x in Q.items():
        if A.intersection(E) == E.intersection(T):
            for i in A | {k}:
                for j in A | {k}:
                    mat[i][j] += x
    for pivot in range(k + 1):
        a = mat[pivot][pivot]
        assert a >= 0
        if a == 0:
            assert not any(mat[pivot][pivot:])
            continue
        for i in range(pivot + 1, k + 1):
            for j in range(pivot + 1, k + 1):
                mat[i][j] -= F(mat[pivot][i] * mat[pivot][j], a)


def small(r=4):
    k = 3 * r
    S, T = frozenset(range(r)), frozenset(range(r, 2 * r))
    masks = [frozenset(a) for a in combinations(range(k), r)]
    base = Counter({a: 256 for a in masks if len(S & a) in (1, 2)})
    M = trade(T, 0, 1, r, r + 1)
    Q = base.copy()
    Q.subtract(M)  # Counter subtraction via the operator would erase negatives.
    Y = pairs(Q)
    assert Q[T] == -1 and min(Y.values()) > 0 and len(Y) == comb(k, 2)
    assert min((base + M).values()) > 0 and (base + M).total() == base.total()
    assert sum(Q.values()) == base.total()
    assert set(pairs(M).values()) == {-1, 0, 1}
    for i in range(k):
        assert sum(x for e, x in pairs(M).items() if i in e) == 0
    for depth in (8, 60, 137, 4096):
        high = {e: value << (depth - 8) for e, value in pairs(base).items()}
        for sign in (-1, 1):
            assert sum(((x + 2 + max(0, sign * pairs(M)[e])) ^ (x + 2)).bit_count()
                       + ((2 + max(0, -sign * pairs(M)[e])) ^ 2).bit_count()
                       for e, x in high.items()) == 4
    cuts = 0
    for i in range(1 << k):
        U = frozenset(v for v in range(k) if (i >> v) & 1)
        d = sum(x * loss(len(U & a)) for a, x in M.items())
        y = sum(x * loss(len(U & a)) for a, x in Q.items())
        assert ((y, y + d, y + 2*d) == (-1, 0, 1) if U == S
                else min(y, y + d, y + 2*d) > 0)
        cuts += 1
    cylinders = 0
    for t in range(r):
        for pinned in combinations(range(k), t):
            table = Counter()
            for mask, x in Q.items():
                table[mask.intersection(pinned)] += x
            assert min(table.values()) >= 0
            if t <= r - 2:
                assert table[T.intersection(pinned)] > 0
                check_affine(Q, set(pinned), k, T)
            cylinders += 1
    assert sum(x for a, x in Q.items() if T <= a) == -1
    repairs = 0
    for a, b in combinations(S, 2):
        for f, h in permutations(T, 2):
            move = trade(T, a, b, f, h)
            law = Q.copy()
            law.update(move)
            law.update(move)
            assert min(law.values()) >= 0 and law.total() == Q.total()
            changed = {e for e, v in pairs(law).items() if v != Y[e]}
            assert changed == {tuple(sorted((u, v))) for u in (a, f) for v in (b, h)}
            for hidden in ({a, f}, {b, h}):
                assert all(sum(x for A, x in move.items() if A - hidden == h0) == 0
                           for h0 in {A - hidden for A in move})
            repairs += 1
    print("Cuts, pin sets, repairs", cuts, cylinders, repairs)


def layers():
    checks = 0
    for u in range(41):
        high = [128 * i * i for i in range(1, u + 1)]
        nodes = [1, 2] + high
        masses = [F(128), F(128)] + [F(8, j**3) for j in high]
        coeff = [prod(F(h, h-j) for h in nodes if h != j) for j in nodes]
        for degree in range(u + 2):
            assert sum(c * j**degree for j, c in zip(nodes, coeff)) == int(degree == 0)
            checks += 1
        assert abs(coeff[0]) <= 4 and abs(coeff[1]) <= 2
        assert all(abs(c) <= F(8, j*j) for j, c in zip(high, coeff[2:]))
        assert sum(c*c/m for c, m in zip(coeff, masses)) <= F(9, 32)
        assert sum(F(16 * loss(j), j**3) for j in high) <= F(1, 8)
        for j in high:
            # A monomial on q distinct swap bits is one exactly when all
            # q are present. Count its occurrences in each term of the move.
            for q in range(3):
                assert 1 - loss(j) * (q == 0) + (j - 2) * (comb(j - q, 1 - q) if q < 2 else 0) - comb(j - q, 2 - q) == 0
    print("Interpolation identities", checks)


if __name__ == "__main__":
    small()
    layers()
