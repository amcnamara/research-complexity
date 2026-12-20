"""Exact common sampling variance, projection probes and repeated-block control."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def restricted(i, s):
    return tuple(i[a] for a in s)


def verify(d, seed):
    axes = list(range(d))
    sites = list(range(2*d))
    tuples = list(product(*[(2*a,2*a+1) for a in axes]))
    c = {u: (sum((j+2)*v**2 for j,v in enumerate(u))+seed)%11-5 for u in tuples}
    before = [((7*i+seed)%5)-2 for i in sites]
    after = [(-v if (seed>>j)&1 else v) for j,v in enumerate(before)]
    def term(u,word):
        return c[u]*prod(word[j] for j in u)
    delta = {u:term(u,after)-term(u,before) for u in tuples}
    result = 0
    probes = 0
    for flags in product([0,1],repeat=d):
        S = [i for i in axes if flags[i]]
        R = [i for i in axes if not flags[i]]
        if not S:
            continue
        gaps, partial = defaultdict(int),defaultdict(int)
        for u in tuples:
            gaps[restricted(u,S)] += delta[u]
            partial[restricted(u,S)] += c[u]*(prod(after[j] for j in restricted(u,R))
                                                  -prod(before[j] for j in restricted(u,R)))
        if R:
            vec = list(partial.values())
            m = sum(x*x for x in vec)
            X = [sum(z*b for z,b in zip(vec,a))**2 for a in product([-1,1],repeat=len(vec))]
            assert sum(X)==len(X)*m and sum(w*w for w in X)<=3*len(X)*m*m
            assert 12*sum(2*w>=m for w in X)>=len(X)
            probes += 1
        result += sum(x*x for x in gaps.values())*2**len(S)
    # Sampling probability 1/3. The same mask estimates both words.
    total = var = 0
    for mask in product([0,1],repeat=len(sites)):
        value = sum(delta[u] for u in tuples if all(mask[i] for i in u))*3**d
        mass = 2**mask.count(0)
        total += mass*value
        var += mass*(value-sum(delta.values()))**2
    assert total==3**len(sites)*sum(delta.values())
    assert var==3**len(sites)*result
    return 2**len(sites),probes


def blocks():
    # Two halves of length m². There are m disjoint m by m all-ones blocks
    # scaled by 1/sqrt(m). Each row and column has squared norm one.
    # Changing one block shows the difference between a norm bound on
    # every edit and stability under successful simulation.
    for m in range(2,130):
        n = 2*m*m
        edited = m
        assert F(edited,n)==F(1,2*m)
        norm_sq = m*m
        assert F(norm_sq,n)==F(1,2)
        # Random probe contracts all columns. Fourth-to-second moment ratio.
        assert F(3*m*m-2*m,m*m)<=3
    # Scalar normalized Hadamard examples, no fixed sparse support can capture
    # nonvanishing mass. Exact sign rows before normalization.
    for k in range(1,7):
        m = 2**k
        H = [[(-1)**((i&j).bit_count()) for j in range(m)] for i in range(m)]
        for i,j in product(range(m),repeat=2):
            assert sum(a*b for a,b in zip(H[i],H[j]))==m*(i==j)


if __name__=="__main__":
    totals = [verify(d,s) for d in range(1,5) for s in range(24)]
    blocks()
    print("sampling masks, probes",tuple(map(sum,zip(*totals))))
    print("repeated blocks 128, Hadamard checks 5460")
