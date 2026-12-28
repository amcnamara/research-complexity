"""Small exact checks of the normal-coordinate cover and the two penalty schedules."""
from collections import Counter
from itertools import permutations, product
from math import isqrt

from deficits import ceildiv, decorations, simple


def budgets(n,q):
    """Return first, refined original and canonical bounds in that order."""
    assert n>0 and n%2==0 and q>=192
    c=3+8*(q+11)
    root=isqrt(n-1)+1
    b=q.bit_length()
    base=4+6*root+32*n.bit_length()
    k=max(1,isqrt(n.bit_length()//16))
    L=k*k
    R=64*L*3**(2*L)
    rate=decorations(k).bit_length()+(64*b+8)*k
    orig=base+ceildiv((n+3)*rate,2*c*L)+3*(4*R+1)**2*b
    return simple(n,q,c),orig,base+40000*b*root


def check_budget():
    for n in (2,10,10**4,2**32,2**64,2**80):
        first,original,canonical=budgets(n,192)
        print("budget",n,first,original,canonical)
    # Exact finite sums with a final geometric tail. Split at the crossing.
    checks=0
    for m in list(range(1,120))+[1000,10**6,10**9]:
        for s in {1,2,m//2,m}:
            if not 1<=s<=m:
                continue
            L=1
            total=0
            while 4761*s*L*L<=m:
                total+=4761*s*L
                L*=2
            num=total*L+2*m
            assert num*num<=276**2*m*s*L**2
            assert (64*num+1089*s*L)**2<=19000**2*m*s*L**2
            checks+=1
    print("dyadic sums",checks)


def chart_test(m):
    pts=range(m)
    P=list(permutations(pts))
    trials=0
    for H in P:
        for V in P:
            S={x for x in pts if H[V[x]]!=V[H[x]]}
            # Include an extra marked site even for exactly commuting examples.
            S.add(0)
            invH=[H.index(x) for x in pts]
            invV=[V.index(x) for x in pts]
            ball=S.copy()
            for r in range(1,4):
                ball|=set().union(*({H[x],V[x],invH[x],invV[x]} for x in ball))
                count=0
                for x in pts:
                    hrows=[]
                    row=curr=x
                    for _ in range(r):
                        row=invV[row]
                    for _ in range(2*r+1):
                        curr=row
                        for _ in range(r):
                            curr=invH[curr]
                        line=[curr]
                        for _ in range(2*r):
                            line.append(H[line[-1]])
                        hrows.append(line)
                        row=V[row]
                    assert hrows[r][r]==x
                    if not any(y in S for row in hrows for y in row):
                        assert x not in ball
                        for a,b in zip(hrows,hrows[1:]):
                            assert [V[y] for y in a]==b
                    else:
                        count+=1
                assert len(ball)<=count<=(2*r+1)**2*len(S)
                trials+=1
    return trials


def patch_test():
    # Compare every possible correct anchor on a torus with the formal cover.
    # Mark one corner plus the damaged forward squares, using a twisted seam.
    w=89
    N=w*w
    H=[w*(x//w)+(x+1)%w for x in range(N)]
    V=[(x+w)%N for x in range(N)]
    H[w-1],H[2*w-1]=H[2*w-1],H[w-1]
    bad={0}|{x for x in range(N) if V[H[x]]!=H[V[x]]}
    backH,backV=[0]*N,[0]*N
    for i in range(N):
        backH[H[i]]=i
        backV[V[i]]=i
    dist={x:0 for x in bad}
    line=list(bad)
    for x in line:
        for y in (H[x],V[x],backH[x],backV[x]):
            if y not in dist:
                dist[y]=dist[x]+1
                line.append(y)
    seen=0
    for L in (1,2,4):
        layer={x for x in dist if 16*L<dist[x]<=32*L}
        counts=Counter()
        anchors=set()
        for y in layer:
            cells=set()
            row=y
            for j in range(L):
                x=row
                for i in range(L):
                    cells.add(x)
                    x=backH[x]
                row=backV[row]
            assert len(cells)==L**2
            anchors.update(cells)
        for x in anchors:
            assert dist[x]<=34*L
            sub=set()
            row=x
            for j in range(L):
                u=row
                for i in range(L):
                    assert u not in bad
                    sub.add(u)
                    u=H[u]
                row=V[row]
            assert len(sub)==L**2
            counts.update(sub)
        assert all(counts[x]>=L**2 for x in layer)
        print("seam scale",L,"sites",len(layer),"anchors",len(anchors))
        seen+=len(layer)
    assert seen==sum(d>16 for d in dist.values())


def offsets():
    # Every 2 by 2 pattern allowed by the four nearest directions.
    a,b,c=1,2,3
    def pattern(row):
        return all(row[i]!=row[j] or row[i]==i^j for i in range(4) for j in range(i))
    def phase(row):
        return [o for o in range(4) if all(z==o or row[z]==z^o for z in range(4))]
    ok=[row for row in product((a,b,c),repeat=4) if pattern(row)]
    assert all(len(phase(row))==1 for row in ok)
    counts=[]
    for t in (1,2):
        count=0
        for p,q in product(ok,repeat=2):
            if t==1:
                if (p[1],p[3])!=(q[0],q[2]) or p[0]==q[3]!=2:
                    continue
            else:
                if (p[2],p[3])!=(q[0],q[1]) or p[0]==q[3]!=1:
                    continue
            assert phase(p)[0]==phase(q)[0]^t
            count+=1
        counts.append(count)
    print("local phases",len(ok),counts)


if __name__=="__main__":
    check_budget()
    print("coordinate checks",sum(chart_test(m) for m in range(1,6)))
    patch_test()
    offsets()
