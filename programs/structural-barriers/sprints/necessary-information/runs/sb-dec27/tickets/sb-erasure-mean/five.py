"""Check the two-projection lemma and the fixed-mask positive regime."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from counts import span, redraw
from patterns import counts_all, peel


def spaces(d):
    subspaces = {frozenset([0])}
    for _ in range(d):
        subspaces |= {S | {s^v for s in S} for S in subspaces for v in range(1<<d)}
    return sorted(subspaces, key=lambda s:(len(s),sorted(s)))


def projections(d, b):
    # A projection is specified by its row space. Its output rank on a matrix
    # is the dimension of the row space after applying that matrix.
    stats=[]
    for space in spaces(d):
        for threshold in range(1,min(b,len(space).bit_length()-1)+1):
            stats.append((space,threshold))
    hits=[0]*len(stats)
    for idx, columns in enumerate(product(range(1<<d),repeat=b)):
        image = [sum(((u&v).bit_count()%2)<<j for j,v in enumerate(columns))
                 for u in range(1<<d)]
        for i,(space,threshold) in enumerate(stats):
            if len({image[u] for u in space}) >= 1<<threshold:
                hits[i] |= 1<<idx
    tests=0
    for a,bits in combinations_with_replacement(hits,2):
        assert (a & bits).bit_count()*2**(d*b) >= a.bit_count()*bits.bit_count()
        tests+=1
    print("projection dimension, block dimension, pairs", d,b,tests)


def patterns(n,k):
    sides,hist=counts_all(n,k)
    counts=Counter()
    for indices in combinations(range(len(sides)),5):
        sets=[sides[i] for i in indices]
        joint=F(hist[sum(1<<i for i in indices)], 2**(n*k))
        R=redraw(k, tuple(map(len,sets)),len(set.intersection(*sets)))
        assert joint>=R
        counts["all"]+=1
        if not peel(sets):
            counts["outside earlier check"]+=1
    # The extremal obstruction at six.
    core=set(range(k-2))
    req=[core|set(pair) for pair in combinations(range(k-2,k+2),2)]
    assert hist[sum(1<<sides.index(s) for s in req)] == 0
    assert redraw(k,(k,)*6,k-2)>0
    print("fixed patterns",n,k,dict(counts))


if __name__=="__main__":
    for d,b in [(3,3),(4,2)]:
        projections(d,b)
    for n,k in [(4,2),(5,3)]:
        patterns(n,k)
