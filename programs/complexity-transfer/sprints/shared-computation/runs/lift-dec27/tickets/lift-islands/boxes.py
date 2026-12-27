"""Finite checks for the site crossing arguments. No sampling."""
from itertools import product


def paths(t, x, end_t, xmax, xmin=0, stop=False):
    stack = [((t, x),)]
    while stack:
        path = stack.pop()
        j, y = path[-1]
        if j == end_t or (stop and y == xmax):
            yield path
        else:
            for z in (y - 1, y + 1):
                if xmin <= z <= xmax:
                    stack.append(path + ((j + 1, z),))


def crossing_key(path):
    return -path[0][0], tuple(x for _, x in path)


def exposure(width, height, half):
    family = sorted((path for t in range(0, height + 1, 2)
                     for path in paths(t, 0, height, width, stop=True)
                     if path[-1][1] == width), key=crossing_key)
    pairs = replaced = 0
    for i, gamma in enumerate(family):
        g = dict(gamma)
        a, b = gamma[0][0], gamma[-1][0]

        def visible(t, x):
            return x >= 0 and (t > b or (a <= t <= b and x <= g[t]))

        assert all(visible(*v) for v in gamma)
        for beta in family[:i]:
            pairs += 1
            if all(visible(*v) for v in beta):
                continue
            # A better alternative has a better, visible replacement using
            # only sites in the union of the given two paths.
            replaced += 1
            first = next(j for j, v in enumerate(beta) if v != gamma[j])
            j, t = next((j, t) for j, (t, x) in enumerate(beta)
                        if j >= first and g.get(t) == x)
            splice = beta[:j] + tuple(v for v in gamma if v[0] >= t)
            assert crossing_key(splice) < crossing_key(gamma)
            assert all(visible(*v) for v in splice)
        # Survivors represent vertical segments not yet touching either curve.
        survivors = {x for x in range(-half, half + 1) if (x + a) % 2 == 0}
        for t, y in gamma:
            assert all(abs(x) >= y for x in survivors)
            outside = {x for x in survivors if abs(x) > y}
            assert all(not visible(t, x) for x in outside)
            survivors = {z for x in outside for z in (x - 1, x + 1)
                         if abs(z) <= half}
        assert not survivors
    assert replaced > 0
    return len(family), pairs, replaced


def stacking(w, length):
    event = set()
    for t in range(0, length + 1, 2):
        for path in paths(t, 0, 3 * length, w):
            for j, (s, x) in enumerate(path):
                if s == 3 * length or (x == w and s >= 2 * length):
                    event.add(path[:j+1])
                    break
    reflected = [{(3 * length - t, x) for t, x in p} for p in event]
    for p, q in product(event, reflected):
        assert q.intersection(p)
    returns = [p for t in range(0, length + 1, 2)
               for s in range(2 * length, 3 * length + 1, 2)
               for p in paths(t, 0, s, w) if p[-1][1] == 0]
    shifted = [{(length + t, x) for t, x in p} for p in returns]
    for p, q in product(returns, shifted):
        assert q.intersection(p)
    return len(event)**2, len(returns)**2


def cover(w):
    d = w // 20
    for a in range(d):
        for b in range(a, a + 3*w):
            if b - a <= 19*d:
                assert a // d * d + w >= b
            else:
                assert (a + d - 1) // d * d + 18*d <= b
    return d * 3*w


if __name__ == "__main__":
    print("crossings, ordered pairs, hidden alternatives:", exposure(6, 12, 4))
    print("reflected pairs, consecutive pairs:", stacking(4, 4))
    print("range placements:", sum(cover(w) for w in range(200, 1201, 200)))
