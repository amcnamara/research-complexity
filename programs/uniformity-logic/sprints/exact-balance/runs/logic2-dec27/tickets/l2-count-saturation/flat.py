"""Test label masses on flat cores, their face assignments and cuts to an arbitrary exterior."""
from collections import Counter, defaultdict
from itertools import product
from math import comb, factorial

from scores import edge, flags, layers, torus, witnesses, twos
from growth import cycles
from routes import walks, connected, small
from blocks import disjoint


def red(period,i,j):
    a,b,d=period
    q,j=divmod(j,d)
    return (i-q*b)%a,j


def periods(f,flat=True):
    for a in range(1,f+1):
        if f%a:
            continue
        d=f//a
        for b in range(a):
            period=(a,b,d)
            if flat:
                if a%2 or (b+d)%2 or a<=8:
                    continue
                if any(red(period,i,j)==(0,0) for j in range(1,9) for i in range(-8,9)):
                    continue
            yield period


def swap(p):
    a,b,d=p
    return next(q for q in periods(a*d) if red(q,0,a)==red(q,d,b)==(0,0))


def indexer(period):
    a,b,d=period
    def site(i,j,side):
        i,j=red(period,i,j)
        return (side*a+i)*d+j
    return site


def build(period):
    a,b,d=period
    v=indexer(period)
    g=[set() for _ in range(2*a*d)]
    mid={}
    faces=[]
    X=set()
    for i in range(a):
        for j in range(d):
            row=[v(i,j,0),v(i+1,j,1),v(i,j+1,0),v(i,j,1),v(i-1,j,0),v(i,j-1,1)]
            face=[]
            for k,(x,y) in enumerate(zip(row,row[1:]+row[:1])):
                face.append(x)
                if k in ((0,2) if (i+j)%2==0 else (3,5)):
                    key=tuple(sorted((x,y)))
                    if key not in mid:
                        t=len(g)
                        mid[key]=t
                        g.append(set())
                        edge(g,x,t)
                        edge(g,t,y)
                        if k in (0,3):
                            X.add(t)
                    t=mid[key]
                    assert (t in X)==(k in (0,3))
                    face.append(t)
                elif y not in g[x]:
                    edge(g,x,y)
            assert len(face)==8
            faces.append(face)
    assert len(g)==3*a*d and len(X)*2==a*d
    return g,faces,X


def canonical(faces,starts,colour=()):
    """Traverse across each directed edge in order and record all identifications."""
    crossings=defaultdict(list)
    for i,f in enumerate(faces):
        for orient in (f,f[::-1]):
            for k,v in enumerate(orient):
                row=orient[k:]+orient[:k]
                crossings[v,row[1]].append((i,row))
    assert all(len(v)==2 for v in crossings.values())
    def code(start):
        todo=[start]
        seen={start[0]}
        labels={}
        out=[]
        for i,row in todo:
            for x,y in zip(row,row[1:]+row[:1]):
                out.append(2*labels.setdefault(x,len(labels))+int(x in colour))
                p,q=crossings[x,y]
                j,other=p if p[0]!=i else q
                assert j!=i
                if j not in seen:
                    todo.append((j,other))
                    seen.add(j)
        assert len(seen)==len(faces)
        return tuple(out)
    best=None
    aut=0
    for start in starts:
        vec=code(start)
        if best is None or vec<best:
            best,aut=vec,1
        elif vec==best:
            aut+=1
    return best,aut


def key(g,F,X,pendant):
    def starts():
        for i,face in enumerate(F):
            for row in (face,face[::-1]):
                for k,x in enumerate(row):
                    if len(g[x])==2 and len(g[row[(k+3)%8]])==2:
                        if not pendant or x in X:
                            yield i,row[k:]+row[:k]
    return canonical(F,starts(),X if pendant else ())


def append(g,v):
    g.append(set())
    edge(g,v,len(g)-1)
    return len(g)-1


def decorate(g,X):
    h=[row.copy() for row in g]
    for x in sorted(X):
        append(h,x)
    return h


