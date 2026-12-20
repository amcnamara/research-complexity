"""Split-site order checks. Field entries are (a+b sqrt(2))/2."""
from itertools import permutations,product
from collections import Counter

zero=(0,0)
one=(2,0)
identity=(one,zero,zero,zero)
signs=(-1,1)


def scale(s,v):
    return tuple((s*a,s*b) for a,b in v)


def plus(u,v):
    return tuple((a+c,b+d) for (a,b),(c,d) in zip(u,v))


def root(v):
    assert all(a%2==0 for a,b in v)
    return tuple((b,a//2) for a,b in v)


def left(h,v):
    # Quaternion basis I, iA, iB, (iA)(iB).
    return tuple(v[j] if s==1 else (-v[j][0],-v[j][1])
                 for s,j in (((-1,1),(1,0),(-1,3),(1,2)) if h==0
                             else ((-1,2),(1,3),(1,0),(-1,1))))


def gross(h,x,v):
    z=scale(-1,v)
    j=scale(x,left(h,v))
    same=root(plus(v,j))
    other=scale(-1,j)
    # Mean: (1-1/sqrt(2))*(blank+opposite) + (sqrt(2)-1)*same.
    mixed=plus(z,other)
    assert plus(plus(mixed,scale(-1,root(mixed))),
                plus(root(scale(2,same)),scale(-1,same)))==(zero,)*4
    return z,same,other


def group():
    seen={identity}
    todo=[identity]
    while todo:
        v=todo.pop()
        assert sum(a*a+2*b*b for a,b in v)==4 and sum(a*b for a,b in v)==0
        for h,x in product(range(2),signs):
            for w in gross(h,x,v):
                if w not in seen:
                    seen.add(w)
                    todo.append(w)
    assert len(seen)==48
    return len(seen)


def comm():
    # Evaluate [2E,2F] on the sixteen standard basis vectors.
    tests=0
    for e in product(signs,repeat=4):
        for a in product(signs,repeat=4):
            def diag(b):
                return e[0]*b[0]+e[1]*b[1]
            col=Counter()
            for i in (0,3):
                b=tuple(-v if j==i else v for j,v in enumerate(a))
                col[b]+=e[i]*(diag(a)-diag(b))
            assert sum(v*v for v in col.values())==4
            assert col[(-a[0],*a[1:])]==2*a[0]
            tests+=1
    return tests


def menu():
    # Tiny control using every ordering. Include all split-heavy groups.
    g=3
    orders=list(permutations(range(2*g)))
    tests=0
    for labels in product((1,2,3),repeat=2*g):
        a=sum(bool(j&1) for j in labels)
        b=sum(bool(j&2) for j in labels)
        both=labels.count(3)
        vals=[sum(bool(labels[u]&1 and labels[v]&2) for u,v in zip(p[::2],p[1::2]))
              for p in orders]
        assert sum(vals)*(2*g)*(2*g-1)==len(orders)*g*(a*b-both)
        if min(a,b)>=3:
            assert sum(t>0 for t in vals)*2>=len(vals)
        tests+=1
    return tests


if __name__=="__main__":
    print("group",group(),"commutator columns",comm(),"group classes",menu())
