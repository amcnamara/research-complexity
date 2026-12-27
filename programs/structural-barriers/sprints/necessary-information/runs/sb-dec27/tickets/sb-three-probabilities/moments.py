"""Exploratory exact tests for third moments."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as choices, product
from pathlib import Path
from sys import path, argv
path.insert(0, str(Path(__file__).resolve().parents[1]/'sb-erasure-mean'))
from finite import histogram, extras, fast
from obstruction import scores, value
from math import comb, prod


def grid(k,n):
    peak=F(0)
    peak_info=None
    total=0
    fails=0
    for l in range(n-k):
        for ext in extras(k,l):
            xs=tuple(1<<j for j in range(k))+ext
            D,A=fast(k,n,n-1-len(xs),histogram(k,xs))
            cov={(i,j):sum(x*y for x,y in zip(A[i],A[j])) for i in range(k,n) for j in range(k,n)}
            for i,j,h in choices(range(k,n),3):
                total+=1
                triples=sum(x*y*A[h][u^v] for u,x in enumerate(A[i]) if x
                           for v,y in enumerate(A[j]) if y)
                if not triples:continue
                c=sorted([D[h]*cov[i,j],D[j]*cov[i,h],D[i]*cov[j,h]])
                bound=c[0]+c[1]
                if triples>bound:fails+=1
                if not bound:raise ValueError((k,n,xs,i,j,h,triples,c))
                if triples*peak.denominator>bound*peak.numerator:
                    peak=F(triples,bound)
                    peak_info=xs,(i,j,h),triples,c
    assert fails==0
    print(k,n,peak,peak_info,total,fails,flush=True)
    return total


def prefix():
    # The reciprocal failure in the parent. Normalize pointwise as in its (2).
    d,n=4,17
    rows=[(F(comb(d,j),2**(d+1)),tuple(value(d,scores(n,d,m),j,sign)
           for m in (5,6,7))) for j in range(d+1) for sign in (-1,1)]
    fgh=sum(w*prod(xs) for w,xs in rows)
    pairs=[sum(w*prod(xs[:j]+xs[j+1:]) for w,xs in rows) for j in range(3)]
    assert sum(w*xs[0]/xs[1] for w,xs in rows)>1
    assert fgh>=max(pairs)
    print("reciprocal control",fgh,pairs)
    # Conditional masks with one prescribed outside row and a different fixed
    # direction at each leaf. Average over the four values of the new row.
    outcomes=[tuple(int(y not in (0,q)) for q in (1,2,3)) for y in range(4)]
    assert sum(map(prod,outcomes))==0
    assert all(sum(prod(xs[:j]+xs[j+1:]) for xs in outcomes)==1 for j in range(3))
    print("conditional pair scores 1/4, triple score 0")


if __name__=="__main__":
    prefix()
    n=int(argv[1]) if len(argv)>1 else 9
    print("total",sum(grid(k,n) for k in range(2,min(n,7))))
