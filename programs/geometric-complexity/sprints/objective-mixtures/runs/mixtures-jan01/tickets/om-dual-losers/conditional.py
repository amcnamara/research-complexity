"""Direct r-mask controls. All linear contrasts use fixed masks and words."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod


def frequencies(k, law):
    assert sum(t for A, t in law) == 1
    p = [sum((t for A, t in law if i in A), Q(0)) for i in range(k)]
    y = [[sum((t for A, t in law if i in A and j in A), Q(0))
          for j in range(k)] for i in range(k)]
    for i, j in combinations(range(k), 2):
        assert max(0, p[i]+p[j]-1) <= y[i][j] <= min(p[i], p[j])
    return p, y


def scores(r, p, y, i):
    assert 0 < p[i] < 1
    u = [x/p[i] for x in y[i]]
    v = [(a-x)/(1-p[i]) for a, x in zip(p, y[i])]
    assert u[i] == 1 and v[i] == 0 and sum(u) == sum(v) == r
    assert min(u+v) >= 0 and max(u+v) <= 1
    q = list(map(max, u, v))
    assert sum(q) == r+sum(abs(a-b) for a, b in zip(u, v))/2
    return u, v, q


def deletion_controls(r):
    k = 3*r
    masks = [set(A) for A in combinations(range(k), r)]
    count = 0
    for size in range(3, 2*r+1):
        S = set(range(size))
        D = set(range(size, size+r))
        tight = [A for A in masks if len(A & S) in (1, 2)]
        # A fixed signed contrast of the tight mean and one disjoint row.
        for t in (Q(1, 10**4), Q(1, 10**31)):
            law = [(A, (1+t)/len(tight)) for A in tight]+[(D, -t)]
            p, y = frequencies(k, law)

            def loss(T):
                return 1-sum(p[j] for j in T)+sum(y[a][b] for a, b in combinations(T, 2))

            assert loss(S) == -t
            for i in S:
                W = S-{i}
                assert loss(W) >= 0
                h = sum(y[i][j] for j in W)
                b = sum(p[j] for j in W)-h
                assert h < p[i]
                assert sum(loss(S-{j}) for j in W) == (len(W)-2)*loss(S)+2*(1-p[i])-b
                u, v, q = scores(r, p, y, i)
                assert sum(u[j] for j in S) < 2 and sum(v[j] for j in S) <= 2
                assert sum(q[j] for j in S) < 4
                grid = [Q(min(k-1, int(k*x)), k) for x in q]
                assert all(0 <= a-b <= Q(1, k) for a, b in zip(q, grid))
                # Conditional list size and inclusion probability with exponent zero.
                mean = size+sum(1-grid[j] for j in range(k) if j not in S)
                assert mean <= 2*r+5 and prod(1-grid[j] for j in S) >= Q(1, k**8)
                count += 1
    return count


def tiny_probabilities(r):
    k = 3*r
    A, B = set(range(r)), set(range(r, 2*r))
    count = 0
    for t in (Q(1, 2), Q(1, 10**9), Q(1, 10**100)):
        p, y = frequencies(k, [(A, t), (B, 1-t)])
        for i in A | B:
            _, _, q = scores(r, p, y, i)
            assert sum(q) == 2*r
            count += 1
    return count


def signs(r):
    # Two actual mask pair vectors, taken as abstract directions.
    # No comparison graph or choice of directions is evaluated.
    k = 3*r
    A, B = set(range(r)), set(range(1, r+1))
    cap = 2*(k*(k-1)//2)*(12*r+2)**2
    C = 2*(8*cap+1)
    count = 0
    for i, j in combinations(range(k), 2):
        for l in range(k+1):
            for mode in (0, 1):
                def threshold(S):
                    cj = int(j in S and (int(i in S) == mode))
                    return r*(r-1)*(k*cj-l*int(int(i in S) == mode))
                a, b = map(threshold, (A, B))
                for scale in (C, C**2+1):
                    val = scale*a+b
                    first = a or b
                    assert (val > 0)-(val < 0) == (first > 0)-(first < 0)
                    count += 1
    return count


if __name__ == "__main__":
    for r in (3, 4, 5):
        print(r, deletion_controls(r), tiny_probabilities(r), signs(r))
