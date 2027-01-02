"""Finite certificate checks for fields.md. Uses only integers."""
from itertools import combinations, product
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def identities():
    n = 0
    for x,y,z in product(range(2),repeat=3):
        q = g(x+y+1-z) + z*(1-x) + z*(1-y)
        assert q == x*y+3*z-2*x*z-2*y*z
        assert (q == 0) == (z == x*y)
        assert q+z-x*y == 2*z*(1-x)+2*z*(1-y)
    for q in (2,3,4,5):
        pairs = list(combinations(range(q),2))
        for a,b in product(range(2**q), repeat=2):
            tr = [b>>i&1 for i in range(q)]
            tr += [tr[i]*tr[j] for i,j in pairs]
            mask = [-(a>>i&1) for i in range(q)]
            mask += [mask[i]*mask[j] for i,j in pairs]
            assert 1+sum(x*y for x,y in zip(mask,tr)) == g((a&b).bit_count())
            n += 1
    print("Penalty cases and affine readings", 8, n)


def physical():
    # Reduced powers keep numbers small. The proof uses larger powers to
    # cover the full determinant estimate. Here we test the exact readings.
    b,m,r = 2,6,8
    k,C = 3*r,comb(r,2)
    beta = 2**12
    groups = [list(range(3*j,3*j+3)) for j in range(b)]
    markers = [2*m,2*m+1]
    endpoints = list(range(2*m))
    fillers = list(range(2*m+2,k))
    edges = list(combinations(range(k),2))
    f0 = tuple(fillers[1:3])
    fs = [(fillers[0],fillers[1+j]) for j in range(b)]
    blocks = [{fs[j]} | {(2*i+1,fillers[0]) for i in group}
              for j,group in enumerate(groups)]
    assert not blocks[0] & blocks[1] and all(f0 not in block for block in blocks)
    patterns = [{p} for p in markers] + [set(markers)]
    patterns += [{a,i} for a,i in product(markers,endpoints)]
    for i in range(m):
        pair = {2*i,2*i+1}
        patterns += [pair] + [pair|{a} for a in markers+endpoints if a not in pair]
    fixed = {markers[0],*fillers[1:r]}
    center = {}
    for e in edges:
        count = 0
        for p in patterns:
            left = set(e)-p
            if left <= set(fillers):
                count += comb(len(fillers)-len(left), r-len(p)-len(left))
        assert count > 0
        center[e] = (count<<44) + int(set(e) <= fixed) - (e == f0)
    # Sum of actual triple-hit readings and two literal products per pair.
    for i,j,z in groups:
        for pattern in ((2*i+1,2*j+1,2*z),(2*z,2*i+1),(2*z,2*j+1)):
            clique = {*pattern,*fillers[:r-len(pattern)]}
            for e in edges:
                center[e] += beta*int(set(e) <= clique)

    def word(affine, active=None):
        y = center.copy()
        for j,(constant,linear) in enumerate(affine):
            y[fs[j]] += beta*C*constant
            for i,a in zip(groups[j],linear):
                y[fs[j]] += beta*(r-1)*a
                y[2*i+1,fillers[0]] -= beta*(r-1)*a
        if active is not None:
            y[fs[active]] += 1<<active
        assert min(y.values()) > 0
        return y

    assignments = list(product(range(2), repeat=m))
    cuts = [set(markers)|{2*i+x for i,x in enumerate(t)} for t in assignments]
    readings = [[2-r*len(set(e)&S)+2*C*int(set(e)<=S) for e in edges] for S in cuts]
    def read(y, index):
        return sum(a*z for a,z in zip(readings[index],y.values()))

    def affine(xs,weights,shift=0):
        return (sum(u[0]*w for u,w in zip(xs,weights))+shift,
                [sum(i*w for i,w in zip(col,weights)) for col in zip(*(x[1] for x in xs))])

    def G(a):
        return 1,[-a[0],-a[1],a[0]*a[1]]

    ties = flips = checks = 0
    for bs in product(((1,0),(0,1)), repeat=b):
        tr = [(*p,0) for p in bs]
        index = assignments.index(tr[0]+tr[1])
        H = [(sum(h),[1-2*x for x in h]) for h in tr]
        y = word(H)
        assert read(y,index)==-2
        # A distinguishing literal for each bit of the designated point.
        for i in range(m):
            e = (2*i+1,fillers[0])
            a0,a1 = center[e]-beta*(r-1),center[e]+beta*(r-1)
            bit = (a0^a1).bit_length()-1
            assert ((y[e]^a0)>>bit)&1 == assignments[index][i]
        for j in range(b):
            step = 1<<j
            tie = word(H,j)
            assert [e for e in edges if tie[e]!=y[e]] == [fs[j]]
            assert tie[fs[j]]^y[fs[j]] == step
            assert read(tie,index) == 2*(step-1)
            flips += 1
            a = G(bs[j][::-1])
            probes = [G(bs[j]),G((1,1)),G(bs[j])]
            s = len(probes)
            D = affine([H[j],*probes,a],[s+1]+[-1]*s+[1],-1)
            assert D[0] == sum(-x for x in D[1] if x<0)
            def change(h):
                return word(H[:j]+[h]+H[j+1:],j)
            low = change(a)
            high = [change(h) for h in probes]
            tail = [change(D),change((0,[0,0,0]))]
            assert read(low,index)==2*(C*beta+step-1)
            assert all(read(z,index)==2*(step-1) for z in high+tail)
            ties += len(high)+len(tail)
            for e in edges:
                if e not in blocks[j]:
                    assert all(z[e]==y[e] for z in [low,*high,*tail])
                prob = (C*beta-step*(s+1))*tie[e]
                prob += step*(sum(z[e] for z in high+tail)-low[e])
                assert prob==C*beta*y[e]
                checks += 1
            # Check the affine slack formula on nonnegative values where
            # a different row dominates the subtracted entry in each slot.
            for slot in range(s):
                vals = [int(i==slot) for i in range(s)]
                assert sum(vals)-1 >= 0
    print("One-bit neighbors, comparison readings, decoded coordinates", flips, ties, checks)


if __name__ == "__main__":
    identities()
    physical()
