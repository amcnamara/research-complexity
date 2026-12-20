"""Exact small tests of menu incompatibility, the path sign and TV trimming."""
from itertools import combinations, product
from random import Random
from fractions import Fraction as F

rng=Random(2411)


def balanced(n,mask):
    return n<=3*mask.bit_count()<=2*n


def paths():
    # Enumerate ALL low-change balanced cuts, including their two orientations.
    n=64
    used=set()
    accepted=attempts=0
    while accepted<64:
        assert attempts<100
        attempts+=1
        order=rng.sample(range(n),n)
        prefixes=[0]
        for v in order:
            prefixes.append(prefixes[-1]^(1<<v))
        low=set()
        for k in range(1,4):
            for positions in combinations(range(1,n),k):
                word=0
                for i in positions:
                    word^=prefixes[i]
                if balanced(n,word):
                    low.add(word)
                    low.add(word^((1<<n)-1))
        if low.isdisjoint(used):
            used.update(low)
            accepted+=1
    assert 3**30>2**47 and 20**20<64*19**19
    return accepted,len(used)


def phase(x,path):
    return (-1)**sum(((x>>a)&1)*((x>>b)&1) for a,b in zip(path,path[1:]))


def cut():
    # Exact Gram norm via Walsh row orthogonality on the cross adjacency.
    count=0
    for n in range(3,11):
        p=list(range(n))
        for left in range(1<<n):
            if not balanced(n,left):
                continue
            cross=[i for i in p[:-1] if ((left>>i)^(left>>(i+1)))&1]
            selected=max((cross[r::3] for r in range(3)),key=len)
            assert 3*len(selected)>=len(cross)
            assert all(b-a>=3 for a,b in zip(selected,selected[1:]))
            # Images of all row vectors under the binary crossing matrix.
            images=[]
            for x in range(1<<n):
                if x&~left==0:
                    images.append(((x>>1)^(x<<1))&~left&((1<<n)-1))
            distinct=set(images)
            assert len(distinct)>=1<<len(selected)
            assert all(images.count(v)*len(distinct)==len(images) for v in distinct)
            count+=1
    return count


def menus():
    n=6
    p=[rng.sample(range(n),n) for _ in range(4)]
    labels=(1,2,4,8)
    # Compare the exact TV of dropping the signs for every subset of labels.
    for kept in range(16):
        lost=0
        for j,w,x in product(range(4),range(2),range(1<<n)):
            sign=(-1)**w*phase(x,p[j])
            exact=labels[j]*(2+sign)
            partial=exact if kept>>j&1 else labels[j]*2
            lost+=abs(exact-partial)
        assert F(lost,8*sum(labels)*(1<<n))==F(
            sum(v for j,v in enumerate(labels) if not (kept>>j&1)),4*sum(labels))
    # Positive target with a second bit at every selector and data site.
    def h(y):
        data=y>>2
        return (-1)**(y>>8).bit_count()*phase(data,p[y&3])
    checks=0
    for i in range(8):
        for z in range(1<<16):
            if not ((z>>i)&1 or (z>>(8+i))&1):
                assert sum(h(z|(a<<i)|(b<<(8+i))) for a,b in product(range(2),repeat=2))==0
                checks+=1
    return checks


def trims():
    # Adversarial mixtures reuse selectors, alter marginals, and use different cuts.
    # Use integer masses. The target denominator is 4*2^n*sum(pi).
    n=6
    paths=[rng.sample(range(n),n) for _ in range(4)]
    pi=(1,3,4,8)
    N=1<<n
    denom=4*N*sum(pi)
    masks=(7,21,35)
    cases=violations=nonempty=0
    for trial in range(40):
        tables=[]
        total=0
        for mask in masks:
            t={}
            for j,w in product(range(4),range(2)):
                a=[rng.randrange(5) for _ in range(N)]
                b=[rng.randrange(5) for _ in range(N)]
                a[rng.randrange(N)&mask]+=rng.choice((0,20,90))
                b[rng.randrange(N)&~mask]+=rng.choice((0,20,90))
                weight=rng.randrange(5)
                arr=[weight*a[x&mask]*b[x&~mask] for x in range(N)]
                total+=sum(arr)
                t[j,w]=arr
            tables.append(t)
        for T in (1,2,5,13):
            ref_lost=target_lost=full=changed=retained=tv=0
            for j,w in product(range(4),range(2)):
                values=[t[j,w] for t in tables]
                deleted=[]
                for m,v in zip(masks,values):
                    a=[0]*N
                    b=[0]*N
                    for x,y in enumerate(v):
                        a[x&m]+=y
                        b[x&~m]+=y
                    cap=T*total*2*pi[j]*8
                    bad=[denom*max(a[x&m],b[x&~m])>cap for x in range(N)]
                    deleted.append(bad)
                    # On the rectangle of surviving rows and columns, test (3).
                    val=sum((-1)**w*phase(x,paths[j])*y for x,y in enumerate(v) if not bad[x])
                    # Every cut splits at least one edge, hence eta <= 1/sqrt(2).
                    assert 2*(val*denom)**2<=(T*total*2*pi[j]*N)**2
                for x in range(N):
                    g=(-1)**w*phase(x,paths[j])
                    bad=any(d[x] for d in deleted)
                    lower=-1 if bad else g
                    ref=pi[j]*2
                    target=pi[j]*(2+g)
                    value=sum(v[x] for v in values)
                    comp=sum(v[x]*g for d,v in zip(deleted,values) if not d[x])
                    assert lower*value<=comp
                    if bad and comp<0:
                        violations+=1  # zeroing the union fails pointwise
                    if bad:
                        ref_lost+=ref
                        target_lost+=target
                    full+=lower*target
                    changed+=lower*value
                    retained+=comp
                    tv+=abs(target*total-value*denom)
            assert T*ref_lost<=2*denom and T*target_lost<=3*denom
            assert changed<=retained
            assert tv>=full*total-changed*denom
            assert full>=denom//2-2*target_lost
            cases+=1
            nonempty+=int(ref_lost>0)
    assert violations and nonempty
    return cases,nonempty,violations


if __name__=="__main__":
    print("paths and low-change balanced cuts",paths())
    print("crossing ranks",cut(),"proper projections",menus())
    print("trim cases, active, zeroing failures",trims())
