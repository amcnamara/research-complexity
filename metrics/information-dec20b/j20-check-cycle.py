"""Exact boundary tests on the six-cycle and a support with a nontrivial alias."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import comb
from random import Random


def alias():
    letters = ((0,0,0), (1,1,0), (1,0,1), (0,1,1), (1,1,1))
    w = (1,-1,-1,-1,2)
    assert sum(w) == 0 and all(sum(a*b for a,b in zip(w,x)) == 0 for x in zip(*letters))
    assert all((int(i==4)+sum(s))%2 == 0 for i,s in enumerate(letters))
    print("last corner admits a pi alias")


def cycle():
    edges = [(i, (i+b)%3) for i in range(3) for b in range(2)]
    xs = [tuple(int(i==x) for x in edge for i in range(3)) for edge in edges]
    assert len({tuple(a+b for a,b in zip(x,y))
                for x,y in combinations_with_replacement(xs,2)}) == 21
    assert all(sum(row[::2]) == sum(row[1::2]) for row in zip(*xs))
    # Sharp margin-only overlap at the central table. No floating comparisons.
    for k in (1,2,7,31,127,511):
        overlap = F(comb(2*k,k)**3, sum(comb(2*k,h)**3 for h in range(2*k+1)))
        assert F(1,4) <= k*overlap**2 <= 2
    # q proportional to U exp(pi/2 times H) with arbitrary integer
    # single-site fields and 6 by 6 cross terms. Normalization cancels in modulus.
    rng = Random(357)
    tests = 0
    for weights in ([5,1,1,1,1,1], [1,1,1,1,1,1], [3,1,2,1,4,1]):
        total = sum(weights)
        for t in range(17):
            matrix = [[rng.randrange(-40,41) for _ in range(6)] for _ in range(6)]
            fields = [[rng.randrange(-18,19) for _ in range(6)] for _ in range(2)]
            scores = {}
            for i,j in product(range(6), repeat=2):
                if t == 0:
                    scores[i,j] = -(int(i==0)+int(j==0))
                else:
                    scores[i,j] = fields[0][i]+fields[1][j]+sum(
                        a*b*matrix[u][v] for u,a in enumerate(xs[i]) for v,b in enumerate(xs[j]))
            for theta in range(4):
                loss = (F(min(weights),total)**3/3)*[0,F(1,2),1,F(1,2)][theta]
                squared = []
                for u in range(4):
                    bins = [0]*4
                    for (i,j),h in scores.items():
                        bins[(theta*(int(i==0)+int(j==0))+u*h)%4] += weights[i]*weights[j]
                    squared.append(F((bins[0]-bins[2])**2+(bins[1]-bins[3])**2,total**4))
                if t == 0:
                    assert squared[theta] == 1
                    if weights[0] == 5:
                        assert squared[(theta+2)%4] == 0
                for u,v in product(range(4), repeat=2):
                    assert squared[u]*squared[v]*squared[(u+v)%4] <= (1-loss)**4
                    tests += 1
    print(tests, "two-site squared boundary products including zeros and resonances")


if __name__ == "__main__":
    alias()
    cycle()
