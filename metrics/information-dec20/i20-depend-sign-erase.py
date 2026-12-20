"""Exact charges and conditional gains with different erased positions."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

def inspect(rows, size, T, expect=None):
    words = list(product((0,1), repeat=3*size))
    law = Counter()
    terms = {}
    for label,weight in rows:
        pattern = tuple(3*i+label[i] for i in T)
        term = terms.setdefault(pattern, Counter())
        for x in words:
            w = weight(x)
            assert w >= 0
            term[x] += w
            law[x] += w
    assert sum(law.values()) > 0
    charge = Counter()
    total = Counter()
    gain = Counter()
    checks = missing = 0
    for pattern,term in terms.items():
        def view(x):
            return tuple(v for i,v in enumerate(x) if i not in pattern)
        A,B = Counter(),Counter()
        for x in words:
            A[view(x)] += term[x]
            B[view(x)] += law[x]
        for x in words:
            y = view(x)
            c = F(A[y],B[y]) if B[y] else F(0)
            if not B[y]:
                missing += 1
            charge[x] += c
            if term[x]:
                r = F(term[x],law[x])
                assert r/c == F(term[x],A[y])/F(law[x],B[y])
                gain[r/c] += term[x]
                checks += 1
                if expect:
                    assert r/c == expect(pattern, x)
                for M in (1,2,3,4,7):
                    if c <= M*r:
                        total[M,x] += c
    assert sum(law[x]*charge[x] for x in words) == sum(law.values())
    assert all(v<=m for (m,_),v in total.items())
    assert sum(gain.values()) == sum(law.values())
    return checks,missing,gain

def biased():
    n = 3
    # Label selects biased bit. Its opposite within the first two is erased.
    rows = [(p,lambda x,p=p: prod(1 if x[3*i+1-a] else 3
                                    for i,a in enumerate(p))) for p in product(range(2),repeat=n)]
    def pred(pattern,x):
        return prod(F((1 if x[a+1-2*(a%3)] else 3)+2, (1 if x[a] else 3)+(1 if x[a+1-2*(a%3)] else 3)) for a in pattern)
    return sum(inspect(rows,n,T,pred)[0] for T in ([0],[0,1],[0,1,2]))

def parity():
    n = 3
    def weight(a,x):
        return 1 if sum(x[3*i+1-a] for i in range(n))%2 else 3
    rows = [((a,)*n,lambda x,a=a:weight(a,x)) for a in (0,1)]
    count = 0
    def prediction(pattern,x):
        a = pattern[0]
        u,v = weight(a,x),weight(1-a,x)
        return F(u+2,u+v)
    for T in ([0],[0,1],[0,2],[0,1,2]):
        c,_,g = inspect(rows,n,T,prediction)
        count += c
        assert g == {F(5,6):768,F(5,4):768,F(3,4):256,F(3,2):256}
    assert F(25,24)**3*F(9,8)>1
    return count

def holes():
    n = 3
    rows = [(p,lambda x,p=p:int(x[2]==0 and x[3+p[1]]==0))
            for p in product(range(2),repeat=n)]
    return [inspect(rows,n,T)[:2] for T in ([0],[0,2],[0,1,2])]

if __name__ == "__main__":
    print("biased, parity, holes (positive, missing)",biased(),parity(),holes())
