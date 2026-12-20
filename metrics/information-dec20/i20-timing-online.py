"""Exact controls for causal substitution and the two gaps. No dependencies."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations, product


def partitions(n, limit, row=(0,)):
    if len(row)==n:
        yield row
        return
    for c in range(min(2+max(row),limit)):
        yield from partitions(n,limit,row+(c,))


def check_allocations(k):
    L = 2**k
    star = L
    rows = [(list(range(k)), [star]*(k-1)+list(range(L)))]
    for i,b in product(range(k), range(2)):
        rows.append(([i], [star]+[t for t in range(L) if (t>>i)&1 == b]))
    count = 0
    for f in partitions(L+1,L):
        assigned = [f[star]]*k
        if f[star] not in f[:L]:
            x,y = next((x,y) for x,y in combinations(range(L),2) if f[x]==f[y])
            i = (x^y).bit_length()-1
            assigned[i] = f[x]
        for shared,target in rows:
            residual = Counter(f[t] for t in target)
            residual.subtract(assigned[i] for i in shared)
            assert min(residual.values())>=0
            assert sum(residual.values())==len(target)-len(shared)
        count += 1
    # One unit from every shared pool cannot fit in the star column.
    assert k>rows[0][1].count(star)
    return count


def capacity(k):
    L=2**k
    a=[max(0,t-1) for t in range(L+2)]
    for j in range(1,k+1):
        a=[min(a[i]+a[t-i] for i in range(t+1)) for t in range(L+2)]
        assert a==[max(0,t-2**j) for t in range(L+2)]
    assert a[-1]==1


def paths():
    # Exclusion on five symbols. On each path use the same first split
    # regardless of the second query, and check all leaf probabilities.
    letters = frozenset(range(5))
    subsets = [frozenset(t for t in letters if b>>t & 1) for b in range(32)]
    def mass(S,v):
        return [F(len(S)-int(i in S)-v,3) for i in letters]+[F(v)]
    def split(S,v,Q,j):
        yes = S & Q
        t = min(v,max(0,len(yes)-2**j))
        children = [(yes,t),(S-yes,v-t)]
        parts = [mass(T,a) for T,a in children]
        assert all(b>=0 for part in parts for b in part)
        assert [x+y for x,y in zip(*parts)]==mass(S,v)
        return children
    count = 0
    for first in subsets:
        root = split(letters,1,first,1)
        for second in subsets:
            for S,v in root:
                for T,t in split(S,v,second,0):
                    w = mass(T,t)
                    for x in letters:
                        assert (3*w[x]+w[5])/4 == F(len(T-{x}),4)
                        count += 1
    return count


if __name__ == '__main__':
    for k in [2,3]:
        print('depth',k,'announced partitions',check_allocations(k))
    for k in range(1,10):
        capacity(k)
    print('exact online leaf checks',paths())
