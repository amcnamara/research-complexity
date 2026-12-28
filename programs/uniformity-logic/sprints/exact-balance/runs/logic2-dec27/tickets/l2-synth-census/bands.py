"""Check all bracket patterns on small promise blocks, including ties."""
from itertools import combinations_with_replacement, product


def bisect(yes):
    # Sentinels are included. Query no marker twice.
    left, right = 0, len(yes)-1
    seen = set()
    while right-left > 1:
        mid = (left+right)//2
        assert mid not in seen
        seen.add(mid)
        if yes[mid]:
            left = mid
        else:
            right = mid
    assert yes[left] and not yes[left+1]
    return left, len(seen)


def markers(p, K):
    # Scale is 24K. Delta is two units. Include equality in both
    # guaranteed tails and permit either reply in the intervening gap.
    for t in range(1,K+1):
        u = 16*K - 2*(4*t-3)
        if sum(x >= u+2 for x in p) >= t:
            yield (True,)
        elif sum(x > u-2 for x in p) < t:
            yield (False,)
        else:
            yield (False,True)


def selected(p, K, t):
    v = 16*K - 2*(4*t-1)
    strong = {i for i,x in enumerate(p) if x > v+2}
    possible = {i for i,x in enumerate(p) if x > v-2}
    assert len(strong) == t and strong == possible
    assert {i for i,x in enumerate(p) if x >= 16*K} <= strong
    assert strong <= {i for i,x in enumerate(p) if x > 8*K}
    return tuple(sorted(strong))


def check():
    cases = trials = changes = adj = diff = 0
    for K in range(1,5):
        # In the interval, every comparison boundary is an even integer.
        # One odd integer per gap suffices. Pad each case by two low labels.
        alphabet = (0, *range(8*K,16*K+1), 24*K)
        for vals in combinations_with_replacement(alphabet,K):
            p = (0,8*K)+vals
            cases += 1
            for replies in product(*markers(p,K)):
                y = (True,)+replies+(False,)
                trials += 1
                changes += any(not a and b for a,b in zip(y,y[1:]))
                t, probes = bisect(y)
                assert probes <= K.bit_length()
                choices = {j:selected(p,K,j) for j in range(K+1)
                           if y[j] and not y[j+1]}
                adj += len(choices)
                diff += t != max(choices)
                assert t in choices
    assert changes and diff

    # t=1 at K=1. The positive marker at u=14 can coexist with a
    # missing variable vote at data threshold 13, if we reduce the gap
    # between the thresholds to one unit. Both observations obey error < 2.
    p = (13,)
    assert True in next(markers(p,1))
    assert abs(14-p[0]) < 2 and abs(12-p[0]) < 2
    assert 12 < 13 and 12 >= 14-4
    print("profiles, transcripts, adjacent pairs", cases, trials, adj)
    print("nonmonotone, bisection differs from last", changes, diff)


if __name__ == "__main__":
    check()
