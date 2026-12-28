"""Floating point diagnostics only. Evaluate sequential bounds at fixed counts."""
import numpy as np
from math import comb
from itertools import combinations_with_replacement


def masks(n):
    h=np.zeros((n+1,n+1,n+1))
    for a in range(n+1):
        for b in range(a+1):
            for j in range(max(0,a+b-n),b+1):
                h[a,b,j]=h[b,a,j]=comb(a,j)*comb(n-a,b-j)/comb(n,b)
    return h


def probe(n,k,h):
    a=np.arange(n+1,dtype=float)
    weights=np.ones((n+1,n+1))
    for m in range(k,n+1):
        for j in range(1,n+1):
            weights[m,j]=weights[m,j-1]/(1-2.**(j-1-m)) if j<=k else weights[m,j-1]
    v=2.**a-1
    move=h*weights[:,None,:]
    cov=h@v
    R=range(k,n)
    def beta(x):
        data=[]
        for i,j in combinations_with_replacement(range(3),2):
            others=sorted(list(x)*3,reverse=True)
            others.remove(x[i])
            others.remove(x[j])
            f=v.copy()
            for a in others:
                f=move[a]@f
            data.append((h[x[i],x[j]]@f)/cov[x[i],x[j]])
        return np.array(data)
    if n-k>19:R=sorted(set(np.linspace(k,n-1,13).astype(int)))
    d={x:beta(x) for x in combinations_with_replacement(R,3)}
    q=np.array(list(d.values()))
    cost=np.array([2,3,3,2,3,2])
    z=max(d,key=lambda j:d[j]@cost)
    print(n,k,"max",round(d[z]@cost,4),z,d[z].round(3),"sep",round(q.max(0)@cost,4),q.max(0).round(3),flush=True)


if __name__=="__main__":
    for n in (13,15,20,25,32,40,50,65,80):
        h=masks(n)
        for k in (6,n//2+1,n-4):
            probe(n,k,h)
