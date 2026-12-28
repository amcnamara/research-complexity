"""Check the scalar routing argument on finite, intentionally easy laws.

The pair laws need not be hard for all tests. We check the exact drift
assumptions used for one table and count necessary events, not separators.
"""
from itertools import product, permutations, combinations
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
from math import comb, perm


def ties():
    count = 0
    for k in range(9):
        M = 1 << k
        for p,y in product(range(M), range(2)):
            assert sum((p,y) >= (a,1) for a in range(M)) == p+y
            assert sum(p >= a for a in range(1,M)) == p
            count += 1
    print("ties",count)


def sliding():
    count = 0
    for size in range(3,10):
        for n in range(1, size+1):
            for s in range(1,size+1):
                # Layer average for an AND of s of the positions.
                g = [F(comb(j,s),comb(size,s)) for j in range(size+1)]
                m = size-n+1
                avg = [sum(g[j:j+m], F(0))/m for j in range(n+1)]
                for i,j in combinations(range(n+1),2):
                    assert 0 <= avg[j]-avg[i] <= F(j-i,m)
                    count += 1
    print("sliding pairs",count)


def trials():
    N,n,R = 10,4,2
    delta = F(2,5)
    # Uniform true 01 or 23, false 02 or 13, all at weight two.
    yes, no = ((0,1),(2,3)), ((0,2),(1,3))
    rho = delta/(1-delta)
    sign = Counter()
    start = tuple(range(N))

    def candidates(i):
        # A different monotone function for each sole low flag.
        return frozenset([(0,1,2),(3,4,5)][i])

    @lru_cache(None)
    def run(i, available):
        if i == R:
            return 1
        required = candidates(i)
        wins = total = 0
        by_remaining = Counter()
        for where in permutations(available,n):
            unused = tuple(j for j in available if j not in where)
            # Average over all orders and a uniform prefix size. For
            # s specified padding ones the probability is exactly 1/(1+s)
            # by the uniform position of a distinguished stop symbol.
            def eval_law(law):
                return sum((F(int(required <= set(unused) | {where[j] for j in sample}),
                              len(required.intersection(unused))+1)
                           for sample in law), F(0))/len(law)
            diff = eval_law(no)-eval_law(yes)
            sign[diff] += 1
            assert diff >= -delta
            total += diff
            if diff >= 1-2*delta:
                wins += 1
                by_remaining[unused] += 1
        assert total == 0
        assert wins <= rho*perm(len(available),n)
        return sum(v*run(i+1,u) for u,v in by_remaining.items())

    survived = run(0,start)
    possible = perm(N,R*n)
    assert 0 < survived <= rho**R * possible
    assert min(sign) < 0 < max(sign)
    print("necessary events", survived, "of", possible, "cached local differences",
          {str(q):sign[q] for q in sorted(sign)})
    # Verify the padding formula independently by counting subsets.
    checks = 0
    for l in range(7):
        for s in range(l+1):
            mass = sum(F(comb(l-s,j-s),comb(l,j)) for j in range(s,l+1))/(l+1)
            assert mass == F(1,s+1)
            checks += 1
    print("padding averages", checks)


if __name__ == "__main__":
    ties()
    sliding()
    trials()
