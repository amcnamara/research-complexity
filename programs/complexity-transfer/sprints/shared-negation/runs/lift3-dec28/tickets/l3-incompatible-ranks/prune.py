"""Exhaust the raw cube for one two-round permission filter."""
from itertools import product
from collections import Counter

out=Counter()
# Two optional blocks, two permissions and a rigid site with one
# spare bit. Its two hits for target zero are in the same coset.
lists=[[0,4,5,20,16],[0,8,10,24],[0,1],[0,2],[0,0,29]]
N=sum(map(len,lists))
sites=[]
k=0
for L in lists:
    sites.append([(1<<(i+k),a) for i,a in enumerate(L)])
    k+=len(L)


def column_row(r):
    z=0
    for _,v in r:
        z^=v
    return z==0


rows=[sum(p for p,_ in r) for r in product(*sites) if column_row(r)]


def data(x):
    return [[(p,v) for p,v in L if x&p] for L in sites]


def compute(x):
    A,B,T,U,R=data(x)
    targets={v for p,v in R}
    if len(targets)>1:
        return x,1,'early'
    if not targets or not T or not U:
        return 0,0,'absent'
    t=targets.pop()
    # A unique coset supplies both signs. On an earlier failure
    # bypass the later rival tests by their earlier presence flag.
    for DA,DB in [(21,26),(16,0),(0,0)]:
        a={v&~DA for p,v in A}
        b={v&~DB for p,v in B}
        if len(a)>1 or len(b)>1:
            return x,1,'late'
        if not a or not b:
            return 0,0,'empty'
        c,d=a.pop(),b.pop()
        if DA==DB==0:
            req=t^c^d
            if req & ~3:
                return 0,0,'target'
            keepT=[p for p,v in T if v==req&1]
            keepU=[p for p,v in U if v==req&2]
            if not keepT or not keepU:
                return 0,0,'permission'
            return sum(p for p,v in A+B+R)+sum(keepT+keepU),1,'trim'
        A=[(p,v) for p,v in A if not ((t^v^d)&~(3|DB))]
        B=[(p,v) for p,v in B if not ((t^v^c)&~(3|DA))]
    raise AssertionError


result=[compute(x) for x in range(1<<N)]
for x,(y,guard,reason) in enumerate(result):
    assert y&x==y
    support=0
    for row in rows:
        if x&row==row:
            assert row&y==row and guard
            support|=row
    assert (not support) or (y and guard)
    out['words']+=1
    out['rows retained']+=bool(support)
    out['rejections']+=not guard
    out['shrink']+=bool(support and x!=y)
    out['late rivals']+=reason=='late'
    if support and x>>13 in [1,2]:
        out['partial rigid positives']+=1
    for j in range(N):
        if not x>>j&1:
            z,g,_=result[x|(1<<j)]
            assert y&z==y and guard<=g
            out['ordered edges']+=1

# Add optional banks in either order. The two leftmost lists
# have a raw zero and one possible direction each, the other
# two allow either just the row or both values. The spare rigid
# bit is available in either value.
for i,j in product(range(5),range(4)):
    previous=None
    for u,v in product(range(2),repeat=2):
        x=(1|(1<<i)|1<<5|1<<(5+j)|1<<9|u<<10|1<<11|v<<12|3<<13)
        y,g,mode=result[x]
        assert g and mode=='trim'
        if previous is not None:
            assert y==previous
        else:
            previous=y
        assert y==(1|1<<5|1<<9|1<<11|3<<13)
        out['constant images']+=1
        for h in (9,11):
            if x>>(h+1)&1:
                neg=x^(1<<h)
                assert result[neg][0:2]==(0,0)
                out['needed deletions']+=1
assert out['partial rigid positives'] and out['late rivals']
print(dict(out))


def swap(x):
    # A second monitor on an overlapping relabelled list of sites.
    b=(x^(x>>6))&7
    return x^b^(b<<6)


def both(x):
    return result[x][0]&swap(result[swap(x)][0])


def stabilize(x):
    for depth in range(N+1):
        z=both(x)
        if z==x:
            return z,depth
        x=z
    raise AssertionError


pairs=Counter()
stopped=[stabilize(x) for x in range(1<<N)]
for x,(z,d) in enumerate(stopped):
    pairs['max rounds']=max(pairs['max rounds'],d)
    assert stopped[z][0]==z
    for j in range(N):
        if x>>j&1:
            y=x^(1<<j)
            if not result[x][0]>>j&1:
                assert stopped[y][0]==z
                pairs['equal after iteration']+=1
                pairs['unequal after one']+=both(x)!=both(y)
assert pairs['unequal after one']
print(dict(pairs))
