"""Exact stress controls for fair mask averaging and the extrapolated word."""
from collections import Counter
from itertools import product
import numpy as np


def mask_check():
    # Six letters, four bits each. Condition on fully correlated sampled words
    # to stress pointwise cancellations before any averaging over a source.
    n, d = 6, 4
    top = {}
    for i in range(n):
        for j in range(n):
            if j == i:
                continue
            for a in range(4):
                for b in range(4):
                    s = tuple(sorted([4*i+a, 4*i+(a+1)%4, 4*j+b, 4*j+(b+1)%4]))
                    top[s] = 1+(sum(s)%5)
    for i in range(3):
        for a,b,c,e in product(range(d),repeat=4):
            s = (4*i+a,4*i+4+b,4*i+8+c,4*i+12+e)
            top[s] = 2*(sum(s)%2)-1
    masks = list(product((-1,1),repeat=n))
    cost = Counter()
    for letter in range(1,16):
        groups = Counter()
        for bits,t in top.items():
            touched = set(x//d for x in bits)
            for query in touched:
                S = tuple(x%d for x in bits if x//d == query)
                outside = [x for x in bits if x//d != query]
                if all((letter >> (x%d)) & 1 for x in outside):
                    groups[query,S,tuple(sorted(touched-{query}))] += t
        total = 0
        for mask in masks:
            err = Counter()
            for (query,S,U),c in groups.items():
                if mask[query] > 0:
                    sign = (-1)**sum(mask[u]<0 for u in U)
                    if all(mask[u] > 0 for u in U):
                        assert 1-sign == 0
                    err[query,S] += c*sign
            value = sum(a*a for a in err.values())
            total += value
            cost[mask] += (letter**4)*value
        assert total == (2**(n-1))*sum(c*c for c in groups.values())
    good = [m for m in masks if m.count(1) >= n//3]
    assert min(cost[m] for m in good)*len(good) <= sum(cost.values())
    print("crossing sets, masks, correlated rows",len(top),len(masks),15)


def ordered_test(d):
    # Strict triangular operators on d coordinates plus one terminal
    # coordinate for the full displacement. Every product of proper
    # differences of weight >= d is zero, with no commutation imposed.
    n = d+1
    I = np.eye(n,dtype=object)
    full = (1<<d)-1
    D = {}
    rng = np.random.default_rng(12345+d)
    for s in range(1,full):
        raw = rng.integers(-3,4,(n,n)).astype(object)
        raw[-1,:] = raw[:,-1] = 0
        D[s] = np.triu(raw,s.bit_count())
    D[full] = 0*I
    D[full][0,-1] = 1
    assert np.any(D[1]@D[2] != D[2]@D[1])
    def inv(B):
        ans = I
        for _ in range(d):
            ans = I + (I-B) @ ans
        assert np.array_equal(ans@B,I)
        return ans
    def power(A,k):
        return np.linalg.matrix_power(inv(A) if k<0 else A, abs(k))
    factors = []
    for t in rng.permutation(np.arange(1,full+1)).tolist():
        A = I + sum(v for s,v in D.items() if (s&t)==s)
        factors.append(inv(A) if t.bit_count()%2 else A)
    W = {}
    for j in range(d):
        ans = I
        for A in factors:
            ans = ans @ power(A,2**j)
        W[j] = ans
    assert np.any(W[0] != I+D[full])
    c = 1
    for r in range(2,d+1):
        W = {j:power(W[j],2**r) @ inv(W[j+1]) for j in range(d+1-r)}
        c *= 2**r-2
    assert np.array_equal(W[0],I+c*D[full])
    assert np.array_equal(inv(W[0]),I-c*D[full])
    print("degree and final displacement",d,c)


mask_check()
for degree in (4,6,8):
    ordered_test(degree)
