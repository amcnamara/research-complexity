"""Exact enumeration of the permutation normal, ties and extrapolation tests."""
from itertools import combinations, permutations, product
from math import factorial


def lift(word):
    return word + tuple(a*b for a, b in combinations(word, 2))


def normal(orders):
    t, m = len(orders), len(orders[0])
    penalty = 1 + m*m
    pairs = []
    for i, j in combinations(range(t+m), 2):
        if j < t:
            pairs.append(-2*penalty)
        elif i < t:
            pairs.append(-1-2*orders[i].index(j-t))
        else:
            pairs.append(2)
    return (penalty,)*t + (1,)*m + tuple(pairs)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def replay(t, m):
    P = m*m+1
    vertices = [lift(v) for v in product((0, 1), repeat=t+m)]
    seen = set()
    tests = 0
    for orders in product(permutations(range(m)), repeat=t):
        w = normal(orders)
        ties = set()
        for v in vertices:
            y, x = v[:t], v[t:t+m]
            expect = sum(y) == 1 and set(orders[y.index(1)][:sum(x)]) == {
                j for j in range(m) if x[j]}
            score = dot(w, v)
            assert score <= P and (score == P) == expect
            if expect:
                ties.add(v)
            tests += 1
        assert len(ties) == t*(m+1)
        assert frozenset(ties) not in seen
        seen.add(frozenset(ties))
    assert len(seen) == factorial(m)**t
    return tests, len(seen)


def extrapolate():
    row = tuple(permutations(range(3)))
    tests = 0
    for a, b in permutations(product(row, repeat=2), 2):
        u, v = normal(a), normal(b)
        i = next(i for i in range(2) if a[i] != b[i])
        j = next(j for j in range(3) if a[i][j] != b[i][j])
        x = lift(tuple(int(h == i) for h in range(2)) +
                 tuple(int(h in a[i][:j+1]) for h in range(3)))
        assert dot(u, x) == 10 and dot(v, x) <= 8
        for k in (1, 13, 2**200):
            z = [(k+1)*a0-b0 for a0, b0 in zip(u, v)]
            assert dot(z, x) >= 10*k + 2
            tests += 1
    return tests


if __name__ == '__main__':
    for t, m in ((2, 3), (3, 3), (2, 4), (2, 5)):
        print(t, m, 'score checks and faces', replay(t, m))
    print('ordered extrapolations', extrapolate())
