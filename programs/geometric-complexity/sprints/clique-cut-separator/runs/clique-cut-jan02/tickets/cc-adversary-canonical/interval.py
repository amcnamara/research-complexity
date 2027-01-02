"""Exact checks for interval.md. Work on the edges changing from the
fixed genuine center. Add its common reading explicitly at each cut."""
from itertools import combinations, product
from math import comb


def run(q):
    pairs = list(combinations(range(q),2))
    p = q+len(pairs)
    r = p+2
    C = comb(r,2)
    K,M,L = 2**10,2**22,2**34
    # Per unused filler there are 2p endpoint edges, then a filler edge.
    # Reserve two further edges for the split and the adjacent words.
    size = 2*p+1
    n = 2*size+2
    f = 2*p
    mul = p*(r-4)

    def star(c,l,b=0):
        d = [0]*n
        d[b*size:(b+1)*size] = [M]*(2*p)+[M*mul//2+K*C*c]
        for i,x in enumerate(l):
            d[b*size+2*i+1] -= (r-1)*K*x
            d[b*size+f] += (r-1)*K*x
        assert min(d) >= 0 and max(d) < L-2
        return d

    def pad(H):
        d = star(*H,b=1)
        d[:f] = [L-2]*(2*p)
        d[f] = L-1
        d[-2] = (mul-2)*(L-2)//2-2
        return d

    def bits(m):
        u = [(m>>i)&1 for i in range(q)]
        return u+[u[i]*u[j] for i,j in pairs]

    def G(a):
        v = bits(a)
        return 1,[-x for x in v[:q]]+v[q:]

    def affine(terms,shift=0):
        return (shift+sum(k*g[0] for k,g in terms),
                [sum(k*g[1][i] for k,g in terms) for i in range(p)])

    def interval(x,y):
        assert all(0 <= a and (a & b) == a for a,b in zip(x,y))

    def literal(data,t):
        c,l = data
        assert c == sum(-x for x in l if x < 0) == -sum(a*b for a,b in zip(t,l))

    def Q(t):
        return sum(t[i]*t[j]+(3-2*t[i]-2*t[j])*v
                   for (i,j),v in zip(pairs,t[q:]))

    def read(d,t,mass=1):
        l = [2-r*int(j==x) for x in t for j in range(2)]+[2]
        return mass*2*C*K*Q(t)+sum(a*b for a,b in zip(d,l+l+[2,2]))

    checked = cases = hits = coords = 0
    for b in range(2**q):
        if b.bit_count() != q//3:
            continue
        t = bits(b)
        H = sum(t),[1-2*u for u in t]
        y = pad(H)
        T = y.copy()
        T[-1] += 1
        strict = y.copy()
        strict[-1] += 2
        assert [read(d,t) for d in [y,T,strict]] == [-2,0,2]
        assert all(sum((i^j).bit_count() for i,j in zip(y,u)) == 1 for u in [T,strict])
        small = star(*H)
        below = small.copy()
        below[f] -= 1
        interval(small,y)
        interval(below,y)
        for v in product(range(2),repeat=p):
            assert read(y,v) == read(below,v) == 2*C*K*(
                Q(v)+sum(i!=j for i,j in zip(v,t)))-2
            checked += 1
        for a in range(2**q):
            x = star(*G(a))
            interval(x,y)
            j = (a&b).bit_count()
            if j > 1:
                continue
            if j == 1:
                control = [2*v-u for u,v in zip(x,T)]
                literal(affine([(2,H),(-1,G(a))]),t)
                assert read(control,t) == 0
                hits += 1
                continue
            control = [v+u for u,v in zip(x,T)]
            control[-1] -= C*K
            literal(affine([(1,H),(1,G(a))],-1),t)
            assert read(control,t,2) == 0
            indices = [a|(1<<i) for i in range(q) if t[i]]
            indices = indices*2+[indices[0]]
            s = len(indices)
            D = affine([(s+1,H),(1,G(a))]+[(-1,G(i)) for i in indices],-1)
            literal(D,t)
            rows = [star(*G(i)) for i in indices]+[star(*D),star(0,[0]*p)]
            for row in rows:
                interval(row,y)
            for j,col in enumerate(zip(*rows)):
                assert (C*K-s-1)*small[j]+sum(col)-x[j] == C*K*below[j]
                coords += 1
            cases += 1
    print("q, readings, one-hit, disjoint, decoded coordinates", q, checked,hits,cases,coords)


if __name__ == "__main__":
    run(3)
    run(4)
    run(5)
