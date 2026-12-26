"""Exact two-dimensional tests of the changing targets in vectors.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from random import Random

ZERO = (0, 0)
HALF = Q(1, 2)
counts = Counter()


def sumvec(values):
    a, b = 0, 0
    for c, d in values:
        a += c
        b += d
    return a, b


def scale(c, v):
    return (c * v[0], c * v[1])


def le(x, y):
    return x[0] <= y[0] and x[1] <= y[1]


def det(x, y):
    return x[0] * y[1] - y[0] * x[1]


def basis(w, indices):
    score = lambda p: abs(det(w[p[0]], w[p[1]]))
    top = max(combinations(indices, 2), key=score, default=None)
    if top and score(top):
        return top
    i = max(indices, key=lambda z: sum(w[z]), default=None)
    return (i,) if i is not None and sum(w[i]) else ()


def expand(w, B, x):
    if len(B) == 2:
        a, b = (w[i] for i in B)
        c = Q(det(x, b), det(a, b)), Q(det(a, x), det(a, b))
    elif B:
        c = (Q(sum(x), sum(w[B[0]])),)
    else:
        c = ()
    assert sumvec(scale(t, w[j]) for j, t in zip(B, c)) == x
    assert all(abs(t) <= 1 for t in c)
    return dict(zip(B, c))


def reduce_assignment(w, coeff):
    old = sumvec(scale(a, w[i]) for i, a in coeff.items())
    while True:
        free = [i for i, a in coeff.items() if 0 < a < 1]
        if len(free) <= 2:
            break
        B = basis(w, free)
        j = next(i for i in free if i not in B)
        direction = expand(w, B, w[j])
        direction[j] = -1
        step = min(((1 if d > 0 else 0) - coeff[i]) / d
                   for i, d in direction.items() if d)
        for i, d in direction.items():
            coeff[i] += step * d
        counts["dependencies"] += 1
    assert old == sumvec(scale(a, w[i]) for i, a in coeff.items())
    assert all(0 <= a <= 1 for a in coeff.values())
    return {i for i, a in coeff.items() if a == 1}, {i: coeff[i] for i in free}


def trial(seed, mode):
    rng = Random(321 + seed)
    m, steps = 8, 5
    number = 2 * m + 7 * steps
    w = []
    for i in range(2 * number + m):
        a, b = rng.randint(1, 99), rng.randint(1, 99)
        if mode == 1:
            a *= 2 ** (i % 83)
            b *= 3 ** ((3 * i) % 53)
        if mode == 2 or mode == 3 and i >= 19:
            b = 5 * a
        if mode == 4:
            a, b = ((0, 0) if i >= 24 else (1, i % 2))
        w.append((a, b))

    available = set(range(len(w)))
    stack = []
    for _ in range(number):
        B = basis(w, sorted(available))
        available.difference_update(B)
        stack.append(B)
        counts[f"rank {len(B)}"] += 1
    data = rng.sample(sorted(available), m)
    selected = set(data[:3])
    on, pending = set(), {}
    target = ZERO
    for stage in range(steps + 1):
        old = target
        past = set(selected)
        if stage:
            if rng.randrange(4):
                selected.add(data[stage + 2])
            whole = stack.pop()
            on.update(whole)
            on.update(pending)
            target = sumvec([old, sumvec(w[j] for j in whole)])
            diff = [(1 - p, w[i]) for i, p in pending.items()]
            diff.extend((Q(1), w[i]) for i in selected - past)
            for j in past:
                assert le(old, sumvec(w[i] for i in (on | selected) - {j}))
                counts["deletion checks"] += 1
            counts["advances"] += 1
        else:
            diff = [(Q(1), w[i]) for i in selected]

        coeff = {}
        for p in range(3 if stage else m):
            a, x = diff[p] if p < len(diff) else (Q(0), ZERO)
            for _ in range(2):
                B = stack.pop()
                target = sumvec([target, scale(HALF, sumvec(w[i] for i in B))])
                for j, c in expand(w, B, x).items():
                    assert j not in coeff and j not in on
                    coeff[j] = HALF * (1 - a * c)
        add, pending = reduce_assignment(w, coeff)
        on.update(add)
        actual = sumvec(w[i] for i in on | selected)
        assert le(old, actual) and le(actual, target)
        assert sumvec([actual, sumvec(scale(p, w[i]) for i, p in pending.items())]) == target
        counts["targets"] += 1
    assert not stack


if __name__ == "__main__":
    for mode in range(5):
        for seed in range(25):
            trial(seed, mode)
    print(dict(counts))
