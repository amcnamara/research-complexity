"""Finite adverse tests for the accounting in observations.md."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb


def scheduled():
    # Five pairwise independent offsets. The third offset can be recovered
    # from two, so conditioning on all the missed probes would be unsafe.
    p, q, k = 5, 4, 2
    dates = list(combinations(range(q), k))
    seeds = list(product(range(p), repeat=2))

    def run(seed, policy, force=None):
        a, b = seed
        x, y = policy
        hits, inspected, replies = [], [], []
        for t in range(q):
            key = (x+t) % p
            guess = (t*t + x*t + y) % p
            actual = (a*key+b) % p
            good = actual == guess
            if force is None or t in force:
                inspected.append(key)
            if good and (force is None or t in force):
                hits.append(t)
                replies.append(actual)
                y = (y + key + 2*actual) % p
            else:
                replies.append(None)
            if len(hits) == k:
                break
        return tuple(hits), replies, inspected

    total = 0
    for policy in seeds:
        success = 0
        for seed in seeds:
            hits, replies, _ = run(seed, policy)
            actual, rerun, inspected = run(seed, policy, hits)
            assert (hits, replies) == (actual, rerun)
            assert len(set(inspected)) == len(hits)
            success += len(hits) == k
        assert success <= comb(q, k)
        for times in dates:
            n = sum(run(seed, policy, times)[0] == times for seed in seeds)
            assert n == 1
            total += n
    print(total, "two-discovery schedules on", len(seeds)**2, "adaptive runs")


def jumps():
    # The test may compare any two of the three positions to arbitrary
    # values. The analysis sees the first value and neighbors of all matches.
    size = 4
    tapes = list(product(range(size), repeat=3))
    choices = [(i, a, j, b) for i, j in combinations(range(1, 4), 2)
               for a, b in product(range(size), repeat=2)]
    initial = [tuple(t for t in tapes if t[0] == v) for v in range(size)]
    states = {(t, frozenset({0}), False) for t in initial}
    comparisons = 0
    for time in range(3):
        later = set()
        for possible, hit, jumped in states:
            known = {i for i in range(1, 4) if any(abs(i-j) <= 1 for j in hit)}
            for i in known:
                assert len({w[i-1] for w in possible}) == 1
            for i in set(range(1, 4))-known:
                counts = Counter(w[i-1] for w in possible)
                assert len(counts) >= size-time and len(set(counts.values())) == 1
            for i, a, j, b in choices:
                groups = defaultdict(list)
                jumps_here = 0
                for tape in possible:
                    new = frozenset(k for k, v in ((i, a), (j, b)) if tape[k-1] == v)
                    lucky = bool(new-known)
                    jumps_here += lucky
                    matched = hit | new
                    if not (jumped or lucky):
                        assert matched == set(range(max(matched)+1))
                    revealed = tuple(tape[u-1] if any(abs(u-v) <= 1 for v in matched) else -1
                                     for u in range(1, 4))
                    groups[new, revealed, jumped or lucky].append(tape)
                probes = len({i, j}-known)
                assert jumps_here*(size-time) <= probes*len(possible)
                comparisons += 1
                for (new, _, jump), subset in groups.items():
                    later.add((tuple(subset), hit | new, jump))
        states = later
    print(comparisons, "conditional jump tests,", len(states), "final histories after merging")


def estimates():
    for j in (128, 256, 512, 1024, 2048, 4096):
        n, m, L = 1 << j, 1 << (j//4), 1 << (3*j//4)
        q, a, A, H = n*j//65536, 16*j, 1 << (16*j), 65536*m
        U, D = 8*L*A, (1 << 15)*m*m
        s = 4*j
        assert 2*D*U == 1 << (19+69*j//4)
        assert 2*D*U*8*m**2 <= 1 << (j*j)
        assert 16*(1+2*s) <= m and 16*q < m*L*a
        assert (5*q*L << (12*j)) <= A
        assert (q*(2*L+1) << (12*j)) <= A-q
        assert q+1 <= 1 << (2*j)
        assert 32*80*3*5*m <= H
        assert 5*m//16-8*j*j >= 3*j*j+2
        assert 12*j*m//16-8*j*j >= 3*j*j+2
        assert 2*q+(3+2*j*j)*m//2+(2*j-a)*n//2 <= -5*n*j
        assert 5*n*j >= 3*j*j+2
        assert 16*(4*m)*(8*m+1)**2+1 <= 8192*m**3
        assert (2*D*U)**2*(8192*m**3) == 1 << (51+141*j//4)
    print("six growth controls and final certificate constants")


if __name__ == "__main__":
    scheduled()
    jumps()
    estimates()
