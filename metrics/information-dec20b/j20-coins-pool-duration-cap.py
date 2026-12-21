"""Reproduce the paired population and stress posterior accounting with adaptive pools."""
from fractions import Fraction as F
from itertools import permutations, product
from math import asin, comb, exp, expm1, fsum, log, sqrt


def shot(g, x, H, t):
    eta = 0.75/x
    p = g*x/H
    a = 4*asin(sqrt(p))**2
    r = 2*a/(g+sqrt(g*g-4*a))
    return -eta*(expm1(-r*t)+r/(g-2*r)*(exp(-r*t)-exp(-(g-r)*t)))/2


def physical():
    count = 0
    for n in (10000, 10001, 10002, 10003, 10**6+2, 10**9+3):
        m, l = divmod(n, 4)
        H = F(15*m, 2) + F(5*l, 4)
        assert sum((F(1), F(3, 2), F(5, 2), F(5, 2)))*m + F(5*l, 4) == H
        assert sum((F(5, 4), F(5, 4), F(2), F(3)))*m + F(5*l, 4) == H
        assert 3/H < 1/sqrt(n)
        assert (1-5*l/(4*H))*log(6/5) > 0.1
        for t in (1, 2, 3, 11, 23, round(sqrt(n)), n//31, n//10):
            tau = t/n
            g = (1,1,2,2)
            rows = [[shot(r, x, float(H), t) for r,x in zip(g, group)]
                    for group in ((1,1.5,1.25,1.25), (1.25,1.25,1,1.5))]
            for q in rows[0]+rows[1]:
                assert 0.1*tau <= q <= 4*tau
            differences = [a-b for a,b in zip(*rows)]
            assert max(map(abs, differences)) <= 8*tau*tau
            assert abs(fsum(differences)) <= 80*tau/n
            count += 1
    return count


def binomial(k, p):
    return [comb(k,j)*p**j*(1-p)**(k-j) for j in range(k+1)]


def orthogonality():
    count = 0
    for k in range(1, 7):
        for q in product((F(1, 11), F(2, 11), F(3, 11)), repeat=k):
            p = sum(q)/k
            law, e = [1], [1]
            for u in q:
                law = [x*(1-u)+y*u for x,y in zip(law+[0], [0]+law)]
                e = [x+(u-p)*y for x,y in zip(e+[0], [0]+e)]
            chi = sum((x-y)**2/y for x,y in zip(law,binomial(k,p)))
            assert chi == sum(e[j]**2/(comb(k,j)*(p*(1-p))**j) for j in range(2,k+1))
            count += 1
    return count


def divergence(P, Q):
    return fsum(p*log(p/q) for p,q in zip(P,Q))


def adaptive():
    # Synthetic response lists satisfying the cancellations in (1).
    # First-order label information persists, and the true posterior matters.
    perm = list(permutations(range(4)))
    prior = [1/24]*24
    nodes, leaves, selection = 0, 0, 0.
    joint, chain, mass = 0., 0., 0.
    def visit(hist, A, B, spent):
        nonlocal nodes, leaves, selection, joint, chain, mass
        ph = sum(A)
        Q = [a/ph for a in A]
        D = divergence(Q,prior)
        if len(hist) == 3 or (hist and hist[-1] == (2, 0)):
            joint += fsum(a*log(a/b) for a,b in zip(A,B))
            mass += ph
            leaves += 1
            return
        nodes += 1
        m = (0, 0) if not hist else hist[-1]
        t = 1/(3 + m[0] + 2*m[1])
        assert spent+t <= 1.000001
        cell = {0,1} if not hist else ({0} if m[0]>m[1] else {1,2})
        k = len(cell)
        d = (1, 1, -1, -1)
        z = [sum(d[p[i]] for i in cell)**2 for p in perm]
        selection = max(selection, abs(sum((a-b)*c for a,b,c in zip(Q,prior,z))))
        assert sum(a*c for a,c in zip(Q,z)) <= 4*k*4*(log(3)+D)
        def channel(p, sign):
            vals = [t*(2+d[j])/4 + sign*t*t*d[j]/4 for j in p]
            u = sum(vals[i] for i in cell)
            return [a*b for a,b in product(binomial(k,u/k),binomial(4-k,(sum(vals)-u)/(4-k)))]
        ca = [channel(p,1) for p in perm]
        cb = [channel(p,-1) for p in perm]
        results = list(product(range(k+1),range(5-k)))
        ref = [a*b for a,b in product(binomial(k,t/2), binomial(4-k,t/2))]
        cost = fsum(q*divergence(a,b) for q,a,b in zip(Q,ca,cb))
        assert cost <= 24*t**3*(1+D)
        chain += ph*cost
        info, expected_D = 0.,0.
        for j,r in enumerate(results):
            a = [x*row[j] for x,row in zip(A,ca)]
            b = [x*row[j] for x,row in zip(B,cb)]
            Pr = sum(a)/ph
            newQ = [x/sum(a) for x in a]
            info += Pr*divergence(newQ,Q)
            expected_D += Pr*divergence(newQ,prior)
            visit(hist+[r],a,b,spent+t)
        assert abs(expected_D-D-info)<1e-12
        assert info <= fsum(q*divergence(a,ref) for q,a in zip(Q,ca))+1e-12
        assert (1+expected_D+t*(1+D))/(1+9*t) <= 1+D
    visit([],prior,prior,0.)
    assert abs(mass-1)<1e-12 and abs(joint-chain)<1e-12
    assert selection > 0.1
    return nodes, leaves, round(joint,10), round(selection,8)


if __name__ == "__main__":
    print("physical, chi-square", physical(), orthogonality())
    print("adaptive nodes, leaves, joint KL, selection change", adaptive())
