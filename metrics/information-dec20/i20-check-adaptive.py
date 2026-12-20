"""Selection, second pinning, rare sections and a rule that leaks.
The small-size tests use all three accepted groups. No asymptotic count
claim is inferred from eight sites.
"""
from collections import defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product, combinations
from math import prod

getcontext().prec = 60
I = set(range(6))
bits = list(product(range(2),repeat=6))
eta = F(1,12288)
drift_limit = eta/64
rare = F(1,2**70)
gate = (F(1,2),rare,F(1,2)-rare)
proposal = (F(1,2),F(0),F(1,2))
flip = F(1,2**24)


def dec(x):
    return D(x.numerator)/D(x.denominator)


def project(x,S):
    return tuple(x[i] for i in sorted(S))


def marginal(p,S):
    d = defaultdict(F)
    for x,w in p.items():
        d[project(x,S)] += w
    return d


def fibres(p,S):
    groups = defaultdict(dict)
    for x,w in p.items():
        groups[project(x,I-set(S))][x] = w
    for row in groups.values():
        mass = sum(row.values())
        yield mass,{x:w/mass for x,w in row.items()}


def tv(a,b):
    return sum(abs(a[x]-b[x]) for x in a)/2


def entropy(a):
    return -sum(dec(w)*dec(w).ln() for w in a.values() if w)


def section(g):
    pairs = [(i,3+(i+g)%3) for i in range(3)]

    def weight(x,opposite):
        return prod(F(1+((x[i]^x[j]) == opposite),6) for i,j in pairs)

    p = {x:(1-flip)*weight(x,False)+flip*weight(x,True) for x in bits}
    assert sum(p.values()) == 1
    accepted = {}
    for B in combinations(range(6),2):
        rows = [(mass,marginal(row,B)) for mass,row in fibres(p,B)]
        for _,v in rows:
            if min(v.values()) < F(1,8):
                continue
            odds = v[0,0]*v[1,1]/(v[1,0]*v[0,1])
            if F(1,2) < odds < 2:  # log(3/2) < 1/2 < log(2)
                assert F(2,3) <= odds <= F(3,2)
                continue
            if sum(w*tv(row,v) for w,row in rows) <= eta:
                accepted[B] = v
                break
        if B in pairs:
            # If one of the two duplicate gate copies is pinned,
            # all new rows are from this list, for every free mask.
            assert all(min(r.values()) >= F(1,8) and
                       r[0,0]*r[1,1] >= 2*r[1,0]*r[0,1] for _,r in rows)
            diam = max(tv(r,s) for _,r in rows for _,s in rows)
            assert diam+F(1,10000)**2 <= drift_limit
    assert set(accepted) == set(pairs)
    assert len(set().union(*accepted)) == sum(map(len,accepted))

    profile = []
    count = 0
    for m in range(1,4):
        tc = H = D(0)
        subsets = list(combinations(pairs,m))
        for keep in subsets:
            free = set().union(*keep)
            diff = {B:F(0) for B in keep}
            for mass,row in fibres(p,free):
                count += 1
                # Sections are full cylinders on remaining sites.
                assert len(row) == 4**m
                laws = {B:marginal(row,B) for B in keep}
                for B in keep:
                    diff[B] += mass*tv(laws[B],accepted[B])
                v = {x:prod(laws[B][project(x,B)] for B in keep) for x in row}
                assert sum(v.values()) == 1
                # Work conditionally even on the 2^(-70) gate. An absent
                # proposal gate contributes zero, without normalization.
                if proposal[g]:
                    assert sum(row[x]/len(row) for x in row) == F(1,len(row))
                else:
                    assert g == 1
                h = entropy(row)
                divergence = sum(dec(w)*dec(w/v[x]).ln() for x,w in row.items())
                assert abs(divergence+h-sum(map(entropy,laws.values()))) < D("1e-55")
                tc += dec(mass)*divergence
                H += dec(mass)*h
            assert max(diff.values()) <= eta
        profile.append(H/(m*len(subsets)))
        if m > 1:
            assert tc > 0
            assert abs(tc/(m*len(subsets))-(m-1)*(profile[-1]-profile[-2])) < D("1e-55")
    print("gate",g,"second sections",count,"entropy increase",float(profile[-1]-profile[0]))
    return sum(min(gate[g]*v,proposal[g]/64) for v in p.values())


def leak():
    # Incorrect feedback from the supposedly hidden first pair.
    # The unconditioned competitor and target are both uniform.
    words = list(product(range(2),repeat=4))
    selected = [x for x in words if x[0] == x[1] and x[2:] == (0,0)]
    assert len(selected) == 2
    law = {x[:2]:F(1,2) for x in selected}
    assert law[0,0]*law[1,1] != law.get((1,0),0)*law.get((0,1),0)
    assert len([x for x in words if x[2:] == (0,0)]) == 4
    print("selection using hidden equality changes rank 1 to rank 2")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    overlap = sum(section(g) for g in range(3))
    assert F(1,2) < overlap < 1
    print("overlap",float(overlap))
    leak()
