"""Exact support repair on a disconnected experiment with dependent rows."""
from fractions import Fraction as Q
from itertools import product
from math import log2

X, Y, Z = range(4), range(3), range(3)
half = Q(1,2)
A = ((1,0,0), (0,1,0), (half,half,0), (0,0,1))
B = ((1,0,0), (0,1,0), (0,0,1), (half,half,0))


def tv(p, q):
    return sum(abs(x-y) for x,y in zip(p,q,strict=True))*half


def observe(prior):
    return tuple(sum(prior[x]*A[x][y] for x in X) for y in Y)


def leaves(d, noise, shift):
    # Alice announces x==2. Bob gives a noisy component tag.
    # Expose a randomized response map as an input-independent
    # split given this history. Only the evaluated entry matters.
    for special, tag in product(range(2), repeat=2):
        a = [int((x==2)==special) for x in X]
        b = [1-d if (y==2)==tag else d for y in Y]
        if special:
            yield a,b,(2,2,2)
            continue
        for fl0,fl1,last in product(range(2),repeat=3):
            prob = half+shift if last else half-shift
            for flip in (fl0,fl1):
                prob *= noise if flip else 1-noise
            f = (1,0,last) if tag else (fl0,1-fl1,last)
            yield [v*prob for v in a], b, f


def check(k, w, shift_sign):
    tau = Q(1,k)
    d, noise = tau**2, w*tau**2
    rows = list(leaves(d, noise, shift_sign*d))
    m = min(v for row in A for v in row if v)
    old, repaired, costs = [], [], []
    for x in X:
        assert all(sum(a[x]*b[y] for a,b,f in rows)==1 for y in Y)
        assert sum(a[x]*sum(b) for a,b,f in rows)==len(Y)
        po, pr = [Q(0)]*3, [Q(0)]*3
        low = high = false_alert = forbidden = Q(0)
        for a,b,f in rows:
            high_ys = [y for y in Y if b[y] >= tau*sum(b)]
            unsafe = [y for y in high_ys if not B[x][f[y]]]
            alert = any(A[x][y] for y in unsafe)
            leaf_bad = sum(a[x]*A[x][y]*b[y] for y in Y if not B[x][f[y]])
            if alert:
                assert leaf_bad >= m*tau*a[x]*sum(b)
            forbidden += leaf_bad
            for y in Y:
                mass = a[x]*b[y]*A[x][y]
                po[f[y]] += mass
                if y not in high_ys:
                    low += mass
                elif alert:
                    high += mass
                else:
                    false_alert += mass*bool(unsafe)
                    pr[f[y]] += mass
                    continue
                for z in Z:
                    pr[z] += mass*B[x][z]
        assert sum(pr)==sum(po)==1
        assert low <= tau*len(Y) and high*m*tau <= forbidden <= tv(po,B[x])
        assert tv(pr,po)<=low+high
        assert all(not pr[z] or B[x][z] for z in Z)
        if x in (0,1):
            assert high>0 and false_alert>Q(9,10)
        assert low>0
        old.append(po)
        repaired.append(pr)
        costs.append(low+high)
    e = max(tv(row,B[x]) for x,row in enumerate(old))
    assert max(costs)<=tau*len(Y)+e/(m*tau)
    theta = 2*max(tv(row,B[x]) for x,row in enumerate(repaired))
    assert 0<theta<1
    for x,row in enumerate(repaired):
        residual = [(B[x][z]-(1-theta)*row[z])/theta for z in Z]
        assert min(residual)>=0 and sum(residual)==1
        assert all((1-theta)*row[z]+theta*residual[z]==B[x][z] for z in Z)
    return e,max(costs),theta


def entropy(x):
    return -x*log2(x)-(1-x)*log2(1-x)


if __name__ == "__main__":
    assert observe((half,half,0,0))==observe((0,0,1,0))
    results = [check(k,w,s) for k in (10,11,16,23,50,100,256,1024,10**6)
               for w in (Q(1,7),half,1,2) for s in (-1,1)]
    print("Exact repairs, input rows:",len(results),4*len(results))
    print("Last error, exceptional probability, residual weight:",*results[-1])
    # Two independent binary symmetric observations with crossover 1/4.
    gap = entropy(3/8)-entropy(1/4)
    assert 0.143 < gap < 0.144
    print("Conditional independence penalty:",gap)
