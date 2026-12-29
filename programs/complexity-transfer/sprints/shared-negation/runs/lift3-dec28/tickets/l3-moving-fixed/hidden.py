"""Support tests on projected lists. All target signs are binary."""
from itertools import product, combinations
from collections import Counter
out=Counter()


def span(columns):
    z={0}
    for d in columns:
        if d not in z:
            z |= {x^d for x in z}
    return z


def parity(w):
    return w.bit_count()&1


def propagate(lists,target,forms):
    lists=[set(X) for X in lists]
    while all(lists):
        nxt=[X.copy() for X in lists]
        for f in forms:
            # Exactly the possible outcomes of each XOR check.
            # A row with only one ambiguous slot forces its value.
            free=[]
            bit=parity(f&target)
            for i,X in enumerate(lists):
                vals={parity(f&x) for x in X}
                if len(vals)>1:
                    free.append(i)
                else:
                    bit^=next(iter(vals))
            if not free and bit:
                return [set() for _ in lists]
            if len(free)==1:
                i=free[0]
                nxt[i]={x for x in nxt[i] if parity(f&x)==bit}
        if nxt==lists:
            return lists
        lists=nxt
    return [set() for _ in lists]


def close(lists,target,forms):
    lists=propagate(lists,target,forms)
    depth=0
    while all(lists):
        new=[L.copy() for L in lists]
        for i,X in enumerate(lists):
            if len(X)<2:
                continue
            for x in X:
                test=lists[:i]+[{x}]+lists[i+1:]
                if not all(propagate(test,target,forms)):
                    new[i].discard(x)
        if new==lists:
            return new,depth
        depth+=1
        lists=propagate(new,target,forms)
    return lists,depth


def basic():
    # All full column rank choices in 4 rows with each column
    # having weight <= 2 off the highest row.
    options=[x for x in range(1,16) if (x&7).bit_count()<=2]
    F=[1,2,4,8]
    for k in range(1,5):
        for d in combinations(options,k):
            if len(span(d))!=2**k:
                continue
            for bits in range(2**k):
                sol=[((7*i+bits+3)%16) for i in range(k)]
                lists=[{s,v^s} for s,v in zip(sol,d)]
                t=0
                for a in sol:
                    t^=a
                if any(len(L)>1 for L in propagate(lists,t,F)):
                    out['initial stalls']+=1
                ans,depth=close(lists,t,F)
                assert ans==[{s} for s in sol] and depth<=1
                out['independent']+=1


def hidden():
    # Every active orientation of a four-cycle. The spare coordinate
    # can vary at three slots. No dependence order is supplied.
    F=[1,2,4,8,16]
    menus=[]
    for i in range(4):
        b=1<<i
        opts=[b,b^(1<<((i+1)%4)),b^(1<<((i-1)%4))]
        menus.append([0]+opts+([q^16 for q in opts] if i<3 else []))
    for d in product(*menus):
        if len(span(d))!=2**sum(bool(x) for x in d):
            continue
        ans,depth=close([{0,x} for x in d],0,F)
        assert ans==[{0}]*4
        out['hidden orders']+=1


def dense():
    # All columns but one needed, each row sees at least three.
    # A single guess leaves at least two, yet all four columns
    # are independent. The block is its own inverse.
    d=[14,13,11,7]
    F=[1,2,4,8]
    lists=[{0,x} for x in d]
    assert len(span(d))==16
    ans,_=close(lists,0,F)
    assert ans==lists
    for t in range(16):
        ans=propagate(lists,t,list(range(16)))
        assert all(len(X)==1 for X in ans)
        out['dual recoveries']+=1


def data():
    # On arbitrary domains compare surviving tuples and positive order.
    F=[1,2,4]
    pool=[[0,1,3],[0,3,5],[0,4,6]]
    for t in range(8):
        states={}
        for mask in range(512):
            lists=[{x for j,x in enumerate(L) if mask>>(3*i+j)&1}
                   for i,L in enumerate(pool)]
            states[mask],_=close(lists,t,F)
            for x,y,z in product(*lists):
                if x^y^z==t:
                    assert all(x in L for x,L in zip([x,y,z],states[mask]))
                    out['preserved tuples']+=1
            for j in range(9):
                if mask>>j&1:
                    assert all(a<=b for a,b in zip(states[mask^(1<<j)],states[mask]))
                    out['ordered tests']+=1


if __name__=='__main__':
    basic()
    hidden()
    dense()
    data()
    print(dict(out))
