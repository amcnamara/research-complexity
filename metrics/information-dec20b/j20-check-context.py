"""Exact adverse controls for one-sibling learning under a global reference."""
from fractions import Fraction as F
from itertools import product


def rare(j):
    # Public context is constant through the third symbol and then remembers C.
    # True suffix is C,D=C. The context C=1 is subsequently pruned.
    t = F(1, 1 << j)
    g = F(1, 4096)
    p = [1 - 2*t**3 + t**4, t**3 - t**4, t**3 - t**4, t**4]
    q = [(1-t**3)**2, (1-t**3)*t**3, (1-t**3)*t**3, t**6]
    d = [u/v for u, v in zip(p, q)]
    moment = sum(v * a**3 for v, a in zip(q, d))
    assert sum(p) == sum(q) == 1 and moment < 4
    assert d[-1] == 1/t**2 and q[-1]*d[-1]**3 == 1
    # Exact reference in this check, before smoothing. Bessel for every
    # nonempty heavy part with suffix projected onto the full section.
    for m in (0, 1, 2*j-1, 2*j):
        threshold = 1 << m
        mass = sum(v*a**2 for v, a in zip(q, d) if a > threshold)
        assert mass * threshold <= moment
    assert q[-1]*d[-1]**2 == t**2
    # Under the two independent trajectories G differs with positive mass.
    rows = [(1-g, 1), (g, 0)]
    pair = sum(w*left*v*right for w, left in rows for v, right in rows)
    wrong = sum(w*left for w, left in rows)
    assert wrong - pair == g*(1-g)
    # If the B=1 row on a common context had zero empirical observations,
    # smoothing still gives the promised lower bound when the error fits tau.
    tau = F(1, 10**7)
    if t**3 <= tau:
        assert tau/(1+2*tau) >= (1-F(1, 200))*t**3


def gaps():
    # True probabilities (8,8)/16. Look at all signed tables on the same grid.
    # Keep a good candidate within 1 grid unit and a selected one at most
    # 3 units away on both selected comparison events.
    pairs = missed = 0
    for u, v in product(range(-1, 2), repeat=2):
        if abs(u) + abs(v) > 1:
            continue
        for x, y in product(range(-24, 25), repeat=2):
            event = x * (x > u) + y * (y > v)
            other = x+y-event
            if abs(event) > 3:
                continue
            if abs(other) > 3:
                if abs(x)+abs(y) > 10:
                    missed += 1
                continue
            assert abs(x-u)+abs(y-v) <= 8
            assert abs(x)+abs(y) <= 9
            pairs += 1
    assert missed > 0
    return pairs, missed


if __name__ == "__main__":
    for j in (1, 2, 8, 20, 120, 256, 1024):
        rare(j)
    print("7 singular prefix scales, 28 thresholds")
    print("Two-event comparisons and failures without complements", gaps())
