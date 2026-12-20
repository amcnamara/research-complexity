"""Paired OR replies: tangent certificates and count calibration."""
from fractions import Fraction as R
from itertools import product, permutations
from collections import Counter
from math import comb
import numpy as np


def log_interval(x):
    # Integer powers rounded OUT at both ends.
    assert x > 0
    d = 8192
    v = x ** d
    k = v.numerator.bit_length() - v.denominator.bit_length()
    k -= int(R(2) ** k > v)
    assert R(2) ** k <= v < R(2) ** (k+1)
    return R(k,d),R(k+1,d)


def lin(terms):
    l = u = R(0)
    for c,x in terms:
        if c:
            a,b = log_interval(x)
            l += min(a*c,b*c)
            u += max(a*c,b*c)
    return l,u


def h(z):
    return [(-z,z),(z-1,1-z)]


def cert():
    u,v = R(3,5), R(9,10)
    k = [(R(4,5),R(2)),(R(1,10),R(19))]
    low = R(0)
    for a,b,z in ((1-u,1-v,R(538,10000)),(u,v,R(8612,10000))):
        value = [(a*z*t,x) for t,x in k]
        deriv = [(a*t,x) for t,x in k]
        for mass,s in ((a,v),(b,u)):
            t = 1-s
            value += [(mass*c,x) for c,x in h(t*(1-z))]
            value += [(-mass*t*c,x) for c,x in h(z)]
            deriv += [(-mass*t,(1-(1-z)*t)/(t*z))]
        lo,_ = lin(value)
        dl,du = lin(deriv)
        low += lo + min(-z*du,(1-z)*dl)
    actual = lin(h(R(1,25)) + [(u*t,x) for t,x in k])[1]
    assert low > actual + R(31,1000)
    print("certified tangent margin >",float(low-actual), "exact lower",low-actual)


def variance(x,y,t,d):
    g = (.5-t*y)/(1-t)
    w = x/(x+y)
    v = (y-g)**2*t*(1-t)*x*(1-x)+x*x*y*(1-y)*(t+t*t/d)+t*x*(1-x)*y*(1-y)
    noise = (1-t)*x*g*(1-g)*(1-w)
    s = (x/4-v-noise)/(w*w)
    return g,s


def test_counts():
    # Compare centered variance and the count law with and without fresh noise.
    rng = np.random.default_rng(8940)
    for m in (10**6,10**7):
        t,d = .01,.001
        x,y = .1,.4
        z = int(t*m)
        l = int(d*m)
        a,b = int(m*x),int(m*y)
        n = 120000
        B = rng.hypergeometric(a,m-a,z,n)
        C = rng.hypergeometric(b,m-b,z,n)
        D = rng.hypergeometric(b-C,m-z-b+C,l)
        E = rng.hypergeometric(a-B,m-z-a+B,l)
        A = rng.hypergeometric(C,z-C,B)
        L = a-B+b-C
        g,s = variance(np.clip(E/l,.01,.99),np.clip(D/l,.01,.99),t,d)
        score = []
        for switch in (0,1):
            W = np.rint(g*L+switch*np.sqrt(m*np.maximum(s,0))*rng.normal(size=n))
            W = np.maximum(0,np.minimum(W,L)).astype(int)
            count = A+rng.hypergeometric(a-B,b-C,W)
            score.append(count.var()/(a/4))
            if switch:
                assert abs(count.mean()-a/2)<.03*(a/4)**.5
        assert abs(score[1]-1) < .025 and score[0] < .9
        print("m",m,"observed variance ratio without/with correction",score)


def exchange():
    # Permutations of the zero locations conditional on a fixed number
    # of successes must leave every subset equally represented.
    checks = 0
    for m in range(3,8):
        zeros = m-1
        for paired,priority in product(range(1,m), range(2)):
            law = Counter()
            for perm in permutations(range(m)):
                hits = [i for i in perm[:paired] if i<zeros and i in perm[priority::2]]
                extra = [i for i in perm[paired:] if i<zeros]
                hits += extra[:len(extra)//2]
                law[tuple(sorted(hits))]+=1
            for k in range(zeros+1):
                vals=[f for z,f in law.items() if len(z)==k]
                if vals:
                    assert len(vals)==comb(zeros,k) and min(vals)==max(vals)
                    checks+=1
    print(checks,"conditional subset laws")


if __name__ == "__main__":
    cert()
    exchange()
    test_counts()
