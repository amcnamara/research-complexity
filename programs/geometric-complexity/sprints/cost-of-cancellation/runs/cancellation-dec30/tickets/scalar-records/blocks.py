"""Check the displayed quadratic prices for small overlapping orders."""
from itertools import combinations, permutations, product
from math import factorial, prod


def test(sizes):
    q, N = len(sizes), sum(sizes)
    starts = [sum(sizes[:r]) for r in range(q)]
    groups = [range(a, a + b) for a, b in zip(starts, sizes)]
    tail = [range(g.stop, N) for g in groups]
    z = range(N, N + q)
    n = N + q
    copies = []
    for size in sizes:
        copies.append(range(n, n + size.bit_length()))
        n += size.bit_length()

    def penalty(x):
        errors = (sum(x[i] for i in z) - 1) ** 2
        for r, group in enumerate(groups):
            mode = x[z[r]]
            count = sum(x[j] << k for k, j in enumerate(copies[r]))
            earlier = sum(x[:group.start])
            errors += (sum(x[j] for j in group) - mode - count) ** 2
            errors += mode * (count + earlier)
        return errors

    samples = [(x, penalty(x)) for x in product(range(2), repeat=n)]
    feasible = [x for x, cost in samples if not cost]
    assert len(feasible) == sum(len(g) * 2**len(t) for g, t in zip(groups, tail))
    seen = set()
    for orders in product(*(permutations(tail[r]) for r, g in enumerate(groups) for _ in g)):
        def key(i, j):
            return (min(i, j), max(i, j))

        w = {(i, j): 1 for g in groups for i, j in combinations(g, 2)}
        B = {}
        for r in reversed(range(q)):
            B[r] = 1 + sum(w[i, j] for i, j in combinations(tail[r], 2))
            for i in groups[r]:
                for k, j in enumerate(orders[i]):
                    w[i, j] = B[r] - sum(w[key(a, j)] for a in orders[i][:k])
        assert len(w) == N * (N - 1) // 2 and min(w.values()) >= 1
        M = 1 + sum(w.values())
        winners = set()
        for x, cost in samples:
            score = sum(a * x[i] * x[j] for (i, j), a in w.items())
            score -= sum(B[r] * x[z[r]] * sum(x[j] for j in tail[r]) for r in range(q))
            score -= M * cost
            assert score <= 0
            if score == 0:
                assert not cost
                winners.add(x)
        assert len(winners) == sum(1 + len(o) for o in orders)
        for r, group in enumerate(groups):
            for i in group:
                recovered = {tuple(j for j in tail[r] if x[j]) for x in winners
                             if x[z[r]] and x[i]}
                assert recovered == {tuple(sorted(orders[i][:k]))
                                     for k in range(len(orders[i]) + 1)}
        assert frozenset(winners) not in seen
        seen.add(frozenset(winners))
    assert len(seen) == prod(factorial(len(t))**len(g) for g, t in zip(groups, tail))
    print(sizes, "bits", n, "feasible", len(feasible), "faces", len(seen),
          "evaluations", len(samples) * len(seen))


if __name__ == "__main__":
    for widths in ((1, 1, 2), (2, 1, 1), (2, 2, 1), (1, 1, 1, 1)):
        test(widths)
