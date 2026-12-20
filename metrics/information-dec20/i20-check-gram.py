"""Exact clique polynomial and finite shifted-lattice mixture."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, sumprod

def cliques():
    v = [a for a in product((-1,0,1),repeat=4)
         if sum(bool(x) for x in a) in (1,2,4) and next(x for x in a if x)>0]
    def ok(c):
        return all(sumprod(a,b) for a,b in combinations(c,2))
    counts = [sum(map(ok,combinations(v,k))) for k in range(7)]
    assert counts == [1,24,168,416,336,96,0]
    # Distinct supports partition the ordered 18-tuples including repetitions.
    legal = sum(counts[k]*sum((-1)**(k-j)*comb(k,j)*j**18
                              for j in range(k+1)) for k in range(1,6))
    base = legal*F(401,2400)**18
    assert legal == 356327724014280 and base < F(367,100)
    print("cliques by size",counts,"legal",legal,"base",float(base))


def lattice(sign):
    columns = [(5,0,0),(0,5,0),(3,4,0),(4,-3,0)]
    edges = [(0,2),(0,3),(1,2),(1,3)]
    assert all(sumprod(v,v)==25 for v in columns)
    assert [p for p in combinations(range(4),2)
            if sumprod(*(columns[i] for i in p))] == edges
    words = []
    for w in product((-1,1),repeat=8):
        x,y = w[::2],w[1::2]
        u = [a+sign*b for a,b in zip(x,y)]
        mu = [sumprod(r,u) for r in zip(*columns)]
        assert mu[-1]==0 and all(t%2==0 and abs(t)<=24 for t in mu)
        a,b = mu[0]//2,mu[1]//2
        unary = sum(3*i-2*j for i,j in zip(x,y))
        target = unary+25*sign*sumprod(x,y)
        cross = sum(sumprod(columns[i],columns[j])*u[i]*u[j] for i,j in edges)
        allowed = unary-cross-100
        assert target-2*(a*a+b*b) == allowed
        words.append((a,b,target,allowed))
    # Scale all unnormalized masses by 2^shift to keep integer arithmetic.
    shift = 3200
    raw = [0]*len(words)
    full = proposals = 0
    for i,j in product(range(-15,16),repeat=2):
        cost = 2*(i*i+j*j)
        proposals += 1 << (1000-cost)
        atom = 0
        for k,(a,b,t,d) in enumerate(words):
            e = d+4*(a*i+b*j)-cost
            assert e == t-2*((i-a)**2+(j-b)**2)
            contribution = 1 << (shift+e)
            raw[k] += contribution
            atom += contribution
        assert atom > 0
        full += atom
        if i==j==0:
            center = atom
    assert full == sum(raw)
    target = [1 << (t+120) for a,b,t,d in words]
    ratios = [F(q*sum(target),p*full) for q,p in zip(raw,target)]
    assert max(abs(r-1) for r in ratios) < F(1,2**29)
    # With uncorrected proposal weights, just the central atom gives a
    # lower bound on distortion at a word whose shifted mean vanishes.
    k = next(k for k,(a,b,t,d) in enumerate(words) if a==b==0)
    naive = F(1<<1000,proposals)*F(1<<(shift+words[k][3]),center)
    factor = naive*sum(target)/target[k]
    assert factor > 10**12
    print("sign",sign,"ratio extremes",float(min(ratios)),float(max(ratios)),
          "uncorrected factor at least",float(factor))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    cliques()
    for s in (-1,1):
        lattice(s)
