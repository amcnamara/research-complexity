"""Exact check of both directions of the change of measures.
Small binary tables omit one word in turn. No optimization is used."""
from fractions import Fraction as F
from itertools import chain, combinations


def subsets(mask,n):
    return (sum(1<<i for i in block)
            for k in range(mask.bit_count()+1)
            for block in combinations([i for i in range(n) if mask>>i&1],k))


def test(n):
    coords = [1<<i for i in range(n)]
    observed = [a|b for a,b in zip(coords,coords[1:])]
    features = [0]+observed
    modes = set(chain.from_iterable(subsets(b|f,n) for f in features for b in coords))
    size = 1<<n
    m = 3*(n+1)*(len(observed)+1)
    assert 2*len(modes)<=size and size-1<=m
    weights = {d:sum((-1)**((w&d).bit_count()) for w in modes) for d in range(1,size)}
    count = 0
    for y in range(size):
        z = {d^y:v for d,v in weights.items() if v}
        dist = {x:(x^y).bit_count() for x in z}
        total = sum(z.values())
        assert total==size-len(modes) and sum(t*t for t in z.values())<=total**2
        norm = sum(dist[x]*max(z[x],0) for x in z)
        P = {x:F(dist[x]*max(z[x],0),norm) for x in z}
        Q = {x:F(dist[x]*max(-z[x],0),norm) for x in z}
        assert sum(P.values())==sum(Q.values())==1
        untilt = {x:(P[x]-Q[x])/dist[x] for x in z}
        delta = sum(untilt.values())
        assert delta>0 and sum(t*t for t in untilt.values())<=delta**2
        assert 2<=n*delta or (2-n*delta)**2<=m*(n*delta)**2
        assert all(untilt[x]/delta==F(z[x],total) for x in z)
        for f in features:
            idx = [x for x in z if x&f==f]
            assert sum(untilt[x] for x in idx)==delta*int(y&f==f)
            for b in coords:
                assert sum(untilt[x] for x in idx if (x^y)&b)==0
                count += 1
        for e in (F(1), F(1,2**128), F(5,13)):
            assert sum(t*(dist[x]-e) for x,t in untilt.items())==-e*delta<0
    print("Bits, modes, omitted words, exact mismatch tests",n,len(modes),size,count)


if __name__ == "__main__":
    test(7)
