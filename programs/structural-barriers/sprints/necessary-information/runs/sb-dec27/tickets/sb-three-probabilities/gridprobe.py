"""Floating point guide to the scalar majorant. Only large.py is a certificate."""
import numpy as np
from itertools import combinations_with_replacement as cwr

def probe(n,k=6,cut=None, delta=None):
    d=n-(cut or k)
    if delta is None:delta=5.25/d
    u=np.linspace(k/n,1-1/n,61)
    v=np.maximum((k-1)/(n-1),(u/(2-u)*n-3)/(n-1))
    a=u+.096/(n-6)*(1-u)
    def rat(q,w):
        r=delta+(1-delta)*q
        return np.minimum((1-(1-r)*w/3)**(n-1), (1+r)/(2*r)*(1-(1-r)*w/2)**(n-1))
    vi=v[:,None]
    vj=v[None,:]
    def pair(u,v,a,b,xx,yy):return a*b*rat(u*v,xx*yy)
    print(n,k,cut,end=" ")
    m=np.array([3,3,3])
    results=[]
    for i,j in cwr(range(3),2):
        def value(x,y):
            ma=m.copy()
            ma[i]=x
            if i!=j:ma[j]=y
            ma[i]-=1;ma[j]-=1
            h=sum(ma[:i+1])
            l=sum(ma[i+1:j+1])
            rem=sum(ma[j+1:])
            return (x*(x-1)/min(x,6) if i==j else x*y/3)*pair(u[:,None]**h,(u[None,:]**l)*u[-1]**rem,a[:,None]**h,(a[None,:]**l)*a[-1]**rem,vi,vi if i==j else vj)
        sizes=sorted(set([3,4,5,6,7,8,9,10,12,16]+[int(x) for x in np.geomspace(18,4*n,18)]))
        q=np.maximum.reduce([value(x,y) for x in sizes for y in (sizes if i!=j else [x])])
        if i==j:
            q=q[:,0];mx=q.max();t=u[q.argmax()]
        else:
            q=np.triu(q);mx=q.max();t=u[np.array(np.unravel_index(q.argmax(),q.shape))]
        results.append(mx);print(np.round(t,2),end=" ")
    print(np.round(results,3), round(sum(results),3))
if __name__=="__main__":
    for n in (60,100,150,200,300,500,1000,5000):probe(n,6,n//2)
