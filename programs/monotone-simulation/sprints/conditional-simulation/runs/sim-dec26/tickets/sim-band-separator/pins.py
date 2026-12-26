"""One-sided pinning and the extra cost of retaining rejecting inputs."""

from itertools import combinations, product
from math import comb


def pins():
    # Complete pairs drawn from exact zero, exact one and a clash.
    n = 3
    all_bits = (1 << n)-1
    words = range(1 << n)
    cases = no = yes = bad = 0
    for values in product((0, 1), repeat=len(words)):
        if any(values[x] > values[y] for x in words for y in words if x & y == x):
            continue
        # Extremes of all positive lifts on complete pairs have values f(P)
        # and f(P) OR any_clash. Both agree on complementary pairs.
        for p, neg, fixed in product(words, repeat=3):
            if p | neg != all_bits:
                continue
            cases += 1
            largest = p | fixed
            remaining = (neg & p) & ~fixed
            lower = values[largest]
            upper = lower or bool(remaining)
            if values[p]:
                yes += 1
                assert lower
            if not remaining and not values[largest]:
                no += 1
                assert not upper
            if not remaining and not values[p] and upper:
                bad += 1
    assert bad
    print("complete cases", cases, "yes", yes, "safe no", no, "bad enlargements", bad)


def triples(t):
    # All inter-group joins are present. Test the local contribution directly.
    edge = ((0, 1), (0, 2))
    for mask in range(4):
        edges = {(1, 2)} | {e for i, e in enumerate(edge) if mask >> i & 1}
        assert ((0, 1) in edges and (0, 2) in edges) == (len(edges) == 3)
    # Verify the number of parts and vertices outside the t triples.
    for w in range(8*t, 8*t+8):
        k = (w+1)//2
        assert 1 <= k-1-2*t <= w-3*t


def count(t, d):
    # By permuting slots and swapping the two edges per slot it suffices to
    # consider a pin occupying the first s positions, with zero orientation.
    all_d = list(map(frozenset, combinations(range(t), d)))
    optimum = 0
    for s in range(t+1):
        occupied = set(range(s))
        total = 0
        for sigma in product((0, 1), repeat=t):
            diff = {j for j in occupied if sigma[j]}
            # At a fixed upper word I is fixed but arbitrary. Choose the best
            # such I independently at each upper to upper bound every branch.
            options = {}
            for delete in all_d:
                if not diff <= delete:
                    continue
                for keep in range(1 << d):
                    missing = frozenset(j for k, j in enumerate(sorted(delete))
                                        if keep >> k & 1)
                    if not diff <= missing or not delete-missing <= occupied:
                        continue
                    tag = (frozenset(diff | (delete-missing)), frozenset(diff))
                    codes = options.setdefault(missing, set())
                    assert tag not in codes
                    codes.add(tag)
                    assert tag[0] - tag[1] | missing == delete
            total += max(map(len, options.values()), default=0)
        assert total <= 2**(t+d)
        optimum = max(optimum, total)
    return (1 << t)*comb(t, d), optimum


if __name__ == "__main__":
    pins()
    for t in range(1, 8):
        triples(t)
        counts = [count(t, d) for d in range(1, t+1)]
        print("slots", t, "entries (all incidences, maximal combinatorial capacity)", counts)
