"""Exhaustive refresh tests for sign equality with off-support fields."""
from fractions import Fraction as F
from itertools import product
import math

letters = ((1, 1), (-1, -1), (1, -1), (-1, 1))
v = (F(-1, 2), F(-1, 2), F(1, 2), F(1, 2))
n = 3
old = list(product(range(2), repeat=n))
full = list(product(range(4), repeat=n))
weights = (7, 11, 13, 3, 20, 17, 8, 21)
u = dict(zip(old, (F(w, sum(weights)) for w in weights)))
edges = {(0, 1): (3, -2, 5, -1), (0, 2): (-5, 1, 0, 4), (1, 2): (4, -5, 2, 3)}


def marginal(law, i):
    return tuple(sum((p for x, p in law.items() if x[i] == a), F(0))
                 for a in range(4))


def entropy(prob):
    return -math.fsum(float(p)*math.log(float(p)) for p in prob if p)


def mean(p):
    return tuple(sum(m*letter[a] for letter, m in zip(letters, p)) for a in (0, 1))


def edge(x, y, mat):
    return sum(mat[2*i+j]*x[i]*y[j] for i, j in product(range(2), repeat=2))


def field(x):
    return sum((1 << (400+i))*(letters[a][0]-letters[a][1])
               + (i+2)*letters[a][1] for i, a in enumerate(x))


def test(mask, t):
    p = [marginal(u, i) for i in range(n)]
    r = [[a+b/4 for a, b in zip(p[i], v)] for i in range(n)]
    out = {}
    for y in full:
        prob = F(0)
        for x, mass in u.items():
            for i in range(n):
                ti = t*mask[i]
                mass *= (1-ti)*(y[i] == x[i])+ti*r[i][y[i]]
            prob += mass
        out[y] = prob
    assert sum(out.values()) == 1
    after = [marginal(out, i) for i in range(n)]
    assert list(map(mean, p)) == list(map(mean, after))
    assert sum(a*field(x) for x, a in u.items()) == sum(a*field(x) for x, a in out.items())
    total = entropy(out.values()) - entropy(u.values())
    gain = sum(entropy(after[i])-entropy(p[i]) for i in range(n))
    assert total >= gain-1e-13 and gain >= 0
    price = actual = F(0)
    for (i, j), matrix in edges.items():
        baseline = edge(mean(p[i]), mean(p[j]), matrix)
        def centered(law):
            return sum(a*edge(letters[x[i]], letters[x[j]], matrix)
                       for x, a in law.items())-baseline
        a, b = centered(u), centered(out)
        assert b == (1-t*mask[i])*(1-t*mask[j])*a
        actual += b-a
        price += 2*t*abs(a)
    assert abs(actual) <= price


if __name__ == "__main__":
    count = 0
    for active, step in product(product((0, 1), repeat=n), (2, 5, 12, 30)):
        test(active, F(1, 2**step))
        count += 1
    print(count, "laws", count*len(full)*len(old), "transitions",
          count*len(edges), "centered edge checks")
