"""Direct checks of proposed decompositions for the unit-boundary witness."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations


def coordinates(labels):
    return [(i,) for i in sorted(labels)] + list(combinations(sorted(labels), 2))


def word(on):
    return Counter({c: 1 for c in coordinates(on)})


def check(t, m, outcomes):
    S, P = set(range(t)), set(range(t, t + m))
    a, b = 0, 1
    coords = coordinates(S | P)
    E = {i: word({i}) for i in S}
    L = {i: word({i} | P) for i in S}
    only = word(P)
    both = word({a, b})
    false = both + only
    base = [(3, E[i]) for i in S] + [(1, L[i]) for i in S] + [(1, false)]

    def mass(mix, c):
        return sum(w * z[c] for w, z in mix)

    def clique(z, A):
        return sum(z[i,] for i in A) - sum(z[e] for e in combinations(sorted(A), 2))

    def check_branch(z, R):
        assert all(0 <= z[c] <= 1 for c in coords)
        count = sum(z[i,] for i in R)
        assert int(count) == count
        assert clique(z, R) == count - F(count * (count - 1), 2)
        if count == 1:
            assert all(z[i,] in (0, 1) for i in R)
            for i, j in combinations(range(t + m), 2):
                if (i in R) != (j in R):
                    assert z[i, j] == z[i,] * z[j,]
                elif i not in R:
                    assert z[i, j] <= min(z[i,], z[j,])

    for p in P:
        assert sum(w * clique(z, S | {p}) for w, z in base) == 4 * t + 2
    for size in range(1, t + m - 1):
        for selected in combinations(range(t + m), size):
            R = set(selected)
            A, J = R & S, R & P
            h = len(J)
            if A == S and h == 1:
                outcomes["excluded"] += 1
                continue
            # The unchanged part of the mixture consists of true words.
            before = [(1, false)]
            if R == S:
                after = before
                kind = "own"
            elif not A:
                before += [(1, E[a]), (1, E[b])]
                after = [(1, only), (1, both), (1, E[a] + E[b])]
                kind = "payload"
            elif not J:
                o = min(S - A)
                before += [(1, E[o])]
                after = [(1, both), (1, E[o] + only)]
                kind = "selectors"
            elif A != S:
                i, o = min(A), min(S - A)
                before += [(1, E[o]), (1, L[i])]
                after = [(1, both), (1, only), (1, L[i] + E[o])]
                kind = "mixed"
            elif h == 2:
                before += [(1, L[a]), (3, E[a])]
                after = [(5, Counter({c: F(mass(before, c), 5) for c in coords}))]
                kind = "add two"
            else:
                assert h >= 3
                scale = 1 + F(4, h - 1)
                before += [(1, L[a]), (scale - 1, E[a])]
                low = Counter({c: F(h - 2, h) for c in coordinates(J)})
                low[a,] = 1
                for c in coords:
                    if not set(c) <= R:
                        low[c] = mass(before, c) / (scale + 1)
                high = Counter({c: (mass(before, c) - low[c]) / scale for c in coords})
                after = [(1, low), (scale, high)]
                kind = "add many"
            assert sum(w for w, _ in before) == sum(w for w, _ in after)
            for w, z in before:
                assert any(z is entry and w <= limit for limit, entry in base)
            for w, z in after:
                assert w > 0
                check_branch(z, R)
            assert all(mass(before, c) == mass(after, c) for c in coords)
            outcomes[kind] += 1


if __name__ == "__main__":
    counts = Counter()
    for n in range(4, 10):
        for selectors in range(2, n - 1):
            check(selectors, n - selectors, counts)
    print(sum(counts.values()), dict(counts))
