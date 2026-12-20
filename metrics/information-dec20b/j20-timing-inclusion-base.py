"""Outer retention, simultaneous flags and the two-payload obstruction."""
from fractions import Fraction as Q
from itertools import product
from math import fsum, log2


def vertices(p, x, beta):
    """Vertices of 0 <= w <= p at fixed mass and mean. Two free coordinates."""
    rho = sum(v*z for v,z in zip(p,x))
    idx = range(len(x))
    out = set()
    for i in idx:
        for j in range(i+1,len(x)):
            for flags in product(range(2), repeat=len(x)-2):
                mask = iter(flags)
                w = [Q(0) if k in (i,j) else p[k]*next(mask) for k in idx]
                b = beta-sum(w)
                first = rho*beta-sum(v*z for v,z in zip(w,x))
                w[j] = (first-b*x[i])/(x[j]-x[i])
                w[i] = b-w[j]
                if all(0<=v<=z for v,z in zip(w,p)):
                    out.add(tuple(w))
    return out


def trim():
    x = tuple(map(Q, ('0','0.05','0.3','0.55','0.7','1')))
    count = 0
    for weights in ((1,)*6,(5,1,9,2,3,4),(1,2,3,4,5,6),(2,2,1,8,9,1)):
        p = tuple(Q(z,sum(weights)) for z in weights)
        for beta in (Q(1,100),Q(2,7),Q(1,2),Q(5,6),Q(99,100)):
            candidates = vertices(p,x,beta)
            tails = max(candidates,key=lambda w: sum(z*v*v for z,v in zip(w,x)))
            for w in candidates:
                for a in x:
                    assert sum((p1-p2)*max(v-a,0)
                               for v,p1,p2 in zip(x,tails,w))>=0
                    count += 1
    print(count,"exact comparisons at all knots")


def flags():
    """A test can use its actual event, with the others supplied by the
    conditional probabilities of counterfactual events given S,J."""
    for s,j in product(range(2), repeat=2):
        threshold = [(2*s+3*j+1)%5, (s+4*j+2)%5, (3*s+j+3)%5]
        p = [Q(k,4) for k in threshold]
        for actual in range(3):
            for flags in product(range(2), repeat=3):
                expected = Q(1)
                for b,a in zip(flags,p):
                    expected *= a if b else 1-a
                observed = Q(0)
                for u in range(4):
                    if flags[actual] != (u < threshold[actual]):
                        continue
                    mass = Q(1,4)
                    for i,b in enumerate(flags):
                        if i != actual:
                            mass *= p[i] if b else 1-p[i]
                    observed += mass
                assert observed==expected
    print("96 flag probabilities matched including zero cells")


def h(x):
    return -fsum(u*log2(u) for u in (x,1-x) if u)


def lower():
    def mark(a,g,d):
        return (fsum((x+y)*h((x+d*y)/(x+y))
                     for x,y in ((a,g),(1-a,1-g)) if x+y)-h(d))/2
    w0,w1 = .02008,.006294
    a,g = .001,1/3
    base = mark(1,1,w0)
    cost = base-mark(a,g,w0)+mark(a,g,w1)
    assert .96126962 < cost < .96126963
    print(f"Independent mark {base:.8f}, with refinement {cost:.8f}")


if __name__ == "__main__":
    trim()
    flags()
    lower()
