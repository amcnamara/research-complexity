"""Fixed Boolean controls for positive.md. No instance input."""
from itertools import product
from math import prod

# The two rows of the matrix are in time order within each row.
SHAPES = {(0, 1, 0, 1): (1, 3), (1, 0, 1, 0): (0, 2),
          (0, 0, 1, 1): (0, 1), (1, 1, 0, 0): (2, 3)}


def rule(a, b, c, f):
    return (a | b) & (c | f)


def score(a, b, c, f, x, y):
    return a*b + c*f + x*(b+f-1) + y*(a+c-1)


def bits(t, word, shifts):
    return tuple(word[(t+s) % len(word)] for s in shifts)


def heights(word, i, d, e, changes=False):
    j, k, last = i+d, i+e, i+d+e
    leads = i, j, k, last
    span = i+last
    sums = [0, 0, 0]
    events = {}
    for t, now in enumerate(word):
        a, b, c, f = matrix = bits(t, word, leads)
        after, right, left, bottom, top = bits(t, word, (span,d,span-d,e,span-e))
        values = (sum(matrix)-2, 1-score(a,b,c,f,right,left),
                  score(a,c,b,f,bottom,top)-1)
        sums = [s+(now-after)*v for s, v in zip(sums, values)]
        if changes:
            assert now == rule(*matrix)
            if now != after:
                assert matrix in SHAPES
                events[t] = matrix
    assert sums == [0, 0, 0]
    if changes:
        assert events
        for t, matrix in events.items():
            u, v = (leads[c] for c in SHAPES[matrix])
            w = span-u-v
            new = 1-word[t]
            assert bits(t, word, (w, span+w)) == (new, new)

            def occurs(step):
                return events.get((t+step) % len(word)) == matrix

            assert occurs(u) or occurs(v)
            if occurs(u+v):
                assert occurs(u) and occurs(v)
            assert occurs(u*v) and occurs(prod(leads))
    return len(events)


def local():
    # For each change type, all possible bits on the next matrix.
    for shape, pair in SHAPES.items():
        m = rule(*shape)
        n = 1-m
        for after in product((0, 1), repeat=4):
            if rule(*after) == n:
                assert any(after[i] == n for i in pair)
            # The two entries at the far corner and its sibling.
            for i in pair:
                adjacent = i ^ (1 if m else 2)
                if after[i] == after[adjacent] == n:
                    assert rule(*after) == n


if __name__ == '__main__':
    local()
    trials = 0
    for length in range(1, 10):
        for word in product((0, 1), repeat=length):
            for params in ((2, 1, 1), (4, 1, 3), (3, 5, 1), (5, 2, 3)):
                heights(word, *params)
                trials += 1
    print('cyclic sum checks', trials)
    for params, text in [((4, 1, 3), '10001001'),
                         ((3, 5, 1), '01001100'),
                         ((5, 1, 9), '011100011000010')]:
        print('leads from', params, 'changes', heights(tuple(map(int, text)), *params,
                                                       changes=True))
