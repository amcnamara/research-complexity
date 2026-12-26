"""Exact small probe. Every branch uses distinct activated segments."""
from fractions import Fraction as Q
from math import prod
from functools import cache

M, ELL, G = 2, 2, 3
R = M * ELL**2 + 1
D = M * R
N = D + G
DELTA = Q(1, 2**32)
T = [Q(N+i, 4*N) for i in range(N)]


def evaluate(t, p):
    # The ternary threshold is K=3 on a two-site segment.
    x = DELTA*t
    c = t**(R-ELL)
    z = sum((1+x*(1+c*s))*(1+x*(1+s)) for s in [-1, 1])/2
    return 1+p*(z-1)+p*(p-1)/2*(2*x)**2


@cache
def weights(order, indices):
    nodes = [i for i in range(N) if i not in indices][:D+1]
    degree = R*order
    # The nodes are equally spaced on the full grid. Polynomial coefficients
    # here are for prod(t - t_j) over the currently available subgrid.
    coeff = [Q(1)]
    for i in nodes:
        coeff = [a - T[i]*b for a, b in zip([0]+coeff, coeff+[0])]
    result = []
    for i in nodes:
        weight = coeff[-1]
        for k in range(D, degree, -1):
            weight = coeff[k]+T[i]*weight
        weight /= prod(T[i]-T[j] for j in nodes if j != i)
        result.append((i, weight))
    return result


@cache
def recover(P, Y, indices):
    # Y is a list of exponents j for e_j. The same nodes are reused
    # across different branches, never inside one simultaneous setting.
    if not Y:
        assert len(indices) == G and len(set(indices)) == G
        return prod(P[i] for i in indices)
    result = sum(w * recover(P, Y[1:], tuple(sorted(indices+(i,))))
                 for i, w in weights(Y[0], indices))
    return result / DELTA**(ELL*Y[0])


if __name__ == "__main__":
    tests = 0
    for p, q in [(Q(1, 3), Q(1, 6)), (Q(-1, 4), Q(-1, 4)), (Q(0), Q(1, 2))]:
        values = [evaluate(t, p)*evaluate(t, q) for t in T]
        elementary = [1, p+q, p*q]
        for orders in [(2, 1, 2), (0, 1, 1), (2, 2, 2)]:
            assert recover(tuple(values), orders, ()) == prod(elementary[j] for j in orders)
            tests += 1
    print("nodes", N, "activated at a time", G, "exact products", tests)
    print("distinct ordered settings per test", (D+1)**G)
