"""Exact controls for weighted.md. Rational examples cannot test genericity."""
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random

from masks import bits, dot, inverse, rank, reduce_rows

rng = Random(6792)
f, m = 2, 4
d = 2*f
P = list(combinations(range(d), 2))
masks = bits(d)
prices = list(product(masks, range(m)))
sigma = [f+p//2 for p in range(m)]


def mixing():
    return [[Q(int(i == j)) + Q(rng.randrange(1, 91), 10**5)
             for j in range(m)] for i in range(m)]


def times(A, B):
    return [[sum(a*b for a, b in zip(row, col) if a and b)
             for col in zip(*B)] for row in A]


B = {(i, c): mixing() for i in range(f) for c in range(2)}
Bi = {key: inverse(H) for key, H in B.items()}


def left(A, p):
    g = [1-Q(sum(A[:f]), 2*f)] + [Q(1+A[i], 2*f) for i in range(f)]
    assert min(g) > 0 and sum(g) == Q(3, 2)
    u = {("const", p): 1}
    for i in range(f):
        for l, x in enumerate(B[i, A[i]][p]):
            u["signal", i, A[i], l] = (1+A[sigma[p]])*x
    for k in range(f, d):
        if k != sigma[p]:
            u["direct", p, k, A[k]] = 1
    for l, x in enumerate(g):
        u["gate", p, A[sigma[p]], l] = x
    for i, j in P:
        for c, e in bits(2):
            u["pair", i, j, c, e] = (int(A[i] != c)+int(A[j] != e)
                                      + (A[i]-c)*(A[j]-e))
    return u


sparse = {ap: left(*ap) for ap in prices}
slots = sorted(set().union(*(set(x) for x in sparse.values())))
U = [[sparse[ap].get(l, 0) for l in slots] for ap in prices]
assert len(slots) == m+6*f*m+4*len(P)
assert rank(U) == m+3*f*m+len(P)


def solve_rows(V):
    cold = [l for l in slots if not any(sparse[V, p].get(l, 0)
                                         for p in range(m))]
    assert len(cold) == 3*f*m+len(P)
    A0 = [[sparse[ap].get(l, 0) for l in cold] for ap in prices]
    k, rows = reduce_rows(zip(*A0))
    assert k == len(cold)
    pivots = [next(j for j, x in enumerate(row) if x) for row in rows]
    target = [[(V[i]-A[i])*int(p == j) for i in range(d) for j in range(m)]
              + [sum((1 if i < f else 100)*int(V[i] != A[i])
                     for i in range(d))] for A, p in prices]
    vals = times(inverse([A0[i] for i in pivots]), [target[i] for i in pivots])
    assert times(A0, vals) == target
    for l, row in zip(cold, vals):
        if l[0] == "pair":
            assert not any(row)
        else:
            assert row[-1] > 0
    return dict(zip(cold, vals))


def test_list(A, table):
    # One arbitrary signed list member on the active positions. Extract
    # its free rows from the exact simultaneous solution at each V.
    active = [l for l in slots if any(sparse[A, p].get(l, 0)
                                     for p in range(m))]
    assert len(active) == m+3*f*m+3*len(P)
    coeff = {l: rng.randint(-5, 5) for l in active}
    count = 0
    for i in range(f):
        F = [coeff["signal", i, A[i], h] for h in range(m)]
        sign = 1-2*A[i]
        for p in range(m):
            s = A[sigma[p]]
            C = dot(F, [row[p] for row in Bi[i, A[i]]]) / (1+s)
            g = [coeff["gate", p, s, l] for l in range(f+1)]
            D = Q(2*sum(g), 3)
            # a'_i = 2f g_{i+1} - 1 in the gate basis
            K = sign*((A[i]+1)*D-2*f*g[i+1])
            for V, readings in table.items():
                x = int(A[i] != V[i])
                w = 1-Q(1+s, 1+V[sigma[p]])
                direct = sum(coeff[l]*row[i*m+p]
                             for l, row in readings.items() if l in coeff)
                assert sign*direct == x*C+(x*(D-C)+K)*w
                count += 1
    return count


def add(A, B, w=1):
    return [[x+w*y for x, y in zip(u, v)] for u, v in zip(A, B)]


def batch():
    # Independent control check with two batches of two free indices.
    # Take a quotient by [C_0; C_1] using invertibility of C_0.
    C = [mixing() for _ in range(4)]
    K = [mixing() for _ in range(4)]
    D = mixing()

    def proj(j, U0, U1):
        return add(U1, times(C[j+1], times(inverse(C[j]), U0)), -1)

    G = [proj(j, D, D) for j in (0, 2)]
    base = [row for j in (0, 2) for row in proj(j, K[j], K[j+1])]
    evaluations = []
    columns = []
    for b, k in product(range(2), range(f, d)):
        T = mixing()
        assert rank(T) == m
        w = [Q(rng.choice([-1, 2]), 2) if c == k else 0 for c in sigma]
        W = [[x*int(p == q) for q in range(m)] for p, x in enumerate(w)]
        Y = []
        for i in range(4):
            on = int(i//2 == b)
            Y.append(add([[on*x for x in row] for row in C[i]], times(
                add(K[i], add(D, C[i], -1), on), W)))
        direct = times([z for j in (0, 2)
                        for z in proj(j, Y[j], Y[j+1])], T)
        inc = [[x*int(j == b) for x in row]
               for j in range(2) for row in G[j]]
        assert direct == times(add(base, inc), times(W, T))
        assert rank(direct) <= 3
        columns.extend(zip(*direct))
        evaluations.append([x for row in direct for x in row])
    r = rank(evaluations)
    assert rank(columns) <= 3*r
    before = rank(columns+list(zip(*base)))
    assert sum(map(rank, G)) <= before <= 3*r+m
    return r, before


if __name__ == "__main__":
    table = {V: solve_rows(V) for V in masks}
    # At fixed selectors every response has zero mixed difference
    # in the two free endpoint bits. Include positions active at V.
    for t in bits(f):
        for slot in slots:
            rows = [table[v+t].get(slot, [0]*(d*m+1)) for v in bits(f)]
            assert all(a-b-c+e == 0 for a, b, c, e in list(zip(*rows))[:-1])
    print(len(table), "inactive bases and strict reserves,",
          len(table)*len(prices)*d*m, "mixed entries,",
          sum(test_list(A, table) for A in masks), "list entries")
    print("batch ranks", batch())
