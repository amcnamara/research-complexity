"""Finite counting and stopped-replay tests. The two components are separate."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from math import comb


def sets(f, first):
    n = len(f) - 1
    t = f.index(n)
    red = tuple(i for i in range(n) if i != t)
    inc = {}
    for loc, j in enumerate(red):
        if f[j] == t:
            continue
        inc[j] = {j, f[j]}
        if first:
            inc[j].update(n + 1 + (loc + i) % (n-1) for i in range(3))
    return t, inc


def counts(n, d):
    stats = Counter()
    for f in permutations(range(n+1)):
        if any(i == u for i, u in enumerate(f)):
            continue
        t, fs = sets(f, True)
        assert len(fs) >= n-2
        for r in fs:
            g = list(f)
            g[t], g[r] = f[r], f[t]
            assert g.index(n) == r and sets(g, False)[1][t] == {t, f[r]}
            assert t not in fs[r]
            assert len(fs[r] | {t, f[r]}) == 6
            stats["orders"] += 1
        for first in (True, False):
            _, pools = sets(f, first)
            Δ = 3 if first else 2
            rows = sorted(set.union(*pools.values()))
            freq = Counter(x for group in pools.values() for x in group)
            assert max(freq.values()) <= Δ
            # Unordered groups. A first marked row can depend on the group.
            dist = defaultdict(Counter)
            for group in combinations(pools, d):
                for j in group:
                    dist[group][j] += 1
                for x in rows:
                    secret_hits = sum(x in pools[j] for j in group)
                    assert secret_hits <= Δ
                    stats["first"] += 1
            assert all(set(c.values()) == {1} and len(c) == d for c in dist.values())
            for h in pools:
                # At fixed deletion, allow an arbitrary set of up to two
                # marked rows depending on h alone. Count OTHER members.
                groups = [set(group)-{h} for group in dist if h in group]
                assert len(groups) == comb(len(pools)-1, d-1)
                for m in range(1, 3):
                    for marks in combinations(rows, m):
                        hits = sum(any(pools[j].intersection(marks) for j in rest)
                                   for rest in groups)
                        assert hits * (len(pools)-1) <= len(groups) * (d-1) * Δ * m
                        stats["other"] += 1
    return stats


def hist(mode, secret, group, last):
    # Each row has 8 uniform bits conditional on parity. Generate by lazy
    # conditioning, including the case that a whole row elsewhere is read.
    # Modes: 0 nominal, 1 alter the secret rows, 2 alter also the common row.
    # At last=True stop the raw test on the secret and the common row only.
    # Otherwise stop on the first member of the entire group that is hit.
    a = 2
    common = 3
    protected = {secret, common}
    parity = [int((mode > 0 and j == secret) or (mode == 2 and j == common))
              for j in range(4)]
    hist = Counter()

    def rule(read):
        chosen = setup_bit = read(0, 0)
        if chosen:
            chosen ^= read(1, 0)
        # These direct observations ignore which member is the secret.
        x = [read(j, 2) for j in group]
        flag = read(common, 3 + chosen)
        flag ^= read(group[x[0] % len(group)], 4)
        # A mock adaptive validation. The diagnostic counter counts setup
        # and these reads separately from direct reads.
        idx = group[(sum(x) + flag) % len(group)]
        query = (common if flag else idx, 6)
        b = read(*query)
        diag = int(secret == 0) + int(setup_bit and secret == 1)
        diag += int(query[0] in protected)
        if diag >= a:
            return "diagnostic"
        # Run the unmodified post-setup test, from scratch and in its
        # own order. The first row reaching the threshold matters.
        for j in (group[(b+flag) % len(group)], common, *group):
            u = read(j, 1)
            v = read(j, 7)
            if j in (protected if last else group):
                return "first", j, u ^ v
            if u:
                for l in range(8):
                    read(j, l)
        raise AssertionError

    class Need(Exception):
        pass

    assigned = {}

    def read(j, l):
        if (j,l) not in assigned:
            raise Need(j,l)
        return assigned[j,l]

    def branch(mass):
        try:
            event = rule(read)
        except Need as err:
            j,l = err.args
            seen = [v for (r,_),v in assigned.items() if r == j]
            ans = [0,1] if len(seen) < 7 else [parity[j] ^ (sum(seen) % 2)]
            for v in ans:
                assigned[j,l] = v
                branch(mass / len(ans))
                del assigned[j,l]
            return
        for changed in (protected if last else [secret]):
            assert sum(j == changed for j,l in assigned) <= 3*a
        hist[event] += mass

    branch(Fraction(1))
    assert sum(hist.values()) == 1
    return hist


if __name__ == "__main__":
    print(counts(5, 3))
    cases = 0
    for group in combinations(range(3), 2):
        for secret in group:
            assert hist(0, secret, group, False) == hist(1, secret, group, False)
            assert hist(1, secret, group, True) == hist(2, secret, group, True)
            cases += 2
    print("conditional histogram comparisons", cases)
