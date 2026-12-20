"""Finite checks for j20-mix-grouped. All counting is exact except smoothing."""
from collections import Counter
from itertools import product
from math import ceil, comb, exp, gcd, log, sqrt


def score(x):
    m = len(x)//2
    return sum(x[i]*x[i+m] for i in range(m))


def central():
    cases = 0
    for r in range(1, 17):
        step = Counter()
        for i, j in product(range(r+1), repeat=2):
            step[(2*i-r)*(2*j-r)] += comb(r,i)*comb(r,j)
        counts = Counter({0: 1})
        for m in range(1, 8):
            out = Counter()
            for x, a in counts.items():
                for y, b in step.items():
                    out[x+y] += a*b
            counts = out
            assert sum(counts.values()) == 2**(2*m*r)
            assert counts[m*r % 2] > 0
            cases += 1
    return cases


def ruling(x):
    a,b,c,d = x
    assert a*c == -b*d
    def line(row, other):
        i,j = row if row != (0,0) else other
        h = gcd(i,j)
        if h == 0:
            return None
        if i < 0 or (i == 0 and j < 0):
            h *= -1
        return (i//h,j//h)
    return line((a,b),(-d,c)), line((a,-d),(b,c))


def audit():
    points = [x for x in product(range(-4,5), repeat=4) if score(x)==0 and any(x)]
    matches = 0
    for x, y in product(points, repeat=2):
        z = tuple(i+j for i,j in zip(x,y))
        linked = any(a==b for a,b in zip(ruling(x),ruling(y)))
        assert linked == (score(z)==0)
        matches += linked
    return len(points), matches


def replicas():
    count = 0
    for m,r in [(2,2),(2,3),(3,2)]:
        possible = list(range(-r,r+1,2))
        level = [x for x in product(possible, repeat=2*m) if score(x)==m*r%2]
        for x,y in product(level,repeat=2):
            a = tuple((i+j)//2 for i,j in zip(x,y))
            b = tuple((i-j)//2 for i,j in zip(x,y))
            assert sum(i*j for i,j in zip(a,b[m:]+b[:m])) == 0
            assert score(a)+score(b)==m*r%2
            count += 1
    return count


def digits():
    tested = 0
    for k,L in [(3,4),(5,2),(2,6)]:
        sizes = [2**j for j in range(k) for _ in range(L)]
        law = Counter({0:1})
        for w in sizes:
            law = Counter({y:law[y-w]+law[y+w] for x in law for y in (x+w,x-w)})
        assert law[0]*sum(sizes) >= 2**len(sizes)
        for pieces in product(range(L+1),repeat=k):
            masked = Counter({0:1})
            for j,t in enumerate(pieces):
                w = 2**j
                for _ in range(t):
                    masked = Counter({y:masked[y-w]+masked[y+w]
                                      for x in masked for y in (x+w,x-w)})
            present = sum(t>0 for t in pieces)
            assert max(masked.values())*2**present <= sum(masked.values())
            tested += 1
    return tested


def smoothing(r, eps=.05):
    d = 1/sqrt(16*log(2*r))
    low = -log(2)
    length = log(4*r)
    n = ceil(length/(eps*d/20))
    h = length/n
    scales = [exp(low+(i+.5)*h) for i in range(n)]
    def kernel(x):
        return sum(exp(-((x/s-1)/d)**2) for s in scales)
    norm = kernel(1)
    err = max(abs((kernel(x)+kernel(-x))/norm-(x!=0)) for x in range(r+1))
    assert err < eps
    return r,n,round(err,10)


if __name__ == '__main__':
    print("central",central(),"mask identities",replicas(),"digit laws",digits())
    print("singular points and common directions", audit())
    print("smoothing", [smoothing(r) for r in (2,10,64,128)])
