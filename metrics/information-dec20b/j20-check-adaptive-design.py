"""Dyadic adaptive tree with 16-dimensional union and path dimension five."""
from itertools import product
from math import sqrt, prod, isclose
from cmath import exp

k, M, theta, lam = 16, 500, .001, .8


def projection(i, partition):
    block = next(b for b in partition if i in b)
    return [int(x in block)/len(block) for x in range(k)]


def measure(h, partition):
    s = [M*(1/(x-1)-1/(2-x)) for x in h]
    d = [M*((x-1)**-2+(2-x)**-2) for x in h]
    return sqrt(sum((sum(s[x] for x in b)**2 + sum(d[x] for x in b))/len(b)
                    for b in partition))


def moves(prefix):
    group = tuple(range(k))
    partition = [group]
    rows = []
    yield [], partition, rows
    for answer in prefix:
        left, right = group[:len(group)//2], group[len(group)//2:]
        new = [b for b in partition if b != group] + [left, right]
        yield partition, new, rows
        rows.append([.5+(2*answer-1)*((x in left)-(x in right))/6 for x in range(k)])
        group, partition = (left, right)[answer], new


def prob(rows, h):
    return prod(sum(w*t for w, t in zip(row, h))/sum(h) for row in rows)


def ratio(h, v, z):
    return prod(((1-z*w/(x-1))*(1+z*w/(2-x)))**M for x, w in zip(h, v))


def run():
    count = [0, 0, 0]
    circles = 0
    for prefix in product(range(2), repeat=4):
        for i, B, sign in product(range(k), [1e-6, 3e-6, 6e-6], [-2, 2]):
            h = [1.5+((j*5+i)%7-3)*.001 for j in range(k)]
            delta = (sign-.5)*B
            for p, q, rows in moves(prefix):
                newt = sqrt(projection(i, q)[i])
                stop = 1 if newt >= lam else 2 if B*newt*measure(h, q) > theta/4 else 0
                if stop:
                    v = projection(i, p) if p else [0.]*k
                    hp = [x+delta*w for x, w in zip(h, v)]
                    assert all(1 < x < 2 for x in hp)
                    assert .5 <= ratio(h, v, -delta) <= 2
                    a, b = [x+B/2 for x in h], [x+B/2 for x in hp]
                    a[i] += delta
                    assert isclose(prob(rows, a), prob(rows, b), rel_tol=1e-13)
                    assert .25 <= measure(hp, q)/measure(h, q) <= 4
                    if stop == 2:
                        assert B*newt*measure(hp, q) > theta/16
                    count[stop] += 1
                    break
            else:
                count[0] += 1
                v = projection(i, q)
                hp = [x+delta*w for x, w in zip(h, v)]
                scale = sqrt(v[i])*measure(hp, q)
                assert B*scale <= theta
                for j in range(8):
                    assert abs(ratio(hp, v, exp(1j*j*.7853981633974483)/(4*scale))) <= 2
                    circles += 1
    assert min(count) > 0
    print("no exit, leverage, score:", count, "circle probes:", circles)


run()
