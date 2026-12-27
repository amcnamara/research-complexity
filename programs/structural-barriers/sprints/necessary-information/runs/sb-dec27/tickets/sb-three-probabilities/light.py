"""Finite tests at arbitrary prefix and tail lengths from a low-weight basis."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement
from collections import Counter
from pathlib import Path
from sys import path
path.insert(0,str(Path(__file__).resolve().parents[1]/'sb-erasure-mean'))
from counts import rank_law, span
from finite import histogram, each_bit
from tilt import lower,upper


def codes(t):
    # A basis word meets positions with equal previous columns up to permutation.
    # Adding one word splits each block. Newly used positions have no earlier bits.
    if not t:
        yield ()
        return
    bit=1<<(len(t)-1)
    for earlier in codes(t[:-1]):
        def choose(rows,left,kept,changed):
            if not rows:
                if left or changed:
                    yield kept+(bit,)*left+changed
                return
            x=rows[0]
            m=rows.count(x)
            for j in range(min(left,m)+1):
                yield from choose(rows[m:],left-j,kept+(x,)*(m-j),changed+(bit+x,)*j)
        for xs in choose(earlier,t[-1],(),()):
            if span(xs)<len(t): continue
            yield xs


def words(k,xs):
    return tuple(sum(((v&x).bit_count()%2)<<i for i,x in enumerate(xs)) for v in range(1<<k))


def weight2(k,xs):
    w=words(k,xs)
    if any(u.bit_count()==1 for u in w):
        return None
    return span(i for i,u in enumerate(w) if u.bit_count()==2)


def light(k,r):
    for xs in codes((2,)*r+(3,)*(k-r)):
        if weight2(k,xs)==r:
            yield xs


@cache
def factors(k,d):
    # Common denominator 2^(k^2) covers all b up to k-1, including the fresh y.
    w=1<<(k*k)
    out=[]
    for b in range(k):
        u=w*rank_law(b,d)[d]
        v=w*rank_law(b+1,d)[d]
        a=(v-u)/((1<<d)-1) if d else F(0)
        assert u.denominator==v.denominator==a.denominator==1
        out.append((int(u),int(v),int(a)))
    return out


def arrays(k,xs):
    # j positions from the prefix with y adjoined, and b additional fresh rows.
    # Sum without y and with y separately over subsets of the ordinary prefix.
    n=len(xs)
    tot=[[0]*(n+2) for b in range(k)]
    neg=[[[0]*(1<<k) for j in range(n+2)] for b in range(k)]
    for (j,ort),mult in histogram(k,xs).items():
        d=ort.bit_count().bit_length()-1
        vs=tuple(each_bit(ort-1))
        for b,(u,v,a) in enumerate(factors(k,d)):
            tot[b][j]+=mult*u
            tot[b][j+1]+=mult*v
            if a:
                row=neg[b][j+1]
                for w in vs:
                    row[w]+=mult*a
    for b in range(k):
        for j,t in enumerate(tot[b]):
            row=neg[b][j]
            if t:
                yield (b,j,t,row)
            else:
                assert not any(row)


def envelope(k,xs):
    peak=[(0,1)]*(1<<k)
    for _,_,t,row in arrays(k,xs):
        for v,x in enumerate(row):
            if x*peak[v][1]>t*peak[v][0]:
                peak[v]=(x,t)
    return sum(F(x,y) for x,y in peak)


def constants():
    c=upper(5)
    a,b=F(89,100),F(167,250)
    for m,l in [(2,a),(3,b)]:
        assert m*lower(l,F(5,9))>c*l*l
    # Lower bounds on the two square roots for weighted Cauchy.
    x,y=F(94339,100000),F(81731,100000)
    assert x*x<a and y*y<b
    bound=a+2*b-2*(x+2*y)**2/(6+F(29,6))
    assert bound<1
    print("five dimensional maximum mass when the light words do not span",bound)


def check(k):
    total=0
    for r in range(k,-1,-1):
        count=0
        best=F(-1)
        for xs in light(k,r):
            s=envelope(k,xs)
            assert s<=1
            if s>best: best,case=s,xs
            count+=1
        print(k,r,count,best,case,flush=True)
        total+=count
    print("total",total)


if __name__=="__main__":
    constants()
    check(5)
