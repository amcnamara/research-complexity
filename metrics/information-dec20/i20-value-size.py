"""Small exact checks of partition and extension arguments."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial


def check_partitions():
    # Fixed first state, conditional law over all ordered blocks.
    checks = 0
    for n in range(2, 8):
        for m in range(1, n+1):
            full, remainder = divmod(n, m)
            blocks = Counter()
            leftover = 0
            for perm in permutations(range(n)):
                index = perm.index(0)
                if index >= full*m:
                    leftover += 1
                else:
                    start = (index//m)*m
                    blocks[perm[start:start+m]] += 1
            assert F(leftover, factorial(n)) == F(remainder, n)
            assert len(blocks) == m*factorial(n-1)//factorial(n-m)
            assert set(blocks.values()) == {full*factorial(n-m)}
            # Probability that iid decoys collide with each other or state 0.
            chance = 1 - F(factorial(n-1), factorial(n-m)*n**(m-1))
            assert chance <= F(m*m, n)
            checks += 1
    return checks


def check_extension():
    # Erasure vs exclusion, state count k. Project off the null direction
    # for the linear extension of the map on row space.
    checks = 0
    for k in range(3, 10):
        q = F(k-2, k-1)
        a = [[F(i == j, k-1) for j in range(k)] + [q] for i in range(k)]
        b = [[F(i != j, k-1) for j in range(k)] for i in range(k)]
        # A annihilates v. Q = I - v u^T with u^T v = 1 and ||u||_1=1/(k-2).
        v = [-(k-2)]*k + [1]
        u = [F(-1, k*(k-2))]*k + [0]
        proj = [[int(i == j)-v[i]*u[j] for j in range(k+1)] for i in range(k+1)]
        signed = [[sum(row[i]*(k-1)*b[i][j] for i in range(k)) for j in range(k)]
                  for row in proj]
        rule = []
        for row in signed:
            assert sum(map(abs, row)) <= 2
            prob = [max(F(0), t)/2 for t in row]
            prob[0] += 1-sum(prob)
            rule.append(prob)
        for i, j in product(range(k), repeat=2):
            assert sum(a[i][h]*signed[h][j] for h in range(k+1)) == b[i][j]
            assert sum(a[i][h]*rule[h][j] for h in range(k+1)) >= b[i][j]/2
            checks += 1
    return checks


if __name__ == "__main__":
    print(check_partitions(), "partition laws")
    print(check_extension(), "signed and stochastic entries")
