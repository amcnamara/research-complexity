"""Gram capping tests. Exact counting and numerical spectral checks."""
from itertools import product
from math import comb, ceil, log
from fractions import Fraction
import numpy as np

rng = np.random.default_rng(20261220)


def budget():
    for s in range(2,101):
        total = Fraction(0)
        for k in range(1,101):
            ways = comb(s+k-1,k)
            assert ways <= s**k
            total += Fraction(2*ways,s**(5*k))
        assert total <= Fraction(2,7)


def incidence(q, d):
    # q prime. Distinct polynomial graphs meet at most d times.
    f = np.array(list(product(range(q),repeat=d+1)), dtype=np.int32)
    powers = np.array([[pow(i,j,q) for j in range(d+1)] for i in range(q)])
    y = f@powers.T % q
    for i in range(len(y)):
        assert np.all((y[i+1:] == y[i]).sum(axis=1) <= d)
    return len(y)*(len(y)-1)//2


def spectral(G,F,c):
    H = G*F
    assert np.allclose(np.diag(H),1)
    assert np.max(abs(H-np.eye(len(H)))) <= c+1e-10
    assert np.all(H[G==0]==0)
    x = np.linalg.eigvalsh(G)
    h = np.linalg.eigvalsh(H)
    assert h.min() >= -1e-10
    rank = np.linalg.matrix_rank(F,tol=1e-8)
    bound = rank*np.count_nonzero(x>1) + x[x<=1].sum()
    assert (h/(1+h)).sum() <= bound+1e-8
    assert bound <= 2*(rank+1)*(x/(1+x)).sum()+1e-8


def greedy(G,s,c):
    n = len(G)
    m = ceil(10*log(s)/c**2)
    U = np.zeros((n,m))
    for i in range(n):
        for _ in range(1000):
            v = rng.choice([-1,1],size=m)
            if np.all(abs(G[i,:i]*(U[:i]@v)) <= c*m):
                U[i] = v
                break
        else:
            raise ArithmeticError("no extension found")
    spectral(G,U@U.T/m,c)


if __name__ == "__main__":
    budget()
    print("9900 Ramsey budgets")
    print(sum(incidence(q,d) for q,d in [(5,2),(7,2),(5,3)]),
          "polynomial pairs checked exactly")
    for j in range(1,13):
        # Blowups of the sorted edge-incidence graph of a cycle.
        n = 8+j
        V = np.eye(n)+np.roll(np.eye(n),1,axis=1)
        V = np.repeat(V,j,axis=0)
        G = V@V.T/2
        # Adjacent fibers are cliques, a clique uses at most two fibers.
        greedy(G,2*j+1,.36)
        greedy((1-1e-5)*G+1e-5*np.eye(len(G)),2*j+1,.49)
        # Global stars have unbounded degree with clique size two.
        V = np.vstack((np.eye(n),np.ones(n)/np.sqrt(n)))
        greedy(V@V.T,3,.11)
    print("36 spectral and cap checks including full rank tails")
