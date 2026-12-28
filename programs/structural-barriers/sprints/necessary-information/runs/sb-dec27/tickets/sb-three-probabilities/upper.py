"""Certificate for high dimensions using omission counts, see upper.md."""
from math import comb
Q=1<<56
BASE=160

def up(a,b):
    return (a+b-1)//b

def scale(gap):
    if not gap:return up(Q*32,9)
    return up(Q*(1<<gap),(1<<gap)-1)

def verify(lo,hi):
    effects=[[scale(max(lo,s)-d) for s in range(d,BASE+hi)] for d in range(1,hi+1)]
    mats=[[[(h, up(Q*comb(BASE-t,h)*comb(t,d-h),comb(BASE,d)))
            for h in range(max(d-t,0), d+1)]
            for d in range(1,hi+1)] for t in range(BASE)]
    v=[Q]*(BASE+hi)
    worst=0
    for ell in range(1,81):
        row=[Q]*(BASE+hi)
        for t in range(BASE):
            best=0
            for d,terms in enumerate(mats[t],1):
                tot=val=0
                for h,w in reversed(terms):
                    u=up(effects[d-1][t+h-d]*v[t+h], Q<<h)
                    val=max(val,u)
                    tot+=w*val
                best=max(best,up(tot,Q))
            row[t]=min(Q,best)
        v=row
        if ell>=7:
            excess=max(v[:2*hi+1])
            score=up(excess*((ell+1)*(ell+2)+18),6)
            if ell in (7,8,20,80):print(lo,hi,ell,excess/Q,score/Q,flush=True)
            worst=max(worst,score)
    print("worst",worst/Q, "tail", excess*200*512**2/Q,flush=True)
    return worst<Q and excess*200*512**2<Q
if __name__=="__main__":
    assert verify(4,8)
    assert verify(9,25)
