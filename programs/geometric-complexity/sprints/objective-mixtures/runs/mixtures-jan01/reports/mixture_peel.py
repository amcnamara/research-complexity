"""Finite controls for the single-label support condition. Integer masses."""
from itertools import combinations, product
from math import comb


def compressed(x, c, r):
    k = len(x)
    u = list(x)
    swaps = []
    for i in range(k-1):
        for j in range(i+1, k):
            swaps.append((i, j, u[i]-u[j]))
            u[i], u[j] = max(u[i], u[j]), min(u[i], u[j])
    a = max(0, c-sum(u[r:]))
    w = {(i,j): max(0, a-u[i]+u[j]) for i in range(r) for j in range(r,k)}
    total = a + sum(w.values())
    z = [total-sum(w[i,j] for j in range(r,k)) for i in range(r)]
    z += [sum(w[i,j] for i in range(r)) for j in range(r,k)]
    for i,j,d in reversed(swaps):
        h = z[i]-z[j]
        assert 0 <= h <= comb(k-2, r-1)*abs(d)
        t = min(h, comb(k-2, r-1)*max(d, 0))
        z[i],z[j] = z[j]+t,z[i]-t
    return total, z, [max(0, z[i]+z[j]-total) for i,j in combinations(range(k),2)]


def direct(k, r, c, x):
    labels = range(k)
    W = {frozenset(A): max(0, c-sum(x[i] for i in labels if i not in A))
         for A in combinations(labels, r)}
    P = {A:v for A,v in W.items() if v}
    assert all(len(A-B)==1 for A,B in combinations(P, 2))
    assert compressed(x,c,r) == (sum(P.values()),
        [sum(v for A,v in P.items() if i in A) for i in labels],
        [sum(v for A,v in P.items() if i in A and j in A)
         for i,j in combinations(labels,2)])
    return P


def check_law(k, r, law):
    tests = 0
    support = set(law)
    for _ in range(comb(k, 2)):
        changed = False
        for i, bit in product(range(k), (0,1)):
            active = {A for A in support if (i in A) == bit}
            if not active:
                continue
            mass = sum(law[A] for A in active)
            x = [sum(law[A] for A in active if j in A) for j in range(k)]
            vals = direct(k, r, mass, x)
            assert all(0 < v <= law[A] for A, v in vals.items())
            gone = {A for A in active if all(len(B-A)<=1 for B in active)}
            assert gone == {A for A, v in vals.items() if v==law[A]}
            for A,v in vals.items():
                law[A] -= v
            support -= gone
            changed |= bool(gone)
            tests += 1
        if not changed:
            break
    return tests, support


if __name__ == "__main__":
    packets = 0
    for k,r in [(4,2),(5,2),(6,3)]:
        for c in range(6):
            for x in product(range(c+1), repeat=k):
                if sum(x)==c*r:
                    direct(k,r,c,x)
                    packets += 1
    print("scaled marginals", packets)
    tests = good = 0
    atoms = list(map(frozenset,combinations(range(5),2)))
    for code in range(1,1<<len(atoms)):
        support = [A for i,A in enumerate(atoms) if code>>i&1]
        one, rest = check_law(5,2,{A:1 for A in support})
        two, alt = check_law(5,2,{A:11**i for i,A in enumerate(support)})
        assert rest == alt
        tests += one + two
        good += not rest
    print("supports, accepted, conditional tests",code,good,tests)
    for r in (3,4,6):
        k = 3*r
        base = frozenset(range(r))
        support = [base]+[base-{i}|{j} for i in base for j in range(r,k)]
        assert not check_law(k,r,{A:1+i*i for i,A in enumerate(support)})[1]
        print("closed exchange ball",r,len(support))
    edges = list(combinations(range(5),2))
    masks = {frozenset(j for j,e in enumerate(edges) if i in e) for i in range(5)}
    assert check_law(12,4,{A:1 for A in masks})[1]==masks
    assert {frozenset(A) for A in combinations(range(10),4)
            if all(set(edges[i]) & set(edges[j]) for i,j in combinations(A,2))}==masks
    print("adverse stars",len(masks))
