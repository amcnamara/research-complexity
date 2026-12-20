"""Exact polynomial interpolation and count identities. Floating thinning drift controls."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, fsum, prod
from random import Random


def recover(points, x):
    return sum(y*prod((x-j)/(i-j) for j,_ in points if i != j) for i,y in points)


def poly_test(rng, k, n=6):
    coefficients = {frozenset(C):rng.randrange(-5,6) for l in range(1,k+1)
                    for C in combinations(range(n),l)}
    nodes = [F(i,k+1) for i in range(1,k+1)]
    r = F(1,13)
    value = F(0)
    for C in list(coefficients)+[frozenset()]:
        def b(t):
            return sum(a*t**len(S-C) for S,a in coefficients.items() if C <= S)
        samples = [(i,b(i)) for i in nodes]
        if not C:
            samples.append((F(0),F(0)))
        assert recover(samples,r) == b(r)
        value += b(r)**2*(r*(1-r))**len(C)
    direct = F(0)
    for l in range(n+1):
        for V in combinations(range(n),l):
            score = sum(a for S,a in coefficients.items() if S.issubset(V))
            direct += r**l*(1-r)**(n-l)*score**2
    assert value == direct


def central(n, d, k, p):
    # Given a central word with k ones on B, make B free. Sum the lower
    # bound using just returns to the central count and changed B-weight.
    a, b = n//2-k, n//2-d+k
    def binomial(m,j):
        return comb(m,j)*p**j*(1-p)**(m-j)
    def event(i,j):
        m, r = i+j+d, i+k
        Z = fsum(comb(m,t)*2.**(-(d+7)*(t-r)**d) for t in range(m+1))
        return (comb(m,r)-comb(d,k)*comb(m-d,i))/Z
    return .98*fsum(binomial(a,i)*binomial(b,j)*event(i,j)
                    for i in range(a+1) for j in range(b+1))


if __name__ == "__main__":
    rng = Random(20261220)
    for k in range(1,6):
        for _ in range(20):
            poly_test(rng,k)
    print("100 exact moment expansions from k nodes")
    for d in (2,4,6,8):
        for k in range(d+1):
            diff = sum((-1)**j*comb(d,j)*(j-k)**d for j in range(d+1))
            assert diff == factorial(d)
            assert sum(comb(d,j)*2.**(-(d+7)*(j-k)**d)
                       for j in range(d+1) if j != k) < .01
    print("24 exact contrasts and numerical stratum bounds")
    for d in (2,4):
        for p in (1/16,1/4,1/2):
            drifts = [min(central(n,d,k,p) for k in range(d+1)) for n in (48,144)]
            assert min(drifts) > .1 and drifts[1] > .43
            print(d,p,"least central-only lower bound n=48,144",drifts)
