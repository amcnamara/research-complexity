"""Exact signed closure for a pair of paths. No solver or spectral tolerance."""
from itertools import combinations, permutations
from random import Random


def stars(order):
    n = len(order)
    rows = [0] * n
    for path in [range(n), order]:
        for i, j in zip(path, path[1:]):
            rows[i] ^= 1
            rows[j] ^= 1
            rows = [x << 1 for x in rows]
    return [x >> 1 for x in rows]


def close(rows, d):
    labels = {0: 1}
    queue = [(star, -1 if i == 0 else 1) for i, star in enumerate(rows)]
    while queue:
        x, a = queue.pop()
        assert x.bit_count() <= 2*d
        if x in labels:
            if labels[x] != a:
                return None
            continue
        for y, b in labels.items():
            if (x ^ y).bit_count() <= 2*d:
                queue.append((x ^ y, a*b))
        labels[x] = a
    return labels


def certificate(order, d):
    rows = stars(order)
    signs = close(rows, d)
    if signs is None:
        return False
    assert sum(signs[x] * (-1 if i == 0 else 1) for i, x in enumerate(rows)) == len(rows)
    # Check every forced equality and every zero by comparing with signed classes.
    e = 2*len(rows)-2
    masks = [sum(1 << i for i in comb) for k in range(d+1)
             for comb in combinations(range(e), k)]
    groups = {}
    for a in masks:
        r = min(a ^ x for x in signs if (a ^ x).bit_count() <= d)
        groups[a] = r, signs[a ^ r]
    for a, (r, s) in groups.items():
        for b, (u, v) in groups.items():
            assert signs.get(a ^ b, 0) == (s*v if r == u else 0)
    print('vertices, degree, forced, masks, classes:', len(rows), d, len(signs),
          len(groups), len({r for r, _ in groups.values()}))
    return True


def radius_test():
    # Exhaust every pair of masks over eight coordinates.
    checks = 0
    for x in range(256):
        for y in range(256):
            twice = max(x.bit_count(), y.bit_count(), (x ^ y).bit_count())
            d = (twice + 1)//2
            median = x & y
            center = median
            for target in (0, x, y):
                delta = median ^ target
                for _ in range(delta.bit_count()-d):
                    center ^= delta & -delta
                    delta &= delta-1
            assert max((center ^ z).bit_count() for z in (0, x, y)) <= d
            checks += 1
    return checks


if __name__ == '__main__':
    print('radius tests', radius_test())
    for n in (16, 32, 48):
        order = list(range(n))
        assert not certificate(order, 2)
        Random(20261220 + n).shuffle(order)
        assert certificate(order, 2)
    for n in (6, 7, 8):
        ok = sum(close(stars(p), 2) is not None for p in permutations(range(n)))
        print(n, 'vertices, successful orders', ok)
