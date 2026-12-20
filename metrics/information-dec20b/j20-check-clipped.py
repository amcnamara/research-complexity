"""Exact finite checks for unequal weights, a deterministic list and endpoint loss."""
from fractions import Fraction as F
from itertools import product


def weighted(w,rows):
    return tuple(sum(x*y for x,y in zip(w,col)) for col in zip(*rows))


def clip(p,q,b):
    return tuple(min(y,b*x) for x,y in zip(p,q))


def overlap(p,q):
    return sum(map(min,p,q))


def bound(w,p,rows,b):
    c = [clip(p,q,b) for q in rows]
    lost = overlap(p,weighted(w,rows))-overlap(p,weighted(w,c))
    charge = sum(x*max(1-b*x,0) for x in w)
    assert 0<=lost<=charge<=F(len(w),4*b)
    return lost,charge


def triangle(n):
    return [(F(i,n),F(j,n),1-F(i+j,n))
            for i in range(n+1) for j in range(n-i+1)]


def greedy(w,p,rows,b):
    c = [clip(p,q,b) for q in rows]
    r = weighted(w,c)
    def norm(d):
        return sum(z*z/t for z,t in zip(d,p) if t)
    e = [0]*len(p)
    for k in range(1,11):
        e = min(([x+y-z for x,y,z in zip(e,row,r)] for row in c),key=norm)
        assert norm(e)<=k*b
        assert all(t or not z for t,z in zip(p,e))
        assert sum(map(abs,e))**2<=k*b


def discontinuity(n):
    # n points in the first group, n^2 in the second and a dummy.
    d = F(1,2*n*n)
    p = (n*d,)*n+(d,)*(n*n)+(0,)
    rows = [tuple((n-1)*d+int(i==j)*n*d for j in range(n))
            +(0,)*(n*n)+(F(1,2),) for i in range(n)]
    assert all(sum(r)==1 for r in rows)
    clipped = [clip(p,r,2) for r in rows]
    assert overlap(p,weighted([F(1,n)]*n,clipped))==F(1,2)
    assert overlap(p,rows[0])==F(1,2)-(n-1)*d
    assert all(F(1,2)-(n-k)*d+k*d<F(1,2) for k in range(1,n//2))


if __name__=="__main__":
    assert bound([F(3,4),F(1,4)], [F(3,4),F(1,4)],[(1,0),(0,1)],2)==(F(1,8),)*2
    rows = [(1,0,0),(0,1,0),(0,0,1),(F(1,2),F(1,2),0)]
    cnt = 0
    for p,w,b in product(triangle(4),triangle(5),(1,2,F(7,2),8)):
        cases = [rows[:3],rows[1:],rows[:2]+rows[-1:]]
        for r in cases:
            bound(w,p,r,b)
            if w[0]==F(1,5):
                greedy(w,p,r,b)
            cnt += 1
    print("loss controls",cnt,"greedy lists",len(triangle(4))*5*4*3)
    for n in (4,8,16,32):
        discontinuity(n)
    print("discontinuities",4)
