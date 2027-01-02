"""Finite rank and absorption checks for compression.md, ordinary Python."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

# Integer elimination modulo a prime is only used to certify a nonzero
# determinant. Full independent rows mod p imply full rank over the reals.
P = 1000003
assert all(P % i for i in range(2, 1001))


def rank_mod(matrix):
    pivots = {}
    for row in matrix:
        row = [x % P for x in row]
        for j in range(len(row)):
            if row[j] == 0:
                continue
            if j not in pivots:
                a = pow(row[j], -1, P)
                pivots[j] = [(v*a) % P for v in row]
                break
            row = [(x-row[j]*y) % P for x,y in zip(row,pivots[j])]
    return len(pivots)


def checks():
    # A family of tight centers at r=4, canonical fields, and actual
    # single-bit cross-edge defects. High registered fields stay zero.
    rng = Random(20270102)
    k, r = 12, 4
    edges = list(combinations(range(k), 2))
    masks = [set(c) for c in combinations(range(k), r)]
    chosen = rng.sample(masks, 16)

    def atom(A):
        return [int(i in A and j in A) for i,j in edges]

    def reading(z, S):
        return sum(v*(2-r*len(S.intersection(e))+r*(r-1)*(set(e) <= S))
                   for e,v in zip(edges,z))

    rows, cols = [], []
    for i,S in enumerate(chosen):
        tight = [atom(A) for A in masks if len(A & S) in (1,2)]
        base = [sum(vals) << 8 for vals in zip(*tight)]
        defect = base.copy()
        pos = next(j for j,e in enumerate(edges) if len(S.intersection(e)) == 1)
        defect[pos] += 1
        assert reading(base,S) == 0 and reading(defect,S) == 2-r
        rows.append(base)
        cols.append(defect)
    rows.extend(map(atom, rng.sample(masks, 14)))
    m, n = len(rows), len(cols)
    assert len(set(map(tuple,rows+cols))) == m+n

    def code(z):
        assert all(0 <= v < 2**20 for v in z)
        return sum(v << (20*i) for i,v in enumerate(z))

    T = [[reading(z,S)//(2-r) for S in chosen] for z in rows]
    assert all(v <= 0 for line in T for v in line)
    delta = [[code(x)-code(y) for y in cols] for x in rows]
    assert all(delta[i][i].bit_count() == 1 for i in range(n))
    # Independent signed tests at each endpoint. Multiplying by T
    # removes all exact ties before compressing the remaining tests.
    R = [[a*b for a,b in zip(tr,dr)] for tr,dr in zip(T,delta)]
    tests = []
    for i in range(m):
        for _ in range(2):
            tests.append([[rng.randrange(-20,21)*v if j == i else 0 for v in row]
                          for j,row in enumerate(R)])
    for j in range(n):
        for _ in range(2):
            tests.append([[rng.randrange(-20,21)*v if i == j else 0
                           for i,v in enumerate(row)] for row in R])

    def evaluate(mat, u, v):
        return ([sum(a*b for a,b in zip(row,v)) for row in mat]
                + [sum(a*b for a,b in zip(col,u)) for col in zip(*mat)])

    images = [[] for _ in tests]
    ranks = []
    for _ in range(4):
        u = [rng.randrange(P) for _ in range(m)]
        v = [rng.randrange(P) for _ in range(n)]
        for image,mat in zip(images,tests):
            image.extend(evaluate(mat,u,v))
        ranks.append(rank_mod(images))
    assert ranks[-1] == len(tests)
    print("Table shape, ties, independent measurements, projection ranks",
          (m,n), sum(row.count(0) for row in T), len(tests), ranks)

    # An arbitrary signed interpolant need not be positive. Entrywise
    # squaring of the error gives the two directions of the enclosure.
    count = 0
    for i,j in product(range(m),range(n)):
        a = F(i-2*j,3)
        t, d = T[i][j], delta[i][j]
        for t0 in (t, t*t):
            f = (1-t0) + t0*d*(2*a-d*a*a)
            assert 1-f == t0*(1-d*a)**2
            assert (f >= 1 if t0 <= 0 else f <= 1)
            if t == 0:
                assert f == 1
            count += 1
    print("Directed squares", count)


def absorption():
    total = 0
    for e in (F(1,36),F(1,2**256)):
        for u,v in product(range(-4,5), repeat=2):
            terms = [1-e*4*9, e/2*(4+u)*(9-v), e/2*(4-u)*(9+v)]
            assert min(terms) >= 0 and sum(terms) == 1-e*u*v
            total += 1
    print("Nonnegative splits", total)


if __name__ == "__main__":
    checks()
    absorption()
