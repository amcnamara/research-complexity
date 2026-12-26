"""Stress the insertion-order and last-visit implications of (8) and (9).
The small parameters test identities, not the asymptotic probability bound.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from random import Random

K = 5
END = 4
V = range(K)
N = 3*K
pairs = list(combinations(range(N), 2))
triples = list(combinations(range(N), 3))


def test(seed):
    rng = Random(seed)
    fair = {e: rng.randrange(2) for e in pairs}
    # Ensure every 3-position interval contributes an available cycle.
    for j in V:
        a = 3*j
        fair[a, a+1] = fair[a+1, a+2] = 1
        fair[a, a+2] = 0
    sets = [frozenset(c) for s in range(1, K+1) for c in combinations(V, s)]
    # A term is a cycle with one extra literal. Its chosen cover includes
    # the first two cycle vertices and the first endpoint of the extra edge.
    terms = [(t, e, b) for t in triples for e in rng.sample(pairs, 3)
             for b in (0, 1)]
    # Always include a tail comparison reversed on activating interval 1.
    terms.insert(0, ((0, 1, 2), (3, 5), 1))
    code = {s: (sum(s)+len(s)**2) % 2 for s in sets}
    good, marked, hits, pay, escaped = {}, {}, {}, {}, 0
    for s in sets:
        i = min(s)
        x = {(a, b): fair[a, b] if (b//3 <= i or
                (a//3 == b//3 and a//3 in s)) else 1 for a, b in pairs}
        live = set()
        viable = {}
        for a, ((u, v, w), e, val) in enumerate(terms):
            if not (x[e] == val and x[u, v] == x[v, w] != x[u, w]):
                continue
            # Codes are optional on a subset of the columns.
            if a % 3 and a % 2 != code[s]:
                continue
            live.add(a)
            edges = ((u, v), (v, w), (u, w), e)
            if any(p//3 < i and q//3 <= i for p, q in edges):
                escaped += 1
                continue
            assert u//3 == v//3 == w//3 and u//3 in s
            viable[a] = u//3
            marked[s, a] = {t//3 for t in (u, v, e[0]) if t//3 > i} - s
        hits[s] = live
        pay[s] = sum(1+a % 7 for a in live)
        assert pay[s] > 0
        good[s] = viable
    kept, broken = 0, 0
    for s in sets:
        for t in sets:
            if s < t and code[s] == code[t]:
                for a in good[s]:
                    if marked[s, a].isdisjoint(t):
                        assert a in hits[t]
                        kept += 1
                    elif a not in hits[t]:
                        broken += 1
    assert escaped and broken  # Controls dropping the two protection tests.
    counts = {}
    paths = 0
    for perm in permutations(V):
        final = frozenset(perm[:END])
        cum, last, seen = {}, {}, set()
        for j in range(1, END+1):
            s = frozenset(perm[:j])
            y = code[s]
            last[y] = s
            for a, index in good[s].items():
                if index != perm[j-1] or not marked[s, a].isdisjoint(final):
                    continue
                assert a not in seen
                seen.add(a)
                counts[s, a] = 1 + counts.get((s, a), 0)
                cum[y] = cum.get(y, F(0)) + F(1+a % 7, pay[s])
        for y, q in cum.items():
            assert q*min(pay.values()) <= pay[last[y]]
        paths += 1
    from math import comb
    checks = 0
    for s in sets:
        j = len(s)
        if j > END:
            continue
        for a in good[s]:
            free = K-j-len(marked[s, a])
            rate = F(comb(free, END-j), comb(K-j, END-j))
            expected = rate/(j*comb(K, j))
            assert F(counts.get((s, a), 0), paths) == expected
            checks += 1
    return (paths, kept, escaped, broken, checks)


if __name__ == "__main__":
    print("paths, persistent shares, prefix exclusions, unprotected failures, arrival laws")
    print([sum(v) for v in zip(*(test(seed) for seed in range(6)))])
