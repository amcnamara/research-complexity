"""Exact checks on a family of crossing segments with a parallel summand."""
from itertools import combinations
from fractions import Fraction as F

edge_tests = unit_tests = probes = budgets = 0
for d in range(2, 7):
    n = 1 << d
    labels = range(d)
    def word(x):
        return [1]+[x >> i & 1 for i in labels]+[
            (x >> i & 1)*(x >> j & 1) for i,j in combinations(labels,2)]
    words = [word(x) for x in range(n)]
    # J has one segment [0,2 b_X] per word, plus an offset.
    # The generic wall price below exposes just this segment on J.
    for x in range(1,n):
        contacts = [c for c in range(1,n) if (c & x).bit_count()==1]
        for c in contacts:
            def single(i):
                return (4*d if c >> i & 1 else 0)+(1 if x >> i & 1 else -1)
            singles = [single(i) for i in labels]
            pairs = [-8*d*((c >> i & 1)*(c >> j & 1)) for i,j in combinations(labels,2)]
            price = [-4*d-x.bit_count()]+singles+pairs
            values = [sum(a*b for a,b in zip(price,w)) for w in words]
            assert values[x]==0 and all(v<0 for i,v in enumerate(values) if i!=x)
            # Each added generator 2g_i has its prescribed sign.
            assert all(((d+1)*s-sum(singles))*(1 if c>>i & 1 else -1)>0
                       for i,s in enumerate(singles))
            assert all(0<=j<j+1<=3 for j in (0,F(1,2),1,2))
            edge_tests += 1
        for a in range(1,n):
            if a & x:
                continue
            for q in range(1,d+1):
                blocks = [((1<<q)-1)<<s for s in range(0,d,q)]
                seen = set()
                for c in contacts:
                    pivot = x & c
                    # Weight the true-sum and auxiliary constraints separately.
                    # Each block has just one charged pattern, a & block.
                    slots = tuple(int(bool(pivot & block & ~(a & block))) for block in blocks)
                    assert sum(slots)==1
                    for i in labels:
                        if a>>i & 1:
                            assert not (x>>i & 1)
                            assert all((c>>j & 1)-int(bool(pivot>>j & 1))*(x>>i & 1)==(c>>j & 1)
                                       for j in labels)
                    seen.add(slots)
                    unit_tests += 1
                assert len(seen)==sum(bool(x & block) for block in blocks)
                probes += 1

for d in range(2,101):
    for B in (1,d,d*d,d**3,2**(d//2),2**d,2**(d+1)):
        q = min(d,(B+d).bit_length()-1)
        assert q>=1 and (1<<q)<=B+d
        assert ((d+q-1)//q-1)*q<d
        budgets += 1

# A projected point at the first face, two outside vertices and a
# bounded auxiliary choice over each. Check all grid mixtures.
samples = [(0,(0,0)),(1,(4,-3)),(3,(-7,11))]
tested = 0
for i in range(17):
    for j in range(17-i):
        weights = (16-i-j,i,j)
        delta = sum(w*v[0] for w,v in zip(weights,samples))
        for k in range(2):
            error = sum(w*v[1][k] for w,v in zip(weights,samples))
            assert abs(error)<=4*delta and (delta>0 or error==0)
            tested += 1
print("walls, unit vectors, probes, budgets, face restrictions",
      edge_tests, unit_tests, probes, budgets, tested)
