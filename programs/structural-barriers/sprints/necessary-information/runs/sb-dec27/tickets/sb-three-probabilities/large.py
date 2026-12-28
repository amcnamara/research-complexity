"""Integer certificate for the scalar comparison for many transmissions.
A unit probability has value Q. Bounds are rounded outward at every division.
"""
from functools import lru_cache
from itertools import combinations_with_replacement
from math import isqrt
Q=10**40
TOP=100000
END=1_200_000_000
DEN=1<<22


def up(x,d=Q):
    return (x+d-1)//d


@lru_cache(200000)
def power(x,n):
    y=Q
    while n:
        if n&1:
            y=up(y*x)
        x=up(x*x)
        n>>=1
    return y


def times(*xs):
    t=Q
    for x in xs:
        t=up(t*x)
    return t


def verify(base,half,delta,targets):
    # N in [base,99999], u_i in [x0,x1]/DEN, u_j in [y0,y1]/DEN.
    xlow=DEN//2 if half else 0
    def alpha(x,n):return Q-999*min(Q,max(Q//n,(DEN-x)*Q//DEN))//1000
    def cost(i,j,ab,bb,xx,yy,nn):
        xl,xh=xx
        yl,yh=yy
        start,end=nn
        if xl>yh or (xl if i==j else max(xl,yl))*end>(end-1)*DEN:return 0
        xh=min(xh,yh)
        yl=max(xl,yl)
        if i==j:
            z=ab[0]-2+3*i
            h=0
            num=ab[1]*(ab[1]-1)
            den=min(ab[1],6)
            yl=xl
        else:
            z=ab[0]-1+3*i
            h=bb[0]-1+3*(j-i-1)
            num=ab[1]*bb[1]
            den=3
        l=3*(2-j)
        def prob(n):
            return times(power(alpha(xh,n),z),power(alpha(yh,n),h),power(alpha(DEN,n),l))
        p=prob(end)
        p0=prob(start)
        r0=p0+up((Q-p0)*delta,1000)
        def vv(x):
            return max(5*Q//end,(start*x-3*(2*DEN-x))*Q//((2*DEN-x)*(start-1)))
        w=vv(xl)*vv(yl)//Q
        t=(Q-r0)*w//Q*(start-1)
        bound=min(power(Q-t//(3*end),end),up((Q+r0)*power(Q-t//(2*end),end),2*r0))
        return up(num*times(p,bound),den)
    def split(b,k):
        l,h=b[k]
        if l==h:return None
        x=isqrt(l*h) if k in (0,1,4) else (l+h)//2
        return (b[:k]+((l,x),)+b[k+1:],b[:k]+((x+int(k in (0,1,4)),h),)+b[k+1:])
    for (i,j),limit in zip(combinations_with_replacement(range(3),2),targets):
        todo=[((3,END),(3,END) if i!=j else (3,3),(xlow,DEN),(xlow,DEN) if i!=j else (DEN,DEN),(base,TOP))]
        checks=0
        while todo:
            b=todo.pop()
            checks+=1
            q=cost(i,j,*b)
            if q*1000<=limit*Q:continue
            scores=[]
            for k in range(5):
                parts=split(b,k)
                if not parts or b[k][1]-b[k][0]<=int(k in (2,3)):continue
                a,c=parts
                sa=cost(i,j,*a)
                sc=cost(i,j,*c)
                scores.append((max(sa,sc)+min(sa,sc),k,parts))
            if not scores or checks>300000:
                print("fail",i,j,checks,q/Q,b,flush=True)
                return False
            todo.extend(min(scores)[-1])
        print(base,half,i,j,checks,limit,flush=True)
    assert sum(targets)<1000
    return True


if __name__=='__main__':
    assert verify(160,False,66,(300,159,159,106,159,106))
    assert verify(160,True,154,(130,195,195,130,195,130))
