"""Exact finite controls for the two level lists on balanced placements."""

from collections import Counter
from itertools import combinations, product


def edges(t):
    return frozenset(combinations(sorted(t), 2))


def check(s):
    m = 6
    labels = tuple(product(range(m), (-1, 1), range(s)))
    pairs = list(combinations(labels, 2))
    target = len(list(combinations(range(m), 2))) // 2
    nsign = 2 * s * s * target
    histogram = Counter({1: nsign, -1: nsign, 0: len(pairs) - 2 * nsign})
    prefix = (0, 1, 0, -1, -1, 0)
    assert max((histogram - Counter(prefix)).values()) * 3 <= 2 * (len(pairs) - 6)
    endpoints = []
    for bits in combinations(range(m), 3):
        for signs in product((-1, 1), repeat=3):
            endpoints.append((edges(bits), tuple(zip(bits, signs, (0, 0, 0)))))
    tight = [edges(t) for t in combinations(labels, 3)
             if any(i == j and a != b for (i, a, _), (j, b, _) in edges(t))]
    trials = Counter()
    for A, t in endpoints:
        e = edges(t)
        if s == 1:
            mates = {tuple(sorted(((i, a, k), (i, -a, k)))) for i, a, k in t}
            assert e.isdisjoint(mates)
            assert all(len(e & z) <= len(mates & z) for z in tight)
        for B, u in endpoints:
            if A == B:
                continue
            # Make half of each copy test use a different physical representative.
            f = edges((i, a, (s - 1) if u[0][1] == 1 else 0) for i, a, _ in u)
            trials[len(e & f)] += 1
            T = {}
            for triangle, others, need, value in ((e, B, 1, 1), (f, A, 2, -1)):
                for (i, a, _), (j, b, _) in sorted(triangle):
                    if (i, j) not in others and need:
                        T[i, j] = a * b * value
                        need -= 1
                assert need == 0
            for pair in combinations(range(m), 2):
                if pair not in A | B and len(T) < target:
                    T[pair] = 1
            D = {(x, y): x[1] * y[1] * T.get((x[0], y[0]), 0) for x, y in pairs}
            assert Counter(D.values()) == histogram
            at_e = sum(D[z] for z in e)
            at_f = sum(D[z] for z in f)
            assert (at_e, at_f, 2 * at_e + at_f) == (1, -2, 0)
            assert all(sum(D[z] for z in atom) == 0 for atom in tight)
            weights = Counter(2 * list(e) + list(f))
            offset = 0
            for weight in (3, 2, 1):
                block = [D[z] for z in weights if weights[z] == weight]
                end = offset + len(block)
                assert Counter(block) == Counter(prefix[offset:end])
                offset = end
            if offset == 5:
                assert prefix[5] == 0 and histogram[0] > sum(D[z] == 0 for z in weights)
    print(f"s={s}, tight={len(tight)}, ordered pairs by shared edges={dict(trials)}")


if __name__ == "__main__":
    check(1)
    check(2)
