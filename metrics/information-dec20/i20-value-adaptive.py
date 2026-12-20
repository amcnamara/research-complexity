"""Rational transcript radii and class events for causal continuation tests."""
from fractions import Fraction as F
from itertools import product

letters = range(3)
pairs = list(product(letters, repeat=2))
C = [[F(i, 3) for i in row] for row in [(0, 0, 3), (0, 2, 1), (1, 1, 1)]]
fixed = [F(i, 18) for i in (0, 0, 1, 0, 1, 3, 1, 3, 9)]
adaptive = [F(i, 27) for i in (0, 0, 0, 0, 1, 4, 3, 6, 13)]


def target(c, x, states):
    law = [c[x][a]*c[states[a]][b] for a, b in pairs]
    assert sum(law) == 1
    return law


def tv(p, q):
    return sum(abs(u-v) for u, v in zip(p, q))/2


def check_rows(c):
    fixed_rows = [target(c, x, [y]*3) for x, y in pairs]
    trees = [target(c, x, s) for x in letters for s in product(letters, repeat=3)]
    return (max(tv(fixed, p) for p in fixed_rows),
            max(tv(adaptive, p) for p in trees),
            max(tv(fixed, p) for p in trees))


def classify(c):
    # Second site for first letter 1, otherwise third.
    inputs = [(0, 0, 0), (1, 0, 1), (2, 1, 2)]
    def label(a, b):
        if (a, b) == (2, 2):
            return 0
        return 1 if (a, b) in ((1, 2), (2, 1)) else 2
    success = []
    for i, (x, y, z) in enumerate(inputs):
        law = target(c, x, (z, y, z))
        success.append(sum(p for pair, p in zip(pairs, law) if label(*pair) == i))
    return success


def binary():
    obs = [(1, 0), (F(2, 3), F(1, 3))]
    goal = [(F(1, 3), F(2, 3)), (0, 1)]
    rows = [[F(v, 135) for v in r] for r in
            [(0, 19, 30, 86), (0, 19, 0, 116), (0, 0, 0, 135), (0, 0, 0, 135)]]
    assert all(sum(r) == 1 for r in rows)
    assert all(sum(rows[2*i][:2]) == sum(rows[2*i+1][:2]) for i in range(2))
    worst = [F(), F()]
    for x, y, z in product(range(2), repeat=3):
        w = (y, z)
        answers, truth = [], []
        for a, b in product(range(2), repeat=2):
            answers.append(sum(obs[x][i]*obs[w[a]][j]*rows[2*i+j][2*a+b]
                               for i, j in product(range(2), repeat=2)))
            truth.append(goal[x][a]*goal[w[a]][b])
        assert sum(answers) == sum(truth) == 1
        worst[y != z] = max(worst[y != z], tv(answers, truth))
    assert worst == [F(26, 135)]*2
    print("binary fixed and varying", *worst)


if __name__ == "__main__":
    assert sum(fixed) == sum(adaptive) == 1
    costs = check_rows(C)
    print("9 fixed and 81 tree rows, two optimal errors and fixed centre on trees", *costs)
    assert costs[:2] == (F(1, 2), F(14, 27))
    assert classify(C) == [1, F(8, 9), F(2, 3)]
    eta = F(1, 1000)
    full = [[(1-eta)*v+eta/3 for v in row] for row in C]
    low = sum(classify(full))/3-F(1, 3)
    high = check_rows(full)[0]
    assert low > high
    print("positive-row fixed upper and adaptive lower", high, low)
    binary()
