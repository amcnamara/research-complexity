"""Exhaust adaptive signed orientation counts on a guard and one triple."""
from functools import cache
from itertools import product
from fractions import Fraction as F

words=list(product((0,1),repeat=4))
forms=list(product((-1,0,1),repeat=4))
sign=[(-1)**(a+b*c*d) for a,b,c,d in words]
answers=[]
for form in forms:
    raw=[]
    for w in words:
        pairs=tuple((x,1-x) for x in w)
        count=sum(pair[int(c<0)] for pair,c in zip(pairs,form) if c)
        assert count==sum(x*c for x,c in zip(w,form))+form.count(-1)
        raw.append(count)
    answers.append(raw)


@cache
def variation(indices, depth):
    if not depth:
        return abs(sum(sign[i] for i in indices))
    best=0
    for row in answers:
        cells={}
        for i in indices:
            cells.setdefault(row[i],[]).append(i)
        score=sum(variation(tuple(group),depth-1) for group in cells.values())
        best=max(best,score)
    return best


def matrix(k):
    if k==0:
        return [[1]]
    m=matrix(k-1)
    h=len(m)
    return ([r+[-v for v in r]+[int(i==j) for j in range(h)]
             for i,r in enumerate(m)]+[r+r+[0]*h for r in m])


if __name__=="__main__":
    v=[F(variation(tuple(range(len(words))),j),4*len(words)) for j in range(3)]
    print(len(forms),"forms, exact adaptive TV",v)
    assert v[0]==0 and 0<v[1]<v[2]<=F(1,4)
    for k in range(3):
        rows=matrix(k)
        cols=len(rows[0])
        assert cols==(k+2)*2**k//2
        seen=set()
        for w in product((0,1),repeat=cols):
            y=[]
            for row in rows:
                pos=sum(x for x,c in zip(w,row) if c==1)
                neg=sum(x for x,c in zip(w,row) if c==-1)
                y.append(pos+sum(1-x for x,c in zip(w,row) if c==-1)-row.count(-1))
                assert y[-1]==pos-neg
            seen.add(tuple(y))
        assert len(seen)==2**cols
        print(k,"matrix words",len(seen))
