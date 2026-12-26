"""Small finite controls for the threshold law and adaptive read accounting."""
from collections import Counter
from itertools import combinations, product
from math import comb

def subsets(a):
    for i in range(len(a)+1):
        yield from map(frozenset, combinations(a, i))

def reserve():
    tests = changed = 0
    for n in range(3, 9):
        data = frozenset(range(n))
        reserve = frozenset(range(n, 2*n))
        a = n//2
        for X in map(frozenset, combinations(data, a)):
            for g in (1, 2):
                for T in (frozenset(), frozenset([n])):
                    for D in map(frozenset, combinations(reserve-T, g+1)):
                        # Truth on the gadget is an active count comparison.
                        assert len(X | D) == a+g+1
                        for e in X:
                            Z = (X | D) - {e}
                            assert len(Z) == a+g and len(Z & data) < a
                            assert Z.isdisjoint(T)
                            # A proof without e cannot exclude Z.
                            assert X-{e} <= Z
                            tests += 1
                        # Deleting after adding just g spares misses the slice.
                        assert len((X | D)-{min(X),min(D)}) < a+g
                        changed += 1
    print("one-deletion checks and wrong-gap controls",tests, changed)

def trace(x, mode):
    # These orderings are chosen before x is drawn.
    remaining = list(range(len(x)))
    prior = 1
    reads = []
    while remaining:
        if mode == 0:
            j = 0
        elif mode == 1:
            j = -1 if prior % 2 else 0
        else:
            j = (prior**2+3*prior+1) % len(remaining)
        i = remaining.pop(j)
        reads.append(i)
        if prior % 3 == 0:
            reads.append(i)
        prior = 2*prior + x[i]
    return list(dict.fromkeys(reads)),len(reads)

def adaptive():
    histograms = paths = repeats = stopped = 0
    for k in range(1,14):
        for mode in range(3):
            counts = [Counter() for j in range(k+1)]
            answers = set()
            for x in product((0,1), repeat=k):
                order, raw = trace(x, mode)
                repeats += raw > k
                word = tuple(x[i] for i in order)
                assert len(word)==k and word not in answers
                answers.add(word)
                paths += 1
                best = k
                for j in range(k+1):
                    z = j-sum(word[:j])
                    h = sum(word[j:])
                    counts[j][z+h] += 1
                    best = min(best, z+h)
                if best <= k//5:
                    stopped += 1
            for row in counts:
                assert row == {i:comb(k,i) for i in range(k+1)}
                histograms += 1
            assert len(answers)==2**k
    print("adaptive orders, repeated probes, binomial rows, hindsight successes",
          paths, repeats, histograms, stopped)

def skipping():
    cases = 0
    for k in range(1,8):
        U = set(range(k))
        for X in subsets(U):
            for Q in subsets(U):
                for T in subsets(U-X):
                    # All required positive labels used, no extras.
                    cost = len(T)+len((Q-X)-T)+len(X-Q)
                    assert cost >= len(Q ^ X)
                    # An all-read history can cost zero on a positive threshold.
                    if Q == U and not T:
                        assert cost == k-len(X)
                    cases += 1
    print("paid and bypassed negative cases",cases)

if __name__=="__main__":
    reserve()
    adaptive()
    skipping()