def core_check(f):
    bare={}
    leaf={}
    reps=list(periods(f))
    for p in reps:
        g,F,X=build(p)
        if p==(10,0,10):
            assert (g,F)==torus(10)
        assert {frozenset(c) for c in cycles(g)}=={frozenset(c) for c in F}
        code,m=key(g,F,X,False)
        q=swap(p)
        assert m==f*(1+int(p==q))
        assert bare.setdefault(code, (m,min(p,q)))==(m,min(p,q))
        code,h=key(g,F,X,True)
        assert h==f and code not in leaf
        leaf[code]=h
        opp={face[i-4]:x for face in F for i,x in enumerate(face) if len(g[x])==2}
        assert len(opp)==2*f
        decorated=decorate(g,X)
        for r in range(len(decorated)):
            if r<len(g):
                assert witnesses(g,r)==({opp[r]} if r in opp else set())
                count=len(tuple(layers(g,r))[2]&X)
                assert count==(0 if r in opp and opp[r] not in X else 2)
            W=witnesses(decorated,r)
            assert bool(W)==(r<len(g))
            if r in opp and opp[r] not in X:
                assert W=={opp[r]}
            else:
                assert all(x>=len(g) for x in W)
    n=f*3
    mass=sum(factorial(n)//m for m,t in bare.values())
    assert 2*f*mass==factorial(n)*len(reps)
    assert len(leaf)==len(reps)
    print("f",f,"lattices",len(reps),"plain classes",len(bare),
          "leaf classes",len(leaf),"plain mass bits",mass.bit_length())


def wins(g,r,dummies):
    # First compute the two elementary votes, then the route test explicitly.
    real,common=flags(g,r)
    assert real==witnesses(g,r)
    ok=common-dummies
    for x in real-common-dummies:
        through=defaultdict(list)
        for p in walks(g,r):
            if p[-1]==x:
                through[p[-2]].append(p)
        if any(connected(paths,lambda p,q:small(g,p,q)) for paths in product(*through.values())):
            ok.add(x)
    return (bool(real-dummies),bool(ok),bool(common-dummies),
            any(len(g[x])==1 for x in real-dummies))


def join(g,x,y,steps):
    for _ in range(steps-1):
        x=append(g,x)
    edge(g,x,y)


def cut_test():
    # One bare core, the X-leaf core, and an exterior with competing witnesses.
    p=(10,0,10)
    g,F,X=build(p)
    f=len(F)
    h=decorate(g,X)
    a=len(g)
    b=a+len(h)
    G=disjoint(g,h,twos(3))
    A=sorted(X)
    B=sorted(a+x for x in range(2*f,3*f) if x not in X)
    for x,y,d in [(A[0],A[1],6),(A[2],B[0],6),(B[1],B[2],9),
                  (A[3],b+1,8)]:
        assert len(G[y])<3
        join(G,x,y,d)
    x=B[3]
    for _ in range(6):
        x=append(G,x)
    cores=[(set(range(a)),set(A[:4]),(2*f-8,0,0,0)),
           (set(range(a,b)),set(B[:4]),(3*f-8,2*f,2*f,2*f))]
    votes=[wins(G,r,set()) for r in range(len(G))]
    for C,ports,score in cores:
        assert tuple(map(sum,zip(*(votes[x] for x in C))))==score
    for mask in (1,2,3):
        D=set()
        deleted=set()
        for i,(C,ports,_) in enumerate(cores):
            if (mask>>i)&1:
                D.update(ports)
                deleted.update(C)
        R=[set() for _ in G]  # leave vacant labels as isolated vertices in the replay
        for r in set(range(len(G)))-deleted:
            for y in G[r]:
                assert y not in deleted or y in D
                R[r].add(y)
                R[y].add(r)
        assert all(len(R[x])==1 and all(len(R[y])==2 for L in layers(R,x) for y in L) for x in D)
        artificial=0
        for r in set(range(len(G)))-deleted:
            assert votes[r]==wins(R,r,D)
            artificial+=int(wins(R,r,set())!=votes[r])
        assert artificial>0
        print("removed subset",mask,"dummies",len(D),"false changes if genuine",artificial)


def matching_check():
    g,F,X=build((12,0,12))
    f=len(F)
    active=sorted(X)[:f//8]
    for x,y in zip(active[::2],active[1::2]):
        join(g,x,y,9)
    W=[witnesses(g,r) for r in range(len(g))]
    assert 2*sum(map(bool,W))==len(g)
    assert all(any(len(g[x])==2 and W[face[i-4]]=={x}
                   for i,x in enumerate(face)) for face in F)
    print("balanced linked core",len(g),"exits",len(active),"forced faces",len(F))
    # If all faces have a chosen opposite, each edge is exposed.
    for p in ((10,0,10),(82,9,1)):
        base,faces,_=build(p)
        f=len(faces)
        pairs=[tuple(face[i-4] for i,x in enumerate(face) if len(base[x])==2) for face in faces]
        for s in (0,1,2):
            selected={pair[i%2 if s==2 else s] for i,pair in enumerate(pairs)}
            I=selected.copy()
            for _ in range(3):
                I|=set().union(*(base[x] for x in I))
            assert all(y in I or x in I for x,row in enumerate(base) for y in row)
            assert set(range(len(base)))-I<=set().union(*(witnesses(base,r) for r in selected))
        if f%4==0:
            j=3*f//2
            val=sum(comb(f,i)*2**(f-i)*comb(f+i,j)*(-1)**(f+i-j)
                    for i in range(j-f,f+1))
            assert val==(-1)**(f//4)*comb(f,j//2)
            print("f",f,"all faces middle per bare host",val)


if __name__=="__main__":
    for f in (82,84,96,100):
        core_check(f)
    cut_test()
    matching_check()
