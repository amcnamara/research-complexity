"""Exhaustive certificate, incidence and phase controls. Logs are in bits."""
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache

n = 6
I = frozenset(range(n))
blocks = [frozenset(b) for b in combinations(I,3)]
states = list(product((0,1),repeat=n))
masks = [frozenset(i for i in I if x[i]) for x in states]
floor = F(1,4096)


def parity(x,b):
    return (-1)**sum(x[i] for i in b)


def logweight(x,mode):
    chain = sum(parity(x,range(i,i+3)) for i in range(4))
    gate = sum(parity(x,range(i,i+3)) for i in range(1,4))
    return (chain,(-1)**x[0]*gate,x[0]*gate,parity(x,I))[mode]


def check(mode):
    logp = {x:logweight(x,mode) for x in states}
    labels = {}
    for b in blocks:
        ext = sorted(I-b)
        for t in product((0,1),repeat=len(ext)):
            row = [x for x in states if tuple(x[j] for j in ext)==t]
            w = [F(2)**logp[x] for x in row]
            assert min(w) >= floor*sum(w)
            delta = sum(parity(x,b)*logp[x] for x in row)
            for x in row:
                labels[b,x] = (delta>0)-(delta<0)

    @lru_cache(None)
    def exposed(free,exterior):
        cell = [y for y in states if tuple(y[i] for i in sorted(I-free))==exterior]
        out = []
        for b in blocks:
            if b<=free:
                signs = {labels[b,y] for y in cell}
                if len(signs)==1 and 0 not in signs:
                    out.append(b)
        # Hub log odds tested in the uniform law on the cell.
        for v in free:
            items = [b for b in out if v in b]
            if not items:
                continue
            def odds(y):
                return logp[y[:v]+(0,)+y[v+1:]]-logp[y[:v]+(1,)+y[v+1:]]
            energy = sum(odds(y)**2 for y in cell)
            coeff = [sum(odds(y)*parity(y,b-{v}) for y in cell) for b in items]
            assert min(map(abs,coeff))*4>=len(cell)
            assert sum(c*c for c in coeff)<=len(cell)*energy
            for b,c in combinations(items,2):
                assert sum(parity(y,b^c) for y in cell)==0
        return tuple(out)

    active,cert = [],[]
    for x in states:
        sets = {s:exposed(s,tuple(x[i] for i in sorted(I-s))) for s in masks}
        h = {b:min(n-len(s) for s,items in sets.items() if b in items)
             for b in blocks if labels[b,x]}
        for p in [F(1,2),F(1,3)]:
            actual = sum(p**len(s)*(1-p)**(n-len(s))*len(items)
                         for s,items in sets.items())
            assert actual>=sum(p**3*(1-p)**j for j in h.values())
        active.append(len(h))
        cert.append(sum(j<=1 for j in h.values()))
        if mode==3:
            assert len(h)==20 and set(h.values())=={3}
    return min(active),max(active),min(cert),max(cert)


def star():
    # Hub and five pairs. The conditional hub odd ratios grow exponentially.
    for m in range(1,6):
        total = F(0)
        for x in product((-1,1),repeat=1+2*m):
            a = F(1,2)
            for i in range(m):
                a *= F(2+x[0]*x[1+2*i]*x[2+2*i],8)
            total += a
        assert total==1
        assert F(1,1+3**m) < F(1,3**m)


if __name__=='__main__':
    star()
    print("min/max active, min/max short certificates")
    for mode in range(4):
        print(check(mode))
