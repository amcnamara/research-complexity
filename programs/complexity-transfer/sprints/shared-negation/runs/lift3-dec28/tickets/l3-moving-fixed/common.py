"""Finite checks for a half-alphabet cover and conditional simultaneous selection."""
from itertools import product
from collections import Counter

tot=Counter()
marked=(0,1)
masks=list(product((0,1),repeat=2))
labels=range(4)
addresses=list(product(labels,repeat=3))
sites=list(product(range(3),labels,labels))
n=len(sites)
# A tuple (v,a,b) contributes both cell incidences and the demand at v=0.
def column(v,a,b):
    return (1<<(4*((v-1)%3)+a)) | (1<<(4*v+b)) | ((v==0)<<12)


cols=[column(*site) for site in sites]
port={site:(1<<i) for i,site in enumerate(sites)}
checks=[sum(1<<i for i,c in enumerate(cols) if c>>j&1) for j in range(13)]


def shrink(x):
    # For each zero-sum equation, one surviving coefficient must vanish.
    while True:
        prev=x
        for m in checks[:12]:
            hit=m&x
            if hit.bit_count()==1:
                x ^= hit
        if x==prev:
            return x


def image(e,a,mask):
    return 2*mask[e]+a//2 if e in marked else a


def predicates(x):
    # Two different representatives for each of two marked edges
    # with unchanged neighbors, and a dual parity coordinate.
    for e in marked:
        ok=False
        for before,after,bit in product(labels,labels,(0,2)):
            u=(e+1)%3
            hit=sum(port[e,before,b]+port[u,b,after] for b in (bit,bit+1))
            if x & hit != hit:
                continue
            sides=[]
            for v in (e,u):
                z=0
                for i,(owner,_,_) in enumerate(sites):
                    if owner==v and hit>>i&1:
                        z ^= cols[i]
                sides.append(z)
            assert sides[0]==sides[1]==(3<<(4*e+bit))
            ok=True
            break
        if not ok:
            return False
    return True


def values(x):
    basis={}
    for i,d in enumerate(cols):
        if x>>i&1:
            while d and d.bit_length() in basis:
                d ^= basis[d.bit_length()]
            if d:
                basis[d.bit_length()]=d
    return basis


def test():
    for a in addresses:
        success=0
        for mask in masks:
            x=sum(port[v,b,c] for v,b,c in sites
                  if image((v-1)%3,b,mask)==a[v-1] and image(v,c,mask)==a[v])
            if not x or any(not(x>>(16*v)&65535) for v in range(3)):
                continue
            assert predicates(x) and shrink(x)==x
            success+=1
        assert success==1
        tot['covered rows']+=1
    for table in range(1<<12):
        for mask in masks:
            x=0
            for i,(v,b,c) in enumerate(sites):
                p=(v-1)%3
                if (((table>>(4*p+image(p,b,mask))) ^
                     (table>>(4*v+image(v,c,mask)))) & 1)==(v==0):
                    x |= 1<<i
            y=shrink(x)
            assert shrink(y)==y
            z=1<<12
            H=values(y)
            while z and z.bit_length() in H:
                z ^= H[z.bit_length()]
            assert z
            tot['negative masks']+=1
            tot['guarded negatives']+=predicates(y)
            tot['changed']+=y!=x
    assert tot['guarded negatives'] and tot['changed']


def simultaneous():
    # A finite hard-case implication. Exhaust all rankings of
    # three positive alternatives below the top and one negative.
    for a,b,c in product(product(range(4),repeat=3),repeat=3):
        # Top is 3 in each of three records. Only records with
        # a possible disjoint negative value are used.
        if any(len(set(r+(3,)))==4 for r in (a,b,c)):
            continue
        ys=[j for j in range(3) if j not in a]
        for j in ys:
            hit=[a[i]==3 or b[i]==3 or c[i]==3 or a[i]>j for i in range(3)]
            if all(hit):
                tot['separating banks']+=1
            else:
                i=hit.index(False)
                assert a[i]<j<3 and b[i]<3 and c[i]<3
                tot['common crossings']+=1
    assert tot['common crossings'] and tot['separating banks']


if __name__=='__main__':
    test()
    simultaneous()
    print(dict(tot))
