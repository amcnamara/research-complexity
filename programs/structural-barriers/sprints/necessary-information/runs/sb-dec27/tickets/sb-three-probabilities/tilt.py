"""Rational certificates for the entropy argument, and a separate prefix check."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from sys import path

path.insert(0, str(Path(__file__).resolve().parents[1]/'sb-erasure-mean'))
from counts import span
from finite import extras, histogram, fast


def lower(l,s,n=40):
    # Sum through n, then bound absolute negative coefficients by 1/j.
    return (l-F(1,2)+sum(min(0,l/(j-1)-F(1,j))*s**(j-2)
                         for j in range(3,n+1))-s**(n-1)/(n+1)/(1-s))


def upper(k):
    # Through an odd power for log(1+x)/x after dividing out x.
    x=F(1,2**k-1)
    return sum((-x)**(j-1)/j for j in range(1,6))


def certificate():
    c=F(97,100)
    assert upper(4)<c
    small,other=F(9,10),F(2,3)
    for n,l in [(2,small),(3,other)]:
        slack=n*lower(l,F(1,2))-c*l*l
        assert slack>0
        print("entropy slack above sufficient bound",n,slack)
    cap=other*F(9,7)+(small-other)/2
    assert cap<1
    print("four dimensional mass bound",cap)


def weight(x,v):
    return sum((u&v).bit_count()%2 for u in x)


def grid(k=4,n=9):
    # Every actual prefix contains a basis. Average coloop bits first.
    full=tuple(1<<i for i in range(k))
    checked=0
    for length in range(n-k):
        for ext in extras(k,length):
            xs=full+ext
            cols=sum(1<<i for i in range(k) if weight(xs,1<<i)==1)
            support=[v for v in range(1,1<<k) if not v & cols]
            d={v:weight(xs,v) for v in support}
            assert all(a>=2 for a in d.values())
            val,coeff=fast(k,n,n-1-len(xs),histogram(k,xs))
            norms=[]
            for m in range(k,n+1):
                a=[F(coeff[m][v],val[m]) if not v & cols else F(0) for v in range(1<<k)]
                s=sum(a)
                assert s<=F(k-cols.bit_count(),4+k-cols.bit_count())
                # Alpha(A) on every initial segment of each of two orderings,
                # by the independent-set greedy algorithm with decreasing weights.
                for order in [sorted(support,key=lambda v:d[v]),sorted(support,key=lambda v:-a[v])]:
                    for t in range(1,len(order)+1):
                        base=[]
                        for v in sorted(order[:t],key=lambda v:d[v]):
                            if span(base+[v])>len(base):
                                base.append(v)
                        assert 2*sum(a[v] for v in order[:t])<=(1-s)*sum(F(1,d[v]) for v in base)
                # All two-position transpositions must preserve the spectrum.
                for v in support:
                    if d[v]!=2:continue
                    i,j=[x for x in xs if (v&x).bit_count()%2]
                    for u in support:
                        if ((i^j)&u).bit_count()%2:
                            assert a[u]==a[v^u]
                norms.append(a)
            for a,b,c in product(norms,repeat=3):
                z=sum(max(F(9,10)*x,F(2,3)*y,F(2,3)*w) for x,y,w in zip(a,b,c))
                assert z<=F(9,7)*F(2,3)+(F(9,10)-F(2,3))/2
                checked+=1
    print("ordered count triples",checked)


if __name__=='__main__':
    certificate()
    grid()
