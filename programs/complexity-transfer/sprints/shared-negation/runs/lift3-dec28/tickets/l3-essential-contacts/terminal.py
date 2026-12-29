"""Finite checks on the contracted terminal graph and the charged scalar."""
from collections import Counter
from itertools import product

tot = Counter()
bits = range(2)
pairs = list(product(bits,repeat=2))


def bit(a,b):
    return 1 << (2*a+b)


def masks(x):
    return [x[i:i+2] for i in range(0,len(x),2)]


def actual(x):
    rel = 0
    for d,h in pairs:
        prev = {d}
        for a,b in masks(x):
            prev = {v for u in prev for v in bits
                    if a & bit(u,v) and b & bit(v,h)}
        if prev:
            rel |= bit(d,h)
    return rel


def odd(x):
    # A copy junction contracts to one variable. Include the
    # parity equations from every two-place relation.
    H = len(x)//2+1
    graph = [[] for _ in range(H+1)]
    for i,(a,b) in enumerate(masks(x),1):
        for u,v,s in ((i-1,i,a),(i,H,b)):
            for sign in bits:
                if not s & (9 if sign else 6):
                    graph[u].append((v,sign))
                    graph[v].append((u,sign))
    todo, seen = [(0,0)], set()
    while todo:
        u,t = todo.pop()
        if (u,t) not in seen:
            seen.add((u,t))
            todo.extend((v,t^s) for v,s in graph[u])
    return (H,1) in seen


def template(x,d,h,j):
    prev = d
    for i,(a,b) in enumerate(masks(x),1):
        v = d if i <= j else 1-h
        if not a & bit(prev,v) or not b & bit(v,h):
            return False
        prev = v
    return True


def flags(x):
    n = len(x)//2
    opp = all(template(x,d,1-d,n) for d in bits)
    eq = all(any(template(x,d,d,j) for j in range(n+1)) for d in bits)
    return opp,eq,not odd(x)


def exterior():
    for x in product(range(16),repeat=4):
        a,e,d = flags(x)
        rel = actual(x)
        assert not a or rel & 6 == 6
        assert not e or rel & 9 == 9
        assert d or not rel & 9
        for inner in range(16):
            pos = bool(inner & rel)
            if a and not d:
                assert pos == bool(inner & 6)
                tot['opposite'] += 1
            if a and e:
                assert pos == bool(inner)
                tot['free'] += 1
            if pos and not inner & 6 and a and d:
                tot['need upper guard'] += 1
            if not pos and inner & 6 and not a and not d:
                tot['need lower guard'] += 1
        tot['raw'] += 1

    for n in range(1,7):
        lo,hi = (9,6)*n,(15,15)*n
        for x in product(*[(m,15) for m in lo]):
            a,e,d = flags(x)
            assert a and d == e
            end = hi if d else lo
            assert actual(x) == actual(end) == (15 if d else 6)
            assert flags(end) == (a,e,d)
            for i,v in enumerate(x):
                if v != 15:
                    y = (*x[:i],15,*x[i+1:])
                    assert d <= flags(y)[2]
                    tot['inclusions'] += 1
            tot['switches'] += 1


def scalar():
    # q=4, r=1, c=6. Test all flag patterns, including impossible ones.
    N,R,r,c = 3,9,1,6
    M=N+R

    def value(x,j):
        k,t,i,_,f,b,u=x
        if j & 1 and not j & 2:
            w=2*i+b
        elif j & 1 and j & 4 and not j & 8:
            w=2*i+u
        else:
            w=2*(k+t)+f
        assert 0 <= w < 2*M
        return 2*M*j+w

    def code(x):
        return 0 if x[0]<c else value(x,x[3])

    def potential(x):
        k,t,i,g,*_ = x
        return 0 if k<c else 1+2*(k-c+t+i+g.bit_count())+code(x)%2

    for x in product(range(R),range(N),range(r+1),range(16),bits,bits,bits):
        k,t,i,g,f,b,u=x
        guess=max(value(x,j) for j in range(16) if j&g==j)
        assert code(x)==(guess if k>=c else 0)
        assert potential(x)<=2*(N+R-1)-1
        tot['codes'] += 1
        # Only one count changes. Unrelated decisions may reset
        # when their own count changes too.
        for pos,a in enumerate((R,N,r+1,16,2,2,2)):
            for s in range(x[pos]+1,a):
                if pos==3 and s&g!=g:
                    continue
                y=list(x)
                y[pos]=s
                for F,B,U in product(bits if pos<2 else [y[4]],
                                     bits if pos==2 else [y[5]],
                                     bits if pos==2 else [y[6]]):
                    y[4:]=[F,B,U]
                    assert code(x)<=code(y)
                    assert code(x)==code(y) or potential(x)<potential(y)
                    tot['steps'] += 1


def interval():
    for a in range(1,6):
        for K,u,l,z in product(range(4),range(6),range(21),range(21)):
            if l<=a*K+u<=z<l+a:
                assert [j for j in range(K+1) if l<=a*j+u] == [K]
                tot['bins'] += 1
            if l<=a*(K-1)+u and a*K+u==z==l+a and K:
                tot['one more'] += 1


if __name__ == '__main__':
    exterior()
    scalar()
    interval()
    print(dict(tot))
