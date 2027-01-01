"""Exact controls for trace.md using only direct mask laws, no feasibility oracle."""
from functools import lru_cache
from itertools import combinations
from math import comb, ceil, sqrt, log


def subs(items):
    return [frozenset(t) for i in range(len(items)+1) for t in combinations(sorted(items), i)]


def loss(j):
    return 1-j+comb(j, 2)


def fixture(masks, weights, s, depth, optional=None, accept=True):
    k = 9
    labels = frozenset(range(k))
    assert all(len(a) == 3 and a <= labels for a in masks)
    if optional is None:
        optional = labels
    count = [0]*5
    rounds = []

    def large(U, B):
        return [a for a in masks if not U & a and len(B & a) > s]

    def leaf(U, B):
        if large(U, B):
            return False
        # Explicit witnesses for the sufficient case only. Actual geometric
        # leaves can accept additional cases.
        lam = {}
        for a, weight in zip(masks, weights):
            if not U & a:
                t = a & B
                lam[t] = lam.get(t, 0)+weight
        assert all(len(t) <= s for t in lam)
        assert sum(lam.values()) <= sum(w*loss(len(a & U)) for a, w in zip(masks, weights))
        for i in B:
            assert sum(w for t, w in lam.items() if i in t) >= sum(
                w*(1-len(U & a)) for a, w in zip(masks, weights) if i in a)
        for i, j in combinations(B, 2):
            assert sum(w for t, w in lam.items() if i in t and j in t) <= sum(
                w for a, w in zip(masks, weights) if i in a and j in a)
        for W in subs(B):
            full = sum(w*loss(len(a & (U | W))) for a, w in zip(masks, weights))
            minor = sum(w*loss(len(t & W)) for t, w in lam.items())
            assert full >= minor >= 0
            count[0] += 1
        return True

    @lru_cache(None)
    def witness(h, U, B):
        assert not U & B
        live = B
        covered = set()
        changes = 0
        if h:
            for _ in range(k):
                good = {i for i in live if witness(h-1, U | {i}, live-{i})}
                if not good:
                    break
                covered.update(W for W in subs(live) if W & good)
                live -= good
                changes += 1
            assert not any(witness(h-1, U | {i}, live-{i}) for i in live)
            if U == frozenset() and B == optional:
                rounds.append(changes)
        N = len(large(U, B))
        rest = large(U, live)
        if rest and h:
            rates = [len(large(U | {i}, live-{i})) for i in live]
            assert min(rates)*k <= (k-s-1)*len(rest) <= (k-s-1)*N
            count[1] += 1
        ok = leaf(U, live)
        assert ok or N*(k-s-1)**h >= k**h
        if ok:
            covered.update(subs(live))
            assert covered == set(subs(B))
            count[2] += len(covered)
        count[3] += 1
        count[4] = max(count[4], changes)
        return ok

    assert witness(depth, frozenset(), optional) == accept
    return count, rounds


def roots():
    # One pass removes label 0. Only then is the second trace short
    # enough for the child on label 1 or 2 to accept.
    a = frozenset([0, 1, 2])
    b = frozenset([0, 3, 4])
    stats, rounds = fixture([a, b], [10**70, 1], 1, 1, frozenset(range(4)))
    assert rounds == [3]
    print("three changes", stats)
    masks = list(map(frozenset, combinations(range(9), 3)))
    samples = [masks[:10], masks[::7], masks]
    for sample in samples:
        weights = [10**(i % 7) for i in range(len(sample))]
        print("short budget", len(sample), fixture(sample, weights, 2, 3, accept=len(sample)<84)[0])
        h = ceil(3*log(len(sample)+1))
        print("masks", len(sample), h, fixture(sample, weights, 2, h)[0])


def scales():
    for r in range(3, 1025):
        k = 3*r
        d = comb(k, 2)
        s = min(k-2, ceil(sqrt(k*log(d+2))))
        h = ceil(k*log(d+2)/(s+1))
        assert 0 < s < k-1 and (d+1)*(k-s-1)**h < k**h


if __name__ == "__main__":
    roots()
    scales()
    print("1022 integer depth bounds")
