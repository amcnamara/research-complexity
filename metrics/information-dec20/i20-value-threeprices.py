"""Exact primal and dual checks for three prices on the same experiment."""
from fractions import Fraction as F
from itertools import product

states = range(3)
pairs = list(product(states, repeat=2))


def row(d, *values):
    result = tuple(F(x, d) for x in values)
    assert min(result) >= 0 and sum(result) == 1
    return result


C = (row(3, 0, 0, 3), row(3, 0, 2, 1), row(3, 1, 1, 1))
A = (row(1, 1, 0), row(100, 99, 1), row(1, 1, 0))
probe = (row(100, 99, 1, 0), row(100, 99, 0, 1), row(100, 99, 1, 0))
r = F(178291, 359100)
eps = r-F(1, 10**6)
fraction = F(1, 10**5)


def point(a, b):
    return row(1, *(int((i, j) == (a, b)) for i, j in pairs))


ann = [[row(1791, 77, 0, 15, 0, 199, 291, 15, 291, 903), point(2, 1)],
       [point(1, 2), point(1, 1)]]
fixed = [[row(35550900, 0, 1664382, 297991, 0, 1930209, 5751800, 2157209, 5849218, 17900091),
          row(35550900, 0, 1962373, 0, 0, 7682009, 0, 0, 25906518, 0)],
         [point(1, 2), point(1, 1)]]
visible = [
    [row(35724645, 0, 0, 360855, 0, 3590909, 5773600, 2277282, 5605572, 18116427),
     row(360855, 0, 0, 3645, 0, 0, 94591, 0, 0, 262619),
     row(360855, 0, 3645, 0, 0, 94591, 0, 0, 262619, 0)],
    [point(2, 1), point(2, 2), point(2, 1)],
    [point(1, 2), point(1, 2), point(1, 1)]]


def tv(p, q):
    return sum(abs(a-b) for a, b in zip(p, q))/2


def pair_errors(channel, D, causal):
    if causal:
        for line in D:
            for a in states:
                assert len({sum(table[3*a:3*a+3]) for table in line}) == 1
    obs = range(len(D))
    for x, y in pairs:
        target = [C[x][a]*C[y][b] for a, b in pairs]
        out = [sum(channel[x][i]*channel[y][j]*D[i][j][t]
                   for i, j in product(obs, repeat=2)) for t in range(9)]
        assert sum(out) == 1
        yield tv(out, target)


def dual():
    events = [(0, 0, 99, {8}), (0, 1, 99, {7}), (1, 0, 101, {5}),
              (2, 1, 1, {1, 2, 3, 4, 7}), (2, 2, 99, {0, 1, 2, 3, 4, 6})]
    ideal = sum(w*C[x][t//3]*C[y][t%3] for x, y, w, event in events for t in event)
    coeff = [[[sum(w*A[x][i]*A[y][j] for x, y, w, event in events if t in event)
               for t in range(9)] for j in range(2)] for i in range(2)]
    cap = [max(sum(max(table[3*a:3*a+3]) for table in line) for a in states)
           for line in coeff]
    assert cap == [100, F(101, 100)]
    assert (ideal-sum(cap))/sum(w for _, _, w, _ in events) == r
    print("dual ideal, cap, radius", ideal, sum(cap), r)


def triples():
    triples = [(0, 0, 0), (1, 0, 1), (2, 1, 2)]
    def label(a, b):
        if (a, b) == (2, 2):
            return 0
        return 1 if (a, b) in ((1, 2), (2, 1)) else 2
    goal = sum(C[x][a]*C[y if a == 1 else z][b]
               for i, (x, y, z) in enumerate(triples)
               for a, b in pairs if label(a, b) == i)/3
    only_obs = sum(max(A[x][i]*A[y][j]*A[z][k] for x, y, z in triples)
                   for i, j, k in product(range(2), repeat=3))/3
    assert goal == F(23, 27) and only_obs <= F(1, 3)+F(1, 100)
    assert goal-eps-only_obs > F(1, 100)
    assert 2*fraction < F(2, 3*10**4)
    print("ideal and observation-only classifications", goal, only_obs)


if __name__ == "__main__":
    tests = [(A, ann, False), (A, fixed, True), (probe, visible, True)]
    errors = [max(pair_errors(*test)) for test in tests]
    print("worst TV", *errors)
    assert errors == [F(296, 597), r, F(18067309, 36450000)]
    assert errors[0] < eps and errors[2] < eps
    assert max(tv(c, row(3, 0, 1, 2)) for c in C) == F(1, 3)
    assert (1-fraction)*r+fraction/3 < eps
    dual()
    triples()
