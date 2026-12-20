"""Boxes with extreme coefficients, binary comparison partitions and Fourier tails."""
from fractions import Fraction as F
from itertools import product
from cmath import exp,pi
from math import log

def forms(x,M):
    return (M*(x[0]+x[3]-x[6])+F(x[1]+x[2],10000),
            M*(x[2]-x[4])+F(x[5]+x[7],9000),
            F(x[0]+x[5]+x[7]+x[8],7000))

def boxes():
    r=3
    R=r**2
    B=R+r*r
    mesh=F(1,r*(1+2*B*3))
    counts = []
    for M in [1,8,100,10**80]:
        data={}
        for x in product((0,1),repeat=9):
            if x[3]+x[4]!=x[8]:
                continue
            y=forms(x,M)
            b= -M*x[6]+F(x[1]+2*x[8],10000)
            data[x]=(b,y,b-sum(t*t for t in y))
        bm=max(t[0] for t in data.values())
        em=max(t[2] for t in data.values())
        assert bm-em <= R
        kept = {}
        for b,y,e in data.values():
            if bm-b > R+r*r or max(map(abs,y))>B:
                assert e < em-r*r
                continue
            key=tuple(t//mesh for t in (b-bm,*y))
            kept.setdefault(key,[]).append(e)
        assert all(max(row)-min(row)<=F(1,r) for row in kept.values())
        counts.append((len(data),sum(map(len,kept.values())),len(kept)))
    return counts

def decisions(a,b,m):
    # Equality slot and first strict bit after a common prefix.
    yield a==b
    for i in range(m):
        yield (a>>(i+1))==(b>>(i+1)) and (a>>i)&1==0 and (b>>i)&1==1

def compare():
    count = 0
    for m in range(1,8):
        for a,b in product(range(2**m),repeat=2):
            assert sum(decisions(a,b,m)) == int(a<=b)
            count += 1
    return count

def phases():
    count = 0
    for n in (3,5,11,29,73):
        for u in range(n):
            coeffs=[sum(exp(-2j*pi*x*t/n) for x in range(u+1))/n for t in range(n)]
            assert sum(map(abs,coeffs))<=3+log(n)
            for x in range(n):
                val=sum(c*exp(2j*pi*x*t/n) for t,c in enumerate(coeffs))
                assert abs(val-int(x<=u))<1e-11
                count+=1
    return count

if __name__ == '__main__':
    print('boxes (initial,kept,cells)',boxes())
    print('prefixes, Fourier probes',compare(),phases())
