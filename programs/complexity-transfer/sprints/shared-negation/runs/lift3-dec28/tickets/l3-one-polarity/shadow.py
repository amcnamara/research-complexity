"""One-polarity comparisons on arbitrary finite lists, without assuming quotas."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

stats = Counter()


def pairings(bits):
    if not bits:
        yield ()
        return
    i, *tail = bits
    for j in tail:
        for rest in pairings([x for x in tail if x != j]):
            yield ((i, j),)+rest


def test(S, k, pairs):
    n = 1 << k
    h = len(pairs)//2
    I, J = pairs[:h], pairs[h:]
    low = {}
    errors = set()
    labels = {}
    upper = defaultdict(dict)
    chosen = {}
    for w in S:
        good = set()
        for i, j in pairs:
            # High binary place values are earlier positions.
            if w & i:
                predict = any((w ^ y) < 2*i and y & j and
                              (w & ~y & -(2*j)) == i for y in S)
                if predict and not w & j:
                    errors.add((w, i))
                if not predict and w & j:
                    good.add(i)
            elif not w & j and (i, j) in J:
                if any((w ^ y) < 2*j and y & j for y in S):
                    upper[w | i][i] = w
        for p, (i, _) in enumerate(I, 1):
            if i in good:
                assert (w ^ i) not in labels
                labels[w ^ i] = p
        for i, _ in J:
            if i in good:
                assert (w ^ i) not in low
                low[w ^ i] = w
        chosen[w] = good
    F = [labels.get(w, 0) for w in range(n)]
    for i, _ in J:
        for w in range(n):
            if not w & i:
                F[w] = max(F[w], F[w | i])
    assert all(F[y] == p for y, p in labels.items())
    cost = Counter()
    swaps = set()
    raw, mass = 0, 0
    for t, group in upper.items():
        mass += len(group)
        raw += len(group)*(len(group)-1)//2
        seen = set()
        for i in sorted(group, reverse=True):
            w = group[i]
            for p in seen:
                assert (w, p) in errors
                assert (w, p, i) not in swaps
                swaps.add((w, p, i))
            seen.add(i)
        u = min(group)
        w = group[u]
        for (p, _), (q, _) in product(I, J):
            if p not in chosen[w] or q not in chosen[w]:
                continue
            y, v = w ^ p, t ^ p
            z, x = y ^ q, v ^ q
            cost[(z, x) if F[y] >= F[x] else (x, v)] += 1
    assert mass**2 <= len(upper)*(mass+2*raw)
    assert raw == len(swaps) <= len(errors)*len(J)
    assert all(count <= 2*(F[x]-F[y])+1 for (x, y), count in cost.items())
    stats["lists and orders"] += 1
    stats["upper incidences"] += mass
    stats["distinct upper ends"] += len(upper)
    stats["forced swaps"] += raw
    stats["charges after choosing one representative"] += sum(cost.values())


if __name__ == "__main__":
    for pairs in pairings([8, 4, 2, 1]):
        for mask in range(1 << 16):
            test([w for w in range(16) if mask >> w & 1], 4, pairs)
    rng = Random(35211)
    for k in (6, 8, 10):
        pool = list(pairings([1 << j for j in reversed(range(k))]))
        for _ in range(45):
            for d in (0.07, 0.23, 0.57):
                test([w for w in range(1 << k) if rng.random() < d],
                     k, rng.choice(pool))
    for key, val in sorted(stats.items()):
        print(key, val)
