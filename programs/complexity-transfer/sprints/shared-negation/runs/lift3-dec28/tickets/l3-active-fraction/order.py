"""All small promised subsets and signs on the triangular count domain."""
from itertools import product


def dominated(x, y):
    return x[0] <= y[0] and x[1] <= y[1]


def packing(family):
    cuts = []
    for x, y in sorted(family, key=lambda t: t[1]):
        assert x < y
        if not cuts or cuts[-1] <= x:
            cuts.append(y)
    assert all(any(x < t <= y for t in cuts) for x, y in family)
    return cuts


def trial(size):
    grid = [(a, b) for a in range(size + 1) for b in range(a + 1)]
    count = valid = recovered = 0
    for labels in product((-1, 0, 1), repeat=len(grid)):
        count += 1
        pos = [p for p, y in zip(grid, labels) if y == 1]
        neg = [p for p, y in zip(grid, labels) if y == 0]
        length = {}
        for p, label in zip(grid, labels):
            lower = max((length[t] for t in length if dominated(t, p)), default=0)
            length[p] = lower + int(label != -1 and lower % 2 != label)
        assert all(length[p] % 2 == y for p, y in zip(grid, labels) if y >= 0)
        end = max(length.values())
        q, terminal = end // 2, (end + 1) // 2
        conflicts = {(x[1], y[1]) for x in pos for y in neg if x[0] <= y[0]}
        if all(i < j for i, j in conflicts):
            valid += 1
            assert len(packing(conflicts)) == q
            assert len(packing(conflicts | {(x[1], size + 1) for x in pos})) == terminal
        for scale in (1, 2, 3, 8):
            cost = [0]
            for _ in range(terminal):
                cost.append(cost[-1] + 1 + cost[-1] // scale)
            # Independently greedily minimize each ordered bank coordinate.
            outputs = {}
            for x, label in zip(grid, labels):
                inherited = [outputs[t] for t in outputs if dominated(t, x)]
                a = max((v[0] for v in inherited), default=0)
                b = max((v[1] for v in inherited), default=0)
                if label == 1:
                    a = max(a, b + 1 + b // scale)
                if label == 0:
                    b = a
                outputs[x] = a, b
                rank = length[x]
                assert (a, b) == (cost[(rank + 1) // 2], cost[rank // 2])
            assert max(v[0] for v in outputs.values()) == cost[-1]
            recovered += 1
    return count, valid, recovered


if __name__ == "__main__":
    print("all, interval-compatible, bank checks", [sum(x) for x in zip(*(trial(t) for t in range(4)))])
