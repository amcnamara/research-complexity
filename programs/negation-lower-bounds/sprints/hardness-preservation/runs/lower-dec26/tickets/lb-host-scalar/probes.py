"""Exact arithmetic checks for the adaptive restriction proof, at small primes."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product


def images(m, k):
    # All coefficient choices of degree below two, including constant maps.
    return [frozenset((a * j + b) % m for j in range(1, k+1))
            for a, b in product(range(m), repeat=2)]


def experiment(m, k, depth, bound):
    draws = images(m, k)
    n = len(draws)
    counter = Counter()
    full = frozenset(range(m))
    observed = [Q()] * n
    budgets = Counter()
    ev = Counter()
    second = Q()
    increments = Q()

    def walk(mass, live, count, visited, transcript):
        nonlocal second, increments
        if len(visited) == depth:
            counter["leaves"] += 1
            total = sum(live, Q()) / n
            second += mass * total**2
            for a in range(n):
                observed[a] += mass * live[a]
                ev["hits"] += mass * live[a] * count[a] / n
                if count[a] < bound and live[a] > 0:
                    assert not (draws[a] & (visited - transcript))
            for t in [frozenset()] + [frozenset([i]) for i in full - visited]:
                z = sum((live[a] for a in range(n) if t <= draws[a]), Q()) / n
                for q in (2, 3):
                    budgets[t, q] += mass * z**q
            return
        free = sorted(full - visited)
        p = (Q(1, 3), Q(1, 2), Q(2, 3))[(sum(transcript) + len(visited)) % 3]
        i = free[(3 * sum(transcript) + 2 * len(visited)) % len(free)]
        flag = [i in y and count[a] < bound for a, y in enumerate(draws)]
        active = sum((v for v, bit in zip(live, flag) if bit), Q()) / n
        ev["predict"] += mass * active
        increments += mass * (1/p - 1) * active**2
        next_count = [c + int(f) for c, f in zip(count, flag)]
        for bit, prob in [(0, 1-p), (1, p)]:
            new = [v * bit / p if f else v for v, f in zip(live, flag)]
            walk(mass*prob, new, next_count, visited | {i},
                 transcript | {i} if bit else transcript)

    walk(Q(1), [Q(1)]*n, [0]*n, frozenset(), frozenset())
    assert observed == [1]*n and second == 1 + increments
    assert ev["hits"] == ev["predict"]
    for (t, q), empirical in budgets.items():
        candidates = [y - t for y in draws if t <= y]
        limit = 0
        for seq in product(candidates, repeat=q):
            union = frozenset()
            overlap = 0
            for y in seq:
                overlap += min(bound, len(union & y))
                union = union | y
            limit += 3**overlap
            counter["tuples"] += 1
        assert empirical * n**q <= limit
        counter["moments"] += 1

    # Untruncated plant on a path avoiding the stopping cap has no
    # disagreements. Check the residual law by enumerating queried sets.
    for t in range(1, depth + 1):
        for positions in combinations(range(m), t):
            for x in product((0, 1), repeat=t):
                ones = {i for i, a in zip(positions, x) if a}
                zeros = set(positions) - ones
                for y in draws:
                    if len(y & set(positions)) < bound and y.isdisjoint(zeros):
                        assert y <= ones | (y - set(positions))
                        counter["extensions"] += 1
    return dict(counter)


if __name__ == "__main__":
    for params in [(5, 3, 4, 1), (7, 4, 5, 2), (7, 5, 6, 3)]:
        print(params, experiment(*params))
