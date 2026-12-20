"""Exact checks for the bounded-payoff examples in dc-payoff.md."""

from fractions import Fraction as F
from itertools import product


def exclusion(n, labels):
    # labels maps each new report to its old label. Split uniformly.
    reveal = F(1, n - 1)
    A = [[reveal * (x == y) for y in range(n)] + [1 - reveal] for x in range(n)]
    B = [[F(x != i, (n - 1) * labels.count(i)) for i in labels] for x in range(n)]
    assert all(min(row) >= 0 and sum(row) == 1 for row in A + B)
    for bits in product(range(2), repeat=len(labels)):
        # Average the old exclusion rules over one copy per original report.
        choices = [[b for b, j in zip(bits, labels, strict=True) if j == i]
                   for i in range(n)]
        rules = []
        for event in product(*choices):
            size = sum(event)
            if size in (0, n):
                rules.append([F(size, n)] * (n + 1))
            else:
                rules.append([1 - b for b in event] + [F(size - 1, n - 2)])
        f = [sum(column) / F(len(rules)) for column in zip(*rules, strict=True)]
        assert min(f) >= 0 and max(f) <= 1
        for a, b in zip(A, B, strict=True):
            assert sum(p * q for p, q in zip(a, f, strict=True)) == sum(
                p * q for p, q in zip(b, bits, strict=True)
            )
    return A, B


def value(table, groups):
    # Prior gives each group equal mass. Reward avoiding the true group.
    actions = set(groups)
    prior = [F(1, len(actions) * groups.count(g)) for g in groups]
    return sum(max(sum(p * r * (a != g)
                       for p, r, g in zip(prior, column, groups, strict=True))
                   for a in actions) for column in zip(*table, strict=True))


def main():
    A, B = exclusion(4, range(4))
    assert value(B, range(4)) == 1 and value(A, range(4)) == F(5, 6)
    actions = range(3)
    count = 0
    for groups in product(actions, repeat=4):
        if len(set(groups)) < 3:
            continue
        count += 1
        assert value(B, groups) == F(8, 9) and value(A, groups) == F(7, 9)
        h = next(i for i in actions if groups.count(i) == 2)
        K = [[F(i != j, 2) for i in actions] for j in groups]
        K.append([F(i == h, 2) + F(1, 6) for i in actions])
        assert all(min(row) >= 0 and sum(row) == 1 for row in K)
        for a, b in zip(A, B, strict=True):
            target = [sum(p for p, g in zip(b, groups, strict=True) if g == i)
                      for i in actions]
            result = [sum(p * q for p, q in zip(a, column, strict=True))
                      for column in zip(*K, strict=True)]
            assert sum(abs(p - q) for p, q in zip(target, result, strict=True)) / 2 == F(1, 9)
    assert count == 36
    A, B = exclusion(3, [0, 1, 2, 2])
    assert value(B, range(3)) == 1 and value(A, range(3)) == F(5, 6)
    print("Both examples pass all events. Four-state gaps 1/6 and 1/9 "
          "(36 surjections). Split example gap 1/6.")


if __name__ == "__main__":
    main()
