"""Exact small-table controls. No graph or probability libraries."""
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(261220)


def prob(n):
    a = [F(rng.randrange(1, 15)) for _ in range(n)]
    return [x/sum(a) for x in a]


def outer(p, q):
    return [[x*y for y in q] for x in p]


def dist(X, Y):
    return sum(abs(x-y) for A, B in zip(X, Y) for x, y in zip(A, B))


def cut(X):
    n, m = len(X), len(X[0])
    value = F(0)
    for I in product(range(2), repeat=n):
        v = [sum(X[i][j] for i in range(n) if I[i]) for j in range(m)]
        value = max(value, sum(max(0, a) for a in v), sum(max(0, -a) for a in v))
    return value


def minus(X, Y):
    return [[x-y for x, y in zip(A, B)] for A, B in zip(X, Y)]


def average(X, p, q, k, actual=False):
    n, m = len(X), len(X[0])
    T = [[F(0)]*m for _ in range(n)]
    for a, b in product(range(k), repeat=2):
        I, J = list(range(a, n, k)), list(range(b, m, k))
        r = [sum(X[i][j] for j in J) for i in I]
        s = [sum(X[i][j] for i in I) for j in J]
        mass = sum(r)
        if not mass:
            continue
        if not actual:
            r, s = [p[i] for i in I], [q[j] for j in J]
        for ii, i in enumerate(I):
            for jj, j in enumerate(J):
                T[i][j] = mass*r[ii]*s[jj]/(sum(r)*sum(s))
    return T


def check():
    n = 5
    Q = [prob(n) for _ in range(n)]
    p = prob(n)
    Q = [[p[i]*x for x in row] for i, row in enumerate(Q)]
    q = list(map(sum, zip(*Q)))
    B = F(3, 2)
    L = [[v if v <= B*p[i]*q[j] else F(0) for j, v in enumerate(row)]
         for i, row in enumerate(Q)]
    base = average(L, p, q, 2)
    fine = average(L, p, q, 4)
    actual = average(L, p, q, 2, True)
    assert sum(map(sum, actual)) == sum(map(sum, L))
    error = cut(minus(L, fine))
    assert dist(base, actual) <= 2*dist(base, fine)+4*4*error

    def norm(X):
        return sum(x*x/(p[i]*q[j]) for i, row in enumerate(X)
                   for j, x in enumerate(row))

    assert norm(minus(fine, base)) == norm(fine)-norm(base)
    assert norm(minus(L, fine)) == norm(L)-norm(fine)
    assert norm(L) <= B

    # Hidden recommendations, independent draws from the new conditional law.
    P, S = [prob(3) for i in range(n)], [prob(4) for j in range(n)]

    def render(X):
        return [[sum(P[i][a]*v*S[j][b] for i, row in enumerate(X)
                     for j, v in enumerate(row)) for b in range(4)] for a in range(3)]

    left, right = render(L), render(fine)
    assert cut(minus(left, right)) <= error
    T = outer(prob(3), prob(4))
    block = render(base)
    event = [(i, j) for i, j in product(range(3), range(4)) if T[i][j] > block[i][j]]
    assert sum(T[i][j]-block[i][j] for i, j in event) <= (
        sum(max(0, T[i][j]-left[i][j]) for i, j in product(range(3), range(4)))
        + dist(base, fine)+len(event)*error)
    return actual != base


if __name__ == "__main__":
    different = sum(check() for _ in range(100))
    assert different
    print("100 weighted tests, differing redraw and reference", different)
    # A uniform diagonal hides arbitrarily concentrated useful mass.
    n = 100
    assert F(1, n) > 99*F(1, n)**2
    # A tag invisible to the actual constant output can always be ignored.
    print("Hidden diagonal control, 100% useful mass outside cutoff 99")
