"""Finite checks of the real coefficient identities. Uses common-denominator numerators."""
from functools import lru_cache
from itertools import combinations, product
from random import Random

counts = dict(layers=0, mid=0, near=0, ties=0, readings=0)


def network(n):
    """Wires padded to a power of two. First wire of each pair gets min."""
    size = 1 << (n-1).bit_length()
    steps = []
    block = 2
    while block <= size:
        gap = block // 2
        while gap:
            for a in range(size):
                b = a ^ gap
                if b > a:
                    steps.append((b, a) if a & block else (a, b))
            gap //= 2
        block *= 2
    return size, steps


def splitters_for_test(n, s):
    """Deterministic seed. Check the required paired property on *all* supports."""
    rng = Random(217*n+s)
    size = 8*s*n.bit_length()
    group = [([rng.randrange(4*s*s) for _ in range(n)],
              [rng.randrange(4*s) for _ in range(n)]) for _ in range(size)]
    # Full s-sets suffice by padding, and an empty target set needs no test.
    good, iso = set(), set()
    for subset in combinations(range(n), s):
        good.add(sum(1 << h for h, (a, _) in enumerate(group)
                     if len({a[i] for i in subset}) == s))
        for j in subset:
            iso.add(sum(1 << h for h, (_, b) in enumerate(group)
                        if all(b[k] != b[j] for k in subset if k != j)))
    assert all(a & b for a in good for b in iso)
    return group


@lru_cache(None)
def partitions(n, s):
    result = []
    for a, b in splitters_for_test(n, s):
        def boxes(h):
            return [[i for i in range(n) if h[i] == c] for c in sorted(set(h))]
        result.append((boxes(a), boxes(b)))
    return result


def high(keys, data, t):
    """Keys use half-units to exercise the same exact comparisons on integers."""
    n = len(keys)
    size, steps = network(2*n)
    keys = [2*k for k in keys] + [(2*j+1)*t for j in range(1, n+1)]
    keys += [(2*n+2)*t]*(size-2*n)
    vals = data + [0]*(size-n)
    saved = []

    def compare(i, j, r):
        transfer = min(vals[i], r)-min(vals[j], r)
        vals[i] -= transfer
        vals[j] += transfer
        assert 0 <= vals[i] <= n*t and 0 <= vals[j] <= n*t

    for i, j in steps:
        gap = keys[i]-keys[j]
        r = n*16*len(steps)*max(0, gap)
        counts["near"] += int(0 < r < n*t)
        counts["ties"] += int(gap == 0 and max(vals[i], vals[j]) > 0)
        saved.append((i, j, r))
        keys[i], keys[j] = min(keys[i], keys[j]), max(keys[i], keys[j])
        compare(i, j, r)
    assert keys == sorted(keys)
    for k in range(1, size):
        vals[k] += vals[k-1]
    for i, j, r in reversed(saved):
        compare(i, j, r)
    pref = [0]+vals[n:2*n]
    return [b-a for a, b in zip(pref, pref[1:])]


def low(tags, data, s):
    n = len(tags)
    out = [sum(col) for col in zip(*tags)]
    for senders, receivers in partitions(n, s):
        sums = [sum(data[i] for i in a) for a in senders]
        for b in receivers:
            total = sum(min(x, sum(tags[i][j] for i in a for j in b))
                        for x, a in zip(sums, senders))
            for j in b:
                out[j] = min(out[j], total)
    return out


def layer(tags, data, t, s):
    n = len(tags)
    totals = [sum(row) for row in tags]
    keys = [sum(j*min(t, 2*x) for j, x in enumerate(row, 1)) for row in tags]
    hi = [min(v, max(0, 2*d-t)) for d, v in zip(totals, data)]
    low_tags = [[min(x, t-x) for x in row] for row in tags]
    lo = [v-w for v, w in zip(data, hi)]
    counts["layers"] += 1
    counts["mid"] += int(any(lo))
    assert sum(any(row) for row in low_tags) <= s
    assert all(0 <= v <= sum(row) for v, row in zip(lo, low_tags))
    high_out = high(keys, hi, t)
    low_out = low(low_tags, lo, s)
    out = [v+w for v, w in zip(high_out, low_out)]
    assert out == [sum(data[i] for i in range(n) if tags[i][j]) for j in range(n)]
    return out


def route(tags, data):
    n = len(tags)
    s = next(k for k in range(1, n+1) if k**4 >= n)
    totals = [sum(row) for row in tags]
    assert all(min(row) >= 0 and sum(v > 0 for v in row) <= 1 for row in tags)
    assert all(abs(v) <= d for v, d in zip(data, totals))
    bounds = sorted(totals, reverse=True)[::s]+[0]
    out = [0]*n
    for u, l in zip(bounds, bounds[1:]):
        def clip(v):
            return min(u-l, max(0, v-l))
        c = [[clip(x) for x in row] for row in tags]
        for sign in (1, -1):
            part = layer(c, [clip(sign*v) for v in data], u-l, s)
            out = [x+sign*y for x, y in zip(out, part)]
    assert out == [sum(data[i] for i in range(n) if tags[i][j]) for j in range(n)]
    counts["readings"] += 1
    return out


def reading(targets, d):
    return [[v*int(j == dest) for j in range(len(d))] for dest, v in zip(targets, d)]


if __name__ == "__main__":
    rng = Random(51)
    for n in (1, 2):
        for dest in product(range(n), repeat=n):
            for d in product(range(4), repeat=n):
                for v in product(*(range(-u, u+1) for u in d)):
                    route(reading(dest, d), v)
    for n in (3, 4, 5, 7, 11, 17):
        for _ in range(3):
            dest = [rng.randrange(1+n//2) for _ in range(n)]
            d = [rng.choice([0, 1, 3, 10**50, rng.randrange(1, 10**50)]) for _ in dest]
            route(reading(dest, d), [rng.randint(-u, u) for u in d])
    # Near inversions against both a sentinel and an integral nonzero key.
    t = 10**40
    for k in (t//8+1, t//8-1, 3*t//16+1, 3*t//16-1):
        layer(reading([3, 0, 0, 0], [k, t, t, t]), [k, t, t//3, 0], t, 2)
    assert counts["near"] > 0 and counts["ties"] > 0
    print(counts)
