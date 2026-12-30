"""Exact finite checks for mixed readings. All averages use the whole cube."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def cube(m):
    return list(product((-1, 1), repeat=m))


def dot(a, b):
    return sum(u * v for u, v in zip(a, b))


def mixed(x, y):
    return tuple(a * b for a in x for b in y)


def covariance():
    # For support size s on the m=3 cube the operator norm of
    # sum xx' restricted to the support is at most min(3s,8).
    words = cube(3)
    parts = [[x for j, x in enumerate(words) if mask >> j & 1]
             for mask in range(256)]
    rng = Random(184502)
    count = 0
    nonzero = 0
    for a, b in product(parts, repeat=2):
        first = [0] * 9
        energy = 0
        for x, y in product(a, b):
            f = rng.randrange(-3, 4)
            energy += f*f
            for j, v in enumerate(mixed(x, y)):
                first[j] += v*f
        assert dot(first, first) <= min(8, 3*len(a))*min(8, 3*len(b))*energy
        count += 1
        nonzero += int(energy > 0)
    return count, nonzero


def sharp(m, k):
    assert m % k == 0
    words = cube(m)
    size, d = len(words), m*m
    groups = [range(i, i+k) for i in range(0, m, k)]
    total = [[0] * d for _ in range(d)]
    cost = Q(0)
    projections = 0
    slots = 0
    for left, right in product(groups, repeat=2):
        for a, b in product(cube(k), repeat=2):
            u = [x for x in words if tuple(x[i] for i in left) == a]
            v = [y for y in words if tuple(y[i] for i in right) == b]
            assert len(u) == len(v) == size // (2**k)
            for support, group, pattern in [(u, left, a), (v, right, b)]:
                for i, j in product(range(m), repeat=2):
                    value = (pattern[group.index(i)] * pattern[group.index(j)]
                             if i in group and j in group else int(i == j))
                    assert sum(x[i]*x[j] for x in support) == value*len(support)
                    projections += 1
            # Read four times the coefficient vector and the unnormalized
            # mixed moments, leaving integer arithmetic in the matrix.
            direction = [0] * d
            for i, j in product(range(k), repeat=2):
                direction[left[i]*m+right[j]] = a[i]*b[j]
            moment = [0] * d
            for x, y in product(u, v):
                for j, s in enumerate(mixed(x, y)):
                    moment[j] += s
            assert moment == [s*len(u)*len(v) for s in direction]
            assert dot(direction, direction) == k*k
            for i, z in enumerate(direction):
                if z:
                    for j, w in enumerate(moment):
                        total[i][j] += z*w
            cost += Q(k, 4*2**k)
            slots += 1
    assert slots == d*4**k//(k*k)
    assert all(total[i][j] == size*size*int(i == j)
               for i, j in product(range(d), repeat=2))
    assert cost*Q(k, 2**k) == Q(d, 4)
    return slots, projections, d*d


def sensors():
    # All choices of left or right and of the fixed word, for each of
    # three labels. The empirical count has the asserted binomial law.
    from math import comb
    m, p = 2, 3
    tests = list(product(range(2), cube(m)))
    count = 0
    for a, b in product(cube(m), repeat=2):
        histogram = [0] * (p+1)
        for choices in product(tests, repeat=p):
            hits = sum(word == (a, b)[side] for side, word in choices)
            histogram[hits] += 1
            count += 1
        assert histogram == [comb(p, j)*2**j*6**(p-j) for j in range(p+1)]
    return count


if __name__ == "__main__":
    print("projected support pairs and nonzero arrays", covariance())
    checks = [sharp(m, k) for m in range(1, 7)
              for k in range(1, m+1) if m % k == 0]
    print("block choices, slots, covariances, matrix entries",
          len(checks), *(sum(t) for t in zip(*checks)))
    print("slot and three-label price pairs", sensors())
