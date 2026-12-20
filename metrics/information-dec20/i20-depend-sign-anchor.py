"""Exact anchor cancellation and cyclic gate checks; no external packages."""
from fractions import Fraction as F
from itertools import product
from math import prod


def odds(weights):
    return prod(w**((-1)**t.bit_count()) for t,w in enumerate(weights))


def anchors():
    # Hidden signs in columns, third sign either constrained or independent.
    out = []
    for linked in (False,True):
        marks = [s for s in product((-1,1),repeat=3) if not linked or prod(s)==1]
        for i,j in ((0,1),(0,2),(1,2)):
            assert {sum(s[i]==a and s[j]==b for s in marks)
                    for a,b in product((-1,1),repeat=2)} == {len(marks)//4}
        rows = []
        for s in marks:
            row = [prod((1+F(s[i],2) for i in range(3) if t>>i&1),start=F(1))
                   for t in range(8)]
            row[-1] *= F(8,9)
            assert odds(row)==F(9,8)
            rows.append(row)
        # Equal mark probabilities at the anchor require actual mark
        # probabilities proportional to each row's normalization.
        avg = [sum(x)/len(marks) for x in zip(*rows)]
        assert odds(avg)==(1 if linked else F(9,8))
        if linked:
            assert set(avg)=={1}
        for a in range(8):
            zw = [row[a] for row in rows]
            rr = [[row[t^a]/row[a] for t in range(8)] for row in rows]
            e = [sum(w*r[t] for w,r in zip(zw,rr))/sum(zw) for t in range(8)]
            b = [r[3]*r[5]*r[6]/(r[1]*r[2]*r[4]) for r in rr]
            b7 = sum(w*u for w,u in zip(zw,b))/sum(zw)
            assert odds(e) == odds(e[:7]+[b7])*(b7/e[7])
            assert b7/e[7] == F(9,8)**((-1)**a.bit_count())
        out.append(odds(avg))
    return out


def gates(p):
    patterns = swaps = occurrences = 0
    for x in product((0,1),repeat=p):
        s = sum(i*a for i,a in enumerate(x))%p
        bad = {i for i in range(p) if (s-i*x[i])%p==i}
        assert bad <= {s,(s*pow(2,-1,p))%p}
        occurrences += 0 in bad
        for i in range(p):
            y = x[:i]+(1-x[i],)+x[i+1:]
            ss = sum(j*a for j,a in enumerate(y))%p
            bb = {j for j in range(p) if (ss-j*y[j])%p==j}
            assert (i in bad)==(i in bb) and len(bad^bb)<=4
            swaps += 1
        patterns += 1
    assert occurrences == (2**p+2*(p-1))//p
    return patterns,swaps,occurrences


def local(p):
    # Test every full row including the three global parity contributions
    # in one group of p triples. Weights are powers of two.
    total = 0
    for i in range(p):
        for z in product(range(8),repeat=p-1):
            row = []
            for t in range(8):
                w = z[:i]+(t,)+z[i:]
                s = sum(j*(v&1) for j,v in enumerate(w))%p
                sig = [-1 if (s-j*(v&1))%p==j else 1 for j,v in enumerate(w)]
                h = sum(u*(-1)**v.bit_count() for u,v in zip(sig,w))
                h += sum((-1)**sum((v>>k)&1 for v in w) for k in range(3))
                row.append(h)
            assert max(row)-min(row)<=16
            assert sum((-1)**t.bit_count()*v for t,v in enumerate(row))==8*sig[i]
            total += 1
    return total


if __name__=='__main__':
    print("independent and linked odds", anchors())
    for p in (3,5,7,11):
        print(p,"patterns, swaps, zero hits",gates(p))
    print("full rows",local(3)+local(5))
