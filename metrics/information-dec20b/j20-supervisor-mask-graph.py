"""Exact row and column checks for the supervisor's parabolic mask example."""
from collections import Counter
from itertools import product


def check(m, guards):
    B = 1 << m
    L = B * B
    values = range(1-B, B, 2)
    words = list(product((-1, 1), repeat=m)) if guards else [()]
    rows, cols = Counter(), Counter()
    mass = 0
    for u, v in product(words, repeat=2):
        q = sum((x-y) << j for j, (x, y) in enumerate(zip(u, v)))
        w = sum(u) - sum(v)
        for a, b, c in product((-1, 1), values, values):
            def accepted(t):
                X = t*a*L+c+4*L*q
                Y = L*L+L+2*L*t*b+w
                return X*X <= Y
            good = accepted(1)
            assert good == (u == v and b >= a*c)
            mass += good
            if good and accepted(-1):
                assert b == a*c
                rows[a, b] += 1
                cols[c, u, v] += 1
    assert mass == B*(B+1)*len(words)
    assert len(rows) == 2*B and set(rows.values()) == {len(words)}
    assert len(cols) == B*len(words) and set(cols.values()) == {2}
    assert sum(rows.values()) == B*max(rows.values())*max(cols.values())
    return 2*B*B*len(words)**2


if __name__ == "__main__":
    print("plain words", sum(check(m, False) for m in range(1, 10)))
    print("guarded words", sum(check(m, True) for m in range(1, 6)))
