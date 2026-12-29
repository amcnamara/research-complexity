"""Finite binary rank tests of the simultaneous interval refinement."""
from itertools import combinations
from collections import Counter
from random import Random

rng = Random(617)
stats = Counter()


def rank(A, S):
    base = {}
    for i in S:
        v = A[i]
        while v:
            j = v.bit_length()
            if j not in base:
                base[j] = v
                break
            v ^= base[j]
    return len(base)


def split(a, b, matrices, labels, all_matrices):
    if not matrices:
        if a == b:
            return
        stats['nonempty intervals'] += 1
        for k in range(len(b-a)+1):
            for sub in combinations(b-a,k):
                for c,A in zip(labels, all_matrices):
                    assert rank(A, a.union(sub))-rank(A,a) == c*k
                    stats['rank checks'] += 1
        return
    x = set(a)
    for i in sorted(b-a):
        if rank(matrices[0],x|{i}) > rank(matrices[0],x):
            x.add(i)
    split(a,x,matrices[1:],labels+[1],all_matrices)
    split(x,b,matrices[1:],labels+[0],all_matrices)
    assert (x-a).isdisjoint(b-x) and (x-a)|(b-x) == b-a


for _ in range(300):
    b = set(range(11))
    a = set(rng.sample(range(11), rng.randrange(4)))
    matrices = [[rng.randrange(1 << rng.randrange(1,8)) for i in b]
                for j in range(3)]
    split(a,b,matrices,[],matrices)
print(dict(stats))
