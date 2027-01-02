"""Check row and signed-contrast conditions across long chains of bins."""
from fractions import Fraction as F
from itertools import product


def classify(rows, future, L=4):
    # Two coordinates here, each row is a factor vector.
    def pair(v, w):
        return sum(a*b for a, b in zip(v, w))

    def changes(d):
        return [sum(s*v for s, v in zip(d, col)) for col in zip(*rows)]

    same = row = contrast = conflict = 0
    for d in product((-1, 0, 1), repeat=len(rows)):
        direction = changes(d)
        y = [pair(direction, v) for v in future]
        if not any(y):
            same += 1
        elif any(s and L*abs(pair(u, direction)) >
                 pair(u, u)+L*sum(pair(u, v) for v in future) for s, u in zip(d, rows)):
            row += 1
        elif L*sum(map(abs, y)) < (L-1)*pair(direction, direction):
            contrast += 1
        else:
            conflict += 1
    return same, row, contrast, conflict


def chain(m):
    x = [(8*m)**i for i in reversed(range(m))]
    checked = 0
    # One score interval on each label, including all earlier contributions.
    w = sum(x)
    d = F(1, 4*m-1)
    for i, a in enumerate(x):
        tail = sum(x[i+1:])
        assert 8*tail < a
        before = sum(x[:i])
        interval_lo, interval_hi = w-d*a, w+F(1, 4)*a-d*a
        kept = []
        for option in product((0, 1), repeat=2):
            start = before+sum(option)*a
            if start <= interval_hi and interval_lo <= start+2*tail:
                kept.append(option)
        assert kept == [(0, 1), (1, 0)]
        assert len({sum(q)*a for q in kept}) == 1
        assert classify([(a, 0)]*2, [(tail, 0)]*2)[-1] == 0
        checked += 1
    return checked


if __name__ == "__main__":
    print("merged boundaries", sum(chain(n) for n in (5, 7, 9, 32, 128)))
    near = classify([(1000, 20), (1010, 20)], [(1, 1), (1, 2)])
    assert near[2] == 2 and not near[3]
    trapped = classify([(1000, 20), (1001, 20)], [(1, 1), (1, 2)])
    assert trapped[3] == 2
    print("equal, row, contrast, unresolved", near, trapped)
