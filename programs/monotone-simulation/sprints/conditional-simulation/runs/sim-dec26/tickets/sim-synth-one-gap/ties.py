"""Finite checks of the three positive rules for marked vertices."""
from itertools import combinations
from fractions import Fraction


def no_odd(n, masks):
    # Positive traversal in the original graph implements the complement
    # of these nonedge walks by swapping AND and OR.
    ends = [1 << i for i in range(n)]
    for length in range(1, n+1):
        nxt = [0]*n
        for i in range(n):
            for j in range(n):
                if ends[i] & (1 << j):
                    nxt[i] |= masks[j]
        if length % 2 and any((b >> i) & 1 for i, b in enumerate(nxt)):
            return False
        ends = nxt
    return True


def check():
    rows = 0
    counts = [0, 0, 0]
    for n in range(2, 7):
        pairs = list(combinations(range(n), 2))
        bits = [(i, j, 1 << h) for h, (i, j) in enumerate(pairs)]
        candidates = sorted(range(1 << n), key=int.bit_count, reverse=True)
        for bad in range(1 << len(pairs)):
            adj = [0]*n
            kept = (1 << n)-1
            for i, j, b in bits:
                if b & bad:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
                    kept &= ~(1 << i)
            def empty(w):
                return not any((w >> i) & 1 and adj[i] & w for i in range(n))
            assert empty(kept)
            largest = next(w.bit_count() for w in candidates if empty(w))
            easy = n-bad.bit_count()
            scale = n+1
            score = sum(scale//(1+q.bit_count()) for q in adj)
            real = sum(Fraction(1, 1+q.bit_count()) for q in adj)
            assert Fraction(score, scale) <= real < Fraction(score, scale)+1
            assert real <= largest
            bip = no_odd(n, adj)
            for k in range(1, n+1):
                tests = (easy >= k, score > (k-1)*scale,
                         bip and adj.count(0) >= 2*k-n)
                assert not any(tests) or largest >= k
                assert not real >= k or tests[1]
                for i, v in enumerate(tests):
                    counts[i] += v
                rows += 1
    return rows, counts


def cycle(t, lengths):
    masks = [0]*t
    start = 0
    for n in lengths:
        for i in range(n):
            j = start + (i+1)%n
            masks[start+i] |= 1 << j
            masks[j] |= 1 << (start+i)
        start += n
    assert start == t
    return masks


def transversal():
    rows = 0
    for b in range(3, 10):
        for g in range(1, b//2+1):
            # Hold one matching fixed and count the successful exclusion
            # sets. The reverse count follows by permutation symmetry.
            hits = 0
            for omit in combinations(range(b), g):
                hits += all((2*i in omit) != (2*i+1 in omit) for i in range(g))
                rows += 1
            assert hits == 2**g
    return rows


if __name__ == "__main__":
    print("transversal rows", transversal())
    print("all hosts and cutoffs", check())
    for s in range(3, 40):
        even = cycle(2*s, [2*s])
        odds = cycle(2*s, [3, 2*s-3])
        assert [q.bit_count() for q in even] == [q.bit_count() for q in odds]
        assert no_odd(2*s, even) and not no_odd(2*s, odds)
    print("cycle pairs", 37)
