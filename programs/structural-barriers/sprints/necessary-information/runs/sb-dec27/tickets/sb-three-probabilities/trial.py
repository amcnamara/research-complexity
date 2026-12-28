"""Diagnostics on the finite transition comparison. No rounding certificate."""
from explore import masks
from itertools import combinations_with_replacement
from math import comb
import numpy as np
def finite(n,k,b=None,step=.125,verbose=1):
 if not b:b=k
 h=masks(n)
 u=np.arange(n+1)
 f=2.**u-1
 M=np.ones((n+1,n+1))
 for m in range(k,n):
    for j in range(1,n+1):
        M[m,j]=M[m,j-1]/(1-2.**(j-1-m)) if j<=min(b,m) else M[m,j-1]
 moves=h*M[:,None,:]
 # start with ratio matrix f-tilt for each pair of counts
 tilt=h*f/np.maximum(1.e-80,(h@f)[:,:,None])
 def law(k,p,low=False):
    a=np.array([comb(n,m)*p**m*(1-p)**(n-m) if k<=m<n else 0. for m in range(n+1)])
    if low:a*=u*2.**(-u)
    else:a/=M[:,-1]
    return a/a.sum()
 ps=np.linspace(0,1,round(1./step)+1)
 lower=np.array([law(k,p,True) if p else 1.*(u==k) for p in ps[:-1]])
 upper=np.array([law(b,p) if p<1 else 1.*(u==n-1) for p in ps[1:]])
 def matrix(w):
    a=w[k:n,None,None]
    # On any increasing input, majorize each random row using the upper tail envelope.
    tails=moves[k:n,:,::-1].cumsum(axis=-1)[:,:,::-1]
    z=np.sum(a*np.maximum.accumulate(tails,axis=0),axis=0)
    return np.maximum(z-np.pad(z[:,1:],((0,0),(0,1))),0.)
 Trans=[matrix(w) for w in upper]
 def norm(v):
    return np.maximum.accumulate((v[1:]/f[1:])[::-1])[::-1]
 # coarsest method, both variable multiplicity costs pulled inside the expectation
 def adv(w,v,extra,kind=None):
    t=Trans[w]
    for _ in range(extra):v=t@v
    if kind is None:return v
    scores=0
    for l in range(3,3*n+1):
        scores=np.maximum(scores,v*(l if kind==1 else l*(l-1)/min(l,6)))
        v=t@v
    return scores
 allm=np.zeros((len(upper),len(upper),n+1))
 for i,p in enumerate(lower):
    t=np.einsum('a,abc->bc',p,tilt)
    allm[i]=lower@t
 def rankeval(i,j):
    g=adv(-1,f,3*(2-j))
    score=[]
    for y in range(len(upper)):
        v=adv(y,g,2+3*(j-i-1),1) if i!=j else g
        for x in (range(y+1) if i!=j else (y,)):
            w=adv(x,v,3*i+1+(i!=j),2 if i==j else 1)
            score.append(((allm[x,y,1:]@norm(w))/(1 if i==j else 3),x,y))
    return max(score)
 r=[rankeval(i,j) for i,j in combinations_with_replacement(range(3),2)]
 if verbose:print(n,k,b,step,round(sum(z[0] for z in r),4),[(round(x,3),y,z) for x,y,z in r],flush=True)
 return sum(z[0] for z in r)
if __name__=="__main__":
 for n in (13,16,20,30,45):
    for k in (6,n//2+1,n-4):
        finite(n,k,k,1/12)
