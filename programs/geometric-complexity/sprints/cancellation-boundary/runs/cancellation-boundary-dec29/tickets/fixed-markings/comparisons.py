"""Counts and equality of tied faces on the specified elementary controls."""
from itertools import product

from active import cell, labels_for


def distances(path):
    return [sum(abs(a-b) for a, b in zip(u, v, strict=True)) for u, v in zip(path, path[1:])]


def counts(n, m):
    _, _, active, third = labels_for(n, m)
    assert len(active) == (345*m*m//4 + 3*m - 3 if m else 3*n*n//2 + 3*n - 4)
    if m:
        def label(i, t):
            j = m + 3*i + t
            return (('a', i, j), ('a', j, i))
        slots = []
        for i in range(0, m, 2):
            slots += [label(i, 0), label(i, 2), label(i+1, 0), label(i+1, 2),
                      label(i, 1), label(i+1, 1)]
        assert len(set(slots)) == 3*m and set(slots) <= active
        assert third <= set(slots[1:-1:2])
        sites = list(map(cell, slots))
        assert max(distances(sites)) <= 5 and max(distances(sites[1::2])) <= 10
    elif n % 8 == 0:
        b, h = n//4, n//2
        slots = [('s', i, j) for i in range(h, h+b) for j in
                 (range(b, h) if (i-h) % 2 == 0 else reversed(range(b, h)))]
        assert len(set(slots)) == b*b and max(distances(list(map(cell, slots)))) == 1
    print("n, m, active, free", n, m, len(active), len(active)-n*(n-1)//4-1)


def faces():
    # One exposed port-exit factor. A tied segment direction can contribute both endpoints.
    cases = 0
    for d in (2, 3):
        states = list(product((0, 1), repeat=4))
        for weights in ((0,)*4 + (1,)*d, (1, -1, 2, -2) + (3, -3, 0)[:d], (0,)*(4+d)):
            scores = {}
            for state in states:
                x, *ys = state
                bits = state + tuple(x ^ y for y in ys[:d])
                val = sum(a*b for a, b in zip(weights, bits, strict=True))
                scores[state] = val
                # Same XOR score as a product score and either raw affine encoding.
                converted = sum(a*b for a, b in zip(weights[:4], state, strict=True))
                converted += sum(a*(x+y-2*x*y) for a, y in zip(weights[4:], ys[:d], strict=True))
                assert val == converted
                for i, bit in enumerate(bits):
                    raw = 1 + 120*bit
                    assert 961*raw - 961 == 115320*bit
                    flip = (i % 2) == 0
                    reported = 1 + 120*(bit ^ flip)
                    assert (122-reported if flip else reported) == raw
            tied = {s for s in states if scores[s] == max(scores.values())}
            if weights == (0,)*4 + (1,)*d:
                assert len(tied) == 2**(4-d)
            for delta in (-3, 0, 3):
                added = {(s, t): val+t*delta for s, val in scores.items() for t in (0, 1)}
                observed = {st for st, v in added.items() if v == max(added.values())}
                assert observed == set(product(tied, [t for t in (0, 1) if t*delta == max(0, delta)]))
                cases += 1
    print("port direction and segment checks", cases)


if __name__ == "__main__":
    assert __debug__
    for size in (4, 6, 8, 10, 16, 32, 88):
        counts(size, 0)
    for m in (4, 8, 12, 16, 32):
        counts(11*m//2, m)
    faces()
