"""Gaussian completion, centered swap recovery, and biased sign tests."""
from itertools import product
from math import log
from random import Random


def split():
    n = 0
    for a,b,u,v in product(range(-5,6), repeat=4):
        old = a*a-b*b-(u-a)**2-(v-b)**2
        assert 2*old == 4*u*a-2*u*u-v*v-(2*b-v)**2
        n += 1
    return n


def match(P):
    if not P:
        yield ()
        return
    for j in P[1:]:
        for q in match([x for x in P[1:] if x != j]):
            yield ((P[0],j),)+q


def energy():
    r = Random(301)
    tests = 0
    for n in (2,4,6,8):
        A = list(range(n))
        M = list(match(A))
        for _ in range(3):
            B = [[r.randint(-9,9) for _ in A] for _ in A]
            def d(i,j,k,l):
                return B[i][k]+B[j][l]-B[j][k]-B[i][l]
            E = sum(sum(d(i,j,k,l)**2 for i,j in e for k,l in f) for e,f in product(M,repeat=2))
            C = sum(sum(d(i,j,k,l) for j,l in product(A, repeat=2))**2
                    for i,k in product(A,repeat=2))
            assert E*n*n*(n-1)**2 == C*len(M)**2
            tests += len(M)**2
    return tests


def signs():
    r = Random(73)
    tests = 0
    for n in range(1,8):
        # Cross matrix with Frobenius norm at most one.
        A = [[r.randint(-9,9)/(n*9) for _ in range(n)] for _ in range(n)]
        B = [[r.randint(-9,9)/(n*9) if i != j else 0
              for j in range(n)] for i in range(n)]
        E = sum(x*x for row in A for x in row)
        for t in (1/16, 1/24):
            total = 0.
            for x in product((-1,1), repeat=n):
                z = [sum(v*y for v,y in zip(row,x)) for row in A]
                m = [t*min(3,max(-3,h)) for h in z]
                gain = sum(a*b for a,b in zip(z,m))
                gain += .5*sum(m[i]*v*m[j] for i,row in enumerate(B)
                               for j,v in enumerate(row))
                charge = sum((1+b)*log(1+b)+(1-b)*log(1-b) for b in m)/2
                total += gain-charge
                tests += 1
            assert total/2**n >= t*E/4-1.e-12
    return tests


if __name__ == "__main__":
    print("Gaussian density identities",split())
    print("matching pairs",energy())
    print("cut perturbations", signs())
