"""Seat 4. Exact event-score certificates for two four-report experiments."""

from fractions import Fraction as F
from itertools import combinations

LABELS = frozenset(range(4))
EVENTS = tuple(frozenset(s) for n in range(5) for s in combinations(LABELS, n))
PAIRS = tuple(s for s in EVENTS if len(s) == 2)


def uniform(s):
    return {i: F(i in s, len(s)) for i in LABELS}


def blank():
    # Observation None means blank, otherwise the observation is the state.
    a = {i: {None: F(2, 3), i: F(1, 3)} for i in LABELS}
    tests = {i: LABELS - {i} for i in LABELS}
    b = {i: uniform(t) for i, t in tests.items()}
    rule = {None: uniform(LABELS), **b}

    def answer(y, s):
        if y is None:
            return F(len(s) - 1, 2) if 0 < len(s) < 4 else F(s == LABELS)
        return F(y not in s) if 0 < len(s) < 4 else F(s == LABELS)

    return a, b, tests, rule, answer


def pairs():
    # Observation is either a revealed pair or one excluded label.
    a = {t: {t: F(1, 2), **{j: F(1, 4) for j in LABELS - t}} for t in PAIRS}
    b = {t: uniform(t) for t in PAIRS}
    tests = {t: t for t in PAIRS}
    rule = {**b, **{j: uniform(LABELS - {j}) for j in LABELS}}

    def answer(y, s):
        if len(s) > 2:
            return 1 - answer(y, LABELS - s)
        if y in LABELS:
            return F(len(s) == 2 and y not in s)
        return F(len(y & s), 2 if len(s) == 2 else 1)

    return a, b, tests, rule, answer


def mass(row, event):
    return sum(row[i] for i in event)


def check(example):
    a, b, tests, rule, answer = example()
    assert a.keys() == b.keys() == tests.keys()
    assert rule.keys() == set().union(*a.values())
    for row in (*a.values(), *b.values(), *rule.values()):
        assert all(isinstance(p, F) and p >= 0 for p in row.values())
        assert sum(row.values()) == 1
    assert all(row.keys() == LABELS for row in (*b.values(), *rule.values()))

    for s in EVENTS:
        f = {y: answer(y, s) for y in rule}
        assert all(0 <= p <= 1 for p in f.values())
        for x, row in a.items():
            assert sum(p * f[y] for y, p in row.items()) == mass(b[x], s)

    # Uniform average over states, one designated event per state.
    target = sum(mass(b[x], tests[x]) for x in a) / len(a)
    best = F(0)
    for y, kernel in rule.items():
        scores = {
            i: sum((a[x].get(y, F(0)) for x in a if i in tests[x]), F(0)) / len(a)
            for i in LABELS
        }
        cap = max(scores.values())
        assert sum(kernel[i] * scores[i] for i in LABELS) == cap
        best += cap
    assert target == 1 and best == F(5, 6)

    for x, row in a.items():
        out = {i: sum(p * rule[y][i] for y, p in row.items()) for i in LABELS}
        tv = sum(abs(out[i] - b[x][i]) for i in LABELS) / 2
        worst = max(abs(mass(out, s) - mass(b[x], s)) for s in EVENTS)
        assert tv == worst == target - best == F(1, 6)
    print(example.__name__, len(a) * len(EVENTS), "binary checks,",
          len(rule) * len(LABELS), "report scores, optimal TV", target - best)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check(blank)
    check(pairs)
