"""Exact conditional swap and likelihood tests. All log weights use base two."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

T = range(8)
sites = range(3)
words = list(product(T, repeat=3))


def parity(a):
    return (-1)**a.bit_count()


def change(x, i, a):
    return x[:i]+(a,)+x[i+1:]


def target(x, model):
    a, b, c = map(parity, x)
    switch = a*b if c > 0 else a+b
    return (switch+2*c,
            (2*int(x[0] == 0)-1)*b+c,
            switch+2*c+sum((t >> 1) & 1 for t in x))[model]


def proposal(x):
    bits = [(t >> n) & 1 for t in x for n in sites]
    return (sum((2*i-7)*v for i,v in enumerate(bits)) +
            sum((-1)**(i+j)*(i+j+1)*bits[i]*bits[j]
                for i,j in combinations(range(9),2)))


def check(model):
    E = {x: target(x, model) for x in words}
    mass = {x: 2**(E[x]-min(E.values())) for x in words}
    Z = sum(mass.values())
    def avg(f):
        return F(sum(mass[x]*f(x) for x in words), Z)
    P, D, S = {}, {}, {}
    for i in sites:
        for x in words:
            row = [change(x,i,t) for t in T]
            P[x,i] = F(mass[x], sum(mass[y] for y in row))
            D[x,i] = sum(parity(t)*E[y] for t,y in enumerate(row))
            assert D[x,i]
            S[x,i] = parity(x[i])*(1 if D[x,i] > 0 else -1)/P[x,i]
        assert avg(lambda x:S[x,i]) == 0
    floor = min(P.values())
    gap = min(map(abs, D.values()))
    # Strict lower bound for ln(2) from the first term of its atanh series.
    factor = max(F(2,3), F(4,gap))
    W = F(0)
    flips = ties = threshold = 0
    for i,j in combinations(sites, 2):
        for z in T:
            def at(a, b):
                return change(change((z,z,z),i,a),j,b)
            table = [[E[at(a,b)] for b in T] for a in T]
            w = 0
            for p,q in combinations(table,2):
                diff = [x-y for x,y in zip(p,q)]
                w = max(w, max(diff)-min(diff))
            event = [at(a,b) for a,b in product(T,repeat=2)]
            total = sum(mass[x] for x in event)
            W += F(total*w, Z)
            cross = sum(mass[x]*S[x,i]*S[x,j] for x in event)
            assert abs(cross) <= total*4*factor*w/floor
            # Test four different even-to-odd pairings in both directions.
            for left,right in ((i,j),(j,i)):
                for v in T:
                    xs = [at(t,v) if left==i else at(v,t) for t in T]
                    for mask in (1,2,4,7):
                        delta = []
                        for a in (0,3,5,6):
                            x,y = xs[a],xs[a^mask]
                            drop = S[x,right]-S[y,right]
                            assert abs(drop)*floor <= factor*w
                            delta.append(drop)
                            ties += drop == 0
                            if D[x,right]*D[y,right] < 0:
                                assert 2*w >= gap
                                flips += 1
                                threshold += 2*w == gap
                        cond = sum(P[x,left]*S[x,left]*S[x,right] for x in xs)
                        assert cond == (1 if D[xs[0],left] > 0 else -1)*sum(delta)
    score = {x: sum(S[x,i] for i in sites) for x in words}
    vs = avg(lambda x:score[x]**2)
    assert vs <= 8*(3+factor*W)/floor and flips and ties
    if model == 0:
        assert threshold
    print("model", model, "gap bits", gap, "mean W bits", W,
          "ties", ties, "flips", flips, "at threshold", threshold)
    for strength in [0, -17, 10**30]:
        f = {x: E[x]-strength*proposal(x) for x in words}
        cov = avg(lambda x:score[x]*f[x])
        assert cov == avg(lambda x:sum(abs(D[x,i]) for i in sites)) >= 3*gap
        raw = [avg(lambda x:f[x]**k) for k in range(11)]
        v = raw[2]-raw[1]**2
        assert v*vs >= cov**2
        # Moments of differences of independent copies, by exact convolution.
        prev = None
        for k in range(2,11,2):
            moment = sum((-1)**j*comb(k,j)*raw[j]*raw[k-j] for j in range(k+1))
            if prev is None:
                assert moment == 2*v
            else:
                assert moment >= 4*v*prev
            prev = moment


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for model in range(3):
        check(model)
    print("nine covariance and moment checks passed")
