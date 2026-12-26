"""Check the weighted charges and both orientations in the alignment note."""
from itertools import combinations, product


def crossing():
    cases = tight = 0
    points = tuple(range(4, 10))
    for weights in product(range(3), repeat=len(points)):
        cap = max(weights)
        for jump in range(2, 14):
            for distance in range(5):
                up = sum(c for t, c in zip(points, weights) if t < jump <= t + distance)
                down = sum(c for t, c in zip(points, weights) if t - distance < jump <= t)
                assert max(up, down) <= distance * cap
                tight += max(up, down) == distance * cap > 0
                cases += 1
    return cases, tight


def bridge():
    # Two prefix chains with one additional enable on the second.
    # A monotone bit can turn on earlier there, never later.
    cases = tight = 0
    for first in range(1, 11):
        for second in range(1, first + 1):
            for anchors in combinations(range(2, 10), 4):
                for mult in product(range(3), repeat=4):
                    loss = sum(c * (int(t >= first) - int(t-1 >= second))
                               for t, c in zip(anchors, mult))
                    assert loss <= max(mult)
                    tight += loss == max(mult) > 0
                    cases += 1
    return cases, tight


def controls():
    # The target is x. The local even cuts are unrelated.
    rows = list(product(range(2), repeat=3))
    for x, a, b in rows:
        for e in (a, b):
            assert (x | e) + (x & e) - e == x
    assert any(a > b for x, a, b in rows) and any(b > a for x, a, b in rows)
    # Reference weights for a yes at data weight 1 and a no at weight 2.
    # The clipped layer votes become tied with either constant padding.
    for w in range(3, 35):
        def vote(x, total):
            return int(total > w or (x and total == w))
        assert vote(1, w) - vote(0, w) == 1
        for endpoint in (1, 2):
            assert vote(1, w+1-endpoint) == vote(0, w+2-endpoint)


if __name__ == "__main__":
    controls()
    print("crossings, tight", crossing())
    print("transitions, tight", bridge())
