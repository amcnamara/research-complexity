"""Finite checks of tuple moments and first exceptional prefixes."""
from itertools import combinations, product
from math import prod
from fractions import Fraction as Q

X=tuple(range(8))
I=tuple(range(1,8))
lik={i:tuple(2*int((i&x).bit_count()%2==0) for x in X) for i in I}


def moments():
    # Orthogonal centered likelihoods with structural zeros.
    for i,j in product(I,repeat=2):
        assert sum((a-1)*(b-1) for a,b in zip(lik[i],lik[j]))==8*(i==j)
    checks=0
    for h in (1,2):
        for t in (2,3):
            table={ij:sum(prod(lik[i][x] for i in ij) for x in X)**h
                   for ij in product(I,repeat=t)}
            for m in range(2,8):
                for S in combinations(I,m):
                    left=sum(sum(prod(lik[i][x] for x in word) for i in S)**t
                             for word in product(X,repeat=h))
                    right=sum(table[ij] for ij in product(S,repeat=t))
                    assert left==right
                    if t==2:
                        assert Q(left,m**t*8**h)==1+Q(2**h-1,m)
                    checks+=1
    return checks


def mass(i,E):
    return Q(sum(lik[i][x] for x in E),8)


def bad(i,E):
    # Exact threshold from the two-index mixture, m=1,t=2.
    return mass(i,E)**2>Q(3,2)*Q(len(E),8)


def check_events():
    checked=0
    nonempty=0
    for bits in product((0,1),repeat=8):
        E=tuple(i for i in X if bits[i])
        errors=sum(bad(i,E) for i in I)
        assert errors<2
        nonempty+=errors
        checked+=1
    return checked,nonempty


def interleaved(seed):
    # Two independent observations, speakers 0,1,0,1. A speaker's
    # tested sign changes with the path. All calculations are exact.
    first=Q(0)
    regular=Q(0)
    visits=0
    def walk(prefix,E,F,active):
        nonlocal first,regular,visits
        visits+=1
        q=Q(len(E)*len(F),64)
        for i in active:
            assert (mass(i,E)*mass(i,F))**2<=Q(3,2)**2*q
        if len(prefix)==4:
            regular+=sum(mass(i,E)*mass(i,F) for i in active)
            return
        even=len(prefix)%2==0
        tag=1+(seed+sum((b+1)*(2**j) for j,b in enumerate(prefix)))%7
        for b in (0,1):
            new=tuple(x for x in (E if even else F) if (tag&x).bit_count()%2==b)
            G,H=(new,F) if even else (E,new)
            exc={i for i in active if bad(i,new)}
            assert len(exc)<2
            # First exception is paid on the parent, not the child.
            cost=sum(mass(i,G)*mass(i,H) for i in exc)
            assert cost<=sum(mass(i,E)*mass(i,F) for i in exc)
            first+=cost
            walk(prefix+(b,),G,H,active-exc)
    walk((),X,X,set(I))
    assert first>0 and regular>0 and first+regular==len(I)
    return visits


if __name__=="__main__":
    print("tuple moments",moments())
    print("local events and violations",check_events())
    print("prefix nodes",sum(interleaved(i) for i in range(7)))
