"""Exact checks of the signed two-probe identity, with a moving optimizer."""
from fractions import Fraction as F
from itertools import product
from math import comb


def replay():
    tuples = list(product((0, 1), repeat=4))
    words = list(product((0, 1), repeat=6))
    at = [(i, a, j) for i in range(2) for a in range(2) for j in range(2)]
    w0 = (11, 12, 9, 13)
    eps = F(1, 8)
    prices = [(8, 9, 12, 8), (14, 9, 8, 12), (11, 10, 10, 10)]
    # Multiples of unit steps, total less than penalty, lower row sum 16.
    ell = 16
    scale = 180
    penalty = 100

    def score(A, W, bit):
        # A segment reading a left total minus the fixed value 19.
        return bit*((1-A[0])*(W[0]+W[1])-19)

    def best(A, W):
        return max(0, score(A, W, 1))

    assert len({best(tuples[0], W) > 0 for W in prices}) == 2
    trials = 0
    for A, B, X in product(tuples, tuples, prices):
        Wp, Wm = [tuple(F(x)+sgn*eps*d for x, d in zip(w0, X))
                  for sgn in (1, -1)]
        e = eps
        assert all(score(A, W, int(best(A, w0) > 0)) == best(A, W)
                   for W in (Wp, Wm))
        z = int(best(B, w0) > 0)
        L = scale
        gap = F(4, e)*(best(A, w0)-best(B, w0))
        changes = []
        for k in range(4):
            if A[k] == B[k]:
                continue
            R = sum(X[2*(k % 2):2*(k % 2)+2])
            R0 = sum(w0[2*(k % 2):2*(k % 2)+2])
            gap += L*R
            diff = -R0*z if k == 0 else 0
            cost = (R0-4*(A[k]-B[k])*diff)/e
            assert L*ell >= cost and R >= ell
            changes.append((k, R, cost))
        assert gap >= 0
        for word in words:
            y, x, v = word[:2], word[2:4], word[4:]
            u = sum(y)
            def target(M):
                return penalty*(u-1)**2 + sum(
                    X[2*a+j]*(y[i]*((1-M[2*i+a])*x[a]+M[2*i+a]*v[j])
                               - (i == 0)*x[a]*v[j]) for i, a, j in at)
            repair = 0
            for k, R, cost in changes:
                coeff = L - (A[k]-B[k])*y[k//2]*x[k % 2]
                assert coeff*ell >= cost and coeff >= 0
                repair += coeff*(R-ell) + (coeff*ell-cost)
            paid = 0
            for sign, W in ((1, Wp), (-1, Wm)):
                s = 2*(best(A, W)-score(A, W, z))
                for i, a, j in at:
                    b = B[2*i+a]
                    mean = F(1+sign*y[i]*v[j], 2)
                    s += (A[2*i+a]-b)*W[2*a+j]*(mean-b)
                assert s >= 0
                paid += s/e
            assert paid+target(B)+repair == target(A)+gap
            trials += 1
    print(trials, "two-probe decompositions")
    for d, r, a in product(range(1, 8), range(1, 6), range(1, 7)):
        K = d*2**(a+2*r)
        assert (K+1)*(d+2)-K > (K+1)*d
        assert d*2**a*comb(2**r, 2) <= K
    print("210 finite menu checks")


if __name__ == "__main__":
    replay()
