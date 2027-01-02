"""Exact integer checks for a scaled sequence of absolute values."""
from itertools import combinations, product
from random import Random


def check(depth, T):
    scale = 2**depth
    A = [T**i for i in reversed(range(depth))]
    paths = list(product((-1, 1), repeat=depth))
    vertices = {}
    tops = [[0, 0] for _ in A]
    for path in paths:
        z = [0]*(depth+1)
        for i in reversed(range(depth)):
            z[i] = path[i]*(A[i]+2*z[i+1])
            assert 0 < abs(z[i]) <= 2*A[i]
            idx = int(path[i] == 1)
            tops[i][idx] = max(tops[i][idx], abs(z[i]))
        vertices[path] = (z[0], -sum(z[1:]), z)
    assert len({(u, v) for u, v, _ in vertices.values()}) == 2**depth

    def eval_price(t, m):
        h, w = 0, t
        values = []
        for i, price in enumerate(A):
            val = abs(w)
            h += price*val
            values.append((val+w, val-w))
            w = 2*val-m
        return h, values

    data = {}
    winners = set()
    for t in range(-scale, scale+1):
        h, values = data[t] = eval_price(t, scale)
        best = []
        for path, (slope, intercept, z) in vertices.items():
            d = h-slope*t-intercept*scale
            total = sum(abs(z[i])*values[i][int(v == 1)] for i, v in enumerate(path))
            assert d == total >= 0
            if not d:
                best.append(path)
        assert len(best) == (1 if t % 2 or abs(t) == scale else 2)
        if t % 2:
            winners.add(best[0])
    assert winners == set(paths)

    def interpolate(samples):
        h, values = eval_price(sum(t*w for t, w in samples), scale*sum(w for _, w in samples))
        delta = sum(data[t][0]*w for t, w in samples)-h
        inc = sum(tops[i][j]*max(0, values[i][j]-sum(data[t][1][i][j]*w for t, w in samples))
                  for i in range(depth) for j in (0, 1))
        assert (T-4)*inc <= 16*delta
        return int(inc > 0)

    jumps = trials = 0
    for u, v in combinations(data, 2):
        jumps += interpolate(((u, 1), (v, 1)))
        trials += 1
    rng = Random(517)
    for _ in range(1000):
        samples = [(rng.randint(-scale, scale), rng.choice((1, 2, 10**30)))
                   for _ in range(7)]
        jumps += interpolate(samples)
        trials += 1
    return len(vertices), len(vertices)*len(data), trials, jumps


if __name__ == "__main__":
    for weight in (6, 32, 10**40):
        print("scale, vertices, columns, mixtures, strict increases", weight, *check(7, weight))
