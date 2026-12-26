"""Exact finite controls for the later-layer comparison."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def guards(n, beta):
    """Every decreasing family on n erasures, every count threshold."""
    events = range(1 << n)
    prob = [beta**i.bit_count() * (1-beta)**(n-i.bit_count()) for i in events]
    count = 0
    for family in range(1 << len(events)):
        selected = [i for i in events if family >> i & 1]
        if any(not (family >> j & 1) for i in selected for j in events
               if j & i == j):
            continue
        mean = sum(prob[i] for i in selected)
        for delta in range(1, n+2):
            guard = [i for i in events if i.bit_count() < delta]
            joint = sum(prob[i] for i in selected if i in guard)
            assert joint >= mean * sum(prob[i] for i in guard)
            count += 1
    return count


def shift(n, beta, width, block):
    a = [Q(comb(n, i)) * beta**i * (1-beta)**(n-i) for i in range(n+1)]
    for i in range(n):
        assert a[i+1] / a[i] == (n-i)*beta / ((i+1)*(1-beta))
    for delta in range(block, n+1):
        first = delta-block
        bound = max(1, a[first+1]/a[first])**(width+block)
        assert sum(a[delta:delta+width])*block <= width*bound*sum(a[:delta])
    return n+1-block


def pool():
    # The safety test permits *every* subset of an exterior hit set if its
    # incident degrees are too low to participate in any target clique.
    n, k = 8, 4
    edges = list(combinations(range(n), 2))
    ext = [e for e in edges if max(e) >= 6]
    trials = 0
    for bits in product((0, 1), repeat=len(ext)):
        hits = {e for e,x in zip(ext,bits) if x}
        if any(sum(i in e for e in hits) >= k-1 for i in (6, 7)):
            continue
        for candidate in combinations(range(n), k):
            if max(candidate) >= 6:
                assert any(e not in hits for e in combinations(candidate, 2)
                           if max(e) >= 6)
                trials += 1
    return trials


def weights():
    total = 0
    for m in range(1, 19):
        for b in range(m+1):
            for delta in range(m-b, 2*m+1):
                for y in range(m+1):
                    marks = delta+b-y
                    assert 0 <= marks <= delta+b
                    assert y-b+marks == delta
                    total += 1
    return total


if __name__ == "__main__":
    print("guard intersections", sum(guards(4, b) for b in (Q(1,5),Q(2,3))))
    print("shift cases", sum(shift(100, b, 3, 8) for b in (Q(1,8),Q(1,9))))
    print("exterior tests", pool(), "layer counts", weights())
