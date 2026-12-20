"""Check sign averaging, correction factors, legality and Gaussian integration."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod
import numpy as np


def partition():
    # Four vertices, a signed triangle with a tail. exp(coupling) rational.
    adj = {(0,1): 1, (0,2): -1, (1,2): 1, (2,3): -1}
    base = F(65537,65536)
    powers = {k:base**k for k in range(-72,73)}
    # Biased pair (5,1,1,1)/8 has E(x+y)=1 and centered values -3,-1,1.
    count = 0
    for t in product((-3,-1,1), repeat=4):
        def value(edge):
            i,j = edge
            return t[i]*t[j]*adj[edge]
        part = {}
        for size in range(5):
            for subset in combinations(range(4),size):
                S = frozenset(subset)
                edges = [e for e in adj if set(e) <= S]
                Z = F(0)
                for signs in product((-1,1),repeat=size):
                    h = dict(zip(subset,signs))
                    Z += powers[sum(h[i]*h[j]*value((i,j)) for i,j in edges)]
                part[S] = Z/2**size
                # Independent even-subgraph expansion: triangle or empty.
                z = F(1)
                triangle = F({0,1,2} <= S)
                for e in edges:
                    a = powers[value(e)]
                    z *= (a+1/a)/2
                    if 3 not in e:
                        triangle *= (a-1/a)/(a+1/a)
                assert z*(1+triangle) == part[S]
                if S:
                    i = min(S)
                    u = part[S]/part[S-{i}]-1
                    assert abs(u) < F(1,56)
                    assert abs(1/(1+u)-1) <= 2*abs(u)
                count += 1
        inverse = prod(part[frozenset(range(i+1,4))]/part[frozenset(range(i,4))]
                       for i in range(4))
        assert part[frozenset(range(4))]*inverse == 1
    return count


def euler():
    # Enumerate even connected multisets and the majorant by rooted walks.
    M = np.array([[0,1,2,1],[1,0,1,3],[2,1,0,2],[1,3,2,0]], dtype=object)
    edges = list(combinations(range(4),2))
    count = 0
    for k in range(2,9):
        weights = [F(0)]*4
        def multiset(n, remaining):
            if n == 1:
                yield (remaining,)
            else:
                for x in range(remaining+1):
                    for tail in multiset(n-1,remaining-x):
                        yield (x,)+tail
        for row in multiset(len(edges),k):
            degree = [sum(x for x,e in zip(row,edges) if i in e) for i in range(4)]
            if any(d % 2 for d in degree):
                continue
            support = {i for i,d in enumerate(degree) if d}
            seen = {min(support)}
            for _ in range(4):
                for e,x in zip(edges,row):
                    if x and seen.intersection(e):
                        seen.update(e)
            if seen != support:
                continue
            w = prod(F(M[i,j]**x, factorial(x)) for (i,j),x in zip(edges,row))
            for i in support:
                weights[i] += w
            count += 1
        assert all(a <= b for a,b in zip(weights,np.diag(np.linalg.matrix_power(M,k))))
    return count


def cylinder():
    # Simulate one signed correction term by an assignment of unary indicators.
    for k in (4,16,64,256):
        g = [F((i%5)-2, 16*k) for i in range(k)]
        p = max(map(abs,g))
        for f in g:
            y = k*(1+f/p)
            assert y >= 0
            assert (1-p)+p*y/k == 1+f
            assert (1-p)+p*y*y/k <= 1+4*k*p


def legal():
    rng = np.random.default_rng(1234)
    w = np.array(list(product([-1,1],repeat=8)))
    x,y = w[:,::2],w[:,1::2]
    B = np.array([[1.,1.,0.,0.],[0.,0.,1.,1.]])
    B[:,2:] = np.array([[.0001],[np.sqrt(1-.0001**2)]])
    G = B.T@B
    D = G.copy()
    D[:2,:2] = D[2:,2:] = 0
    for j in (.25,-.25):
        h = .15*x-.21*y
        logp = h+j*x*y
        raw = np.exp(logp.sum(axis=1))
        s = np.sqrt(abs(j))*(x+np.sign(j)*y)
        u = s-np.average(s,axis=0,weights=raw)
        for signs in product((-1,1),repeat=4):
            t = u*signs
            mu = t@B.T
            z = rng.normal(size=2)
            logscore = logp.sum(axis=1)+((t@D)*t).sum(axis=1)/2-((z-mu)**2).sum(axis=1)/2
            # Uniform Walsh coefficients of prohibited quadratic monomials.
            H = (w.T*logscore)@w/len(w)
            assert np.max(abs(H[:4,4:])) < 1e-11
            assert max(abs(H[i,i+1]) for i in range(0,8,2)) < 1e-11


def gaussian():
    z = np.linspace(-15,15,16001)
    for s, a in product((0,.1,1,16),(-1.5,.5,2)):
        val = np.sqrt((1+s)/(2*np.pi))*np.exp(-(z-a)**2+z**2/(2*(1+s)))
        est = val.sum()*(z[1]-z[0])
        want = (1+s)/np.sqrt(1+2*s)*np.exp(a*a/(1+2*s))
        assert abs(est/want-1) < 1e-10


if __name__ == '__main__':
    print(partition(), "exact partitions,",euler(),"even multigraphs")
    cylinder()
    legal()
    gaussian()
    print("340 unary assignments, 8192 biased word-sign scores, 12 Gaussian integrals")
