"""Fixed feature tests with rational arithmetic. No numerical SDP."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb


def solve(A):
    rows = [list(row)+[F(1)] for row in A]
    n = len(A)
    for j in range(n):
        d = rows[j][j]
        assert d > 0
        rows[j] = [x/d for x in rows[j]]
        for i in range(n):
            if i != j:
                a = rows[i][j]
                rows[i] = [x-a*y for x, y in zip(rows[i], rows[j])]
    return [row[-1] for row in rows]


def ternary(n):
    # p(x) = 8^(x^2)/17 and W(x) = (x, 2x).
    labels = range(-n, n+1)
    A = [[F(8)**(-(k-i)**2) for i in labels] for k in labels]
    assert all(sum(row)-1 < F(1, 2) for row in A)
    u = solve(A)
    assert min(u) > 0
    w = [v*F(8)**(-j*j) for v, j in zip(u, labels)]
    assert sum(w) == 1
    normalizers = [F(0) for _ in labels]
    count = 0
    for positive in range(n+1):
        for negative in range(n+1-positive):
            total = positive-negative
            sq = positive+negative
            size = comb(n, positive)*comb(n-positive, negative)
            target = F(8**sq, 17**n)
            # The cross coefficient in scalar units is -2, from four
            # matrix entries -2/9 in the redundant feature coordinates.
            raw = [F(8)**(2*j*total-(total**2-sq))/17**n for j in labels]
            assert sum(a*b for a, b in zip(w, raw)) == target
            normalizers = [a+size*b for a, b in zip(normalizers, raw)]
            count += 1
    mixture = [a*b for a, b in zip(w, normalizers)]
    assert min(mixture) > 0 and sum(mixture) == 1
    return count


def counts(d):
    # Count vectors of multisets of size two. Ambient PSD raises the cap.
    vectors = [tuple(pair.count(i) for i in range(d))
               for pair in combinations_with_replacement(range(d), 2)]
    for b in (F(1), F(2, d)):
        G = [[2*int(i == j)-b for j in range(d)] for i in range(d)]
        assert max(abs(v) for row in G for v in row) == 2-b
        assert sum(map(sum, G)) == d*(2-d*b)
        assert sum(G[i][i]+G[j][j]-2*G[i][j]
                   for i, j in combinations(range(d), 2)) == 2*d*(d-1)
        for w in vectors:
            q = sum(w[i]*G[i][j]*w[j] for i, j in product(range(d), repeat=2))
            assert q/2 + 2*b == sum(x*x for x in w)
    return len(vectors)


if __name__ == "__main__":
    corners = [u+2*v+2*w+4*z for u, v, w, z in product((-1, 1), repeat=4)]
    assert max(corners) == 9 and min(corners) == -9
    print(sum(ternary(n) for n in range(1, 16)), "ternary type identities")
    print(sum(counts(d) for d in range(3, 10)), "multiset letters at both caps")
