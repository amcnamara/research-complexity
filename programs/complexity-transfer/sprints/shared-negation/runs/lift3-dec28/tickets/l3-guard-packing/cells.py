"""Exact checks for the moving targets on small, unequal subdivisions."""
from itertools import product, combinations


def layer(q, pattern):
    # Action at a gap: 0 same cell, 1 new cell, 2 new range.
    intervals = [[0]]
    for a, action in enumerate(pattern, 1):
        if action == 2:
            intervals.append([a])
        if action == 1:
            intervals[-1].append(a)
    right = [s[0] for s in intervals[1:]]+[q]
    price = 0
    new = 0
    cells = []
    for s, e in zip(intervals, right):
        stops = s[1:]+[e]
        b = max(v-u for u, v in zip(s, stops))
        cells.append((s, e, b, new))
        price += len(s)*(len(s)-1)//2
        new += b
    assert 2*price <= q*(q-new)
    return cells, new


def local(q):
    counts = [0, 0, 0, 0]
    for pattern in product(range(3), repeat=q-1):
        cells, new = layer(q, pattern)
        counts[0] += 1
        for s, e, b, out in cells:
            h = len(s)
            rows = []
            for t in range(q):
                for flags in range(1 << (h-1), 1 << h):
                    first = (flags & -flags).bit_length()-1
                    active = [i for i in range(h) if flags >> i & 1]
                    code = out+min(b-1, max(0, t-s[first]))
                    index = sum(u <= t for u in s)-1
                    inside = s[0] <= t < e
                    yes = t >= e or (inside and bool(flags >> index & 1))
                    no = t < s[0] or (inside and first >= index)
                    if inside:
                        rows.append((t, flags, code, index == first))
                    for v in range(b):
                        targets = [min(q-1, e, s[i]+v) for i in active]
                        if yes and (t >= e or code >= out+v):
                            assert min(targets) <= t
                        if no and (t < s[0] or code <= out+v):
                            assert all(a >= t for a in targets)
                        counts[1] += 1
            for (t, f, c, match), (u, g, v, other) in combinations(rows, 2):
                if f & g != f:
                    continue
                assert c <= v
                counts[2] += 1
                if match and other:
                    assert v-c == u-t
                    counts[3] += 1
    return counts


def route(q, pattern, word, flags):
    cells, size = layer(q, pattern)
    targets = []
    rank = None
    p = 0
    for s, e, b, out in cells:
        mask = (flags >> p) | (1 << (len(s)-1))
        p += len(s)-1
        first = (mask & -mask).bit_length()-1
        targets.extend([set(min(q-1, e, u+v) for i, u in enumerate(s) if mask >> i & 1)
                        for v in range(b)])
        if s[0] <= word < e:
            rank = out + min(b-1, max(0, word-s[first]))
    assert len(targets) == size
    return rank, targets


def double():
    # Verify the union of propagated target sets across two layers,
    # on two signs. Test rank comparison obligations separately.
    trials = 0
    q = 5
    for a in product(range(3), repeat=q-1):
        for x, f in product(range(q), range(1 << a.count(1))):
            y, old = route(q, a, x, f)
            for b in product(range(3), repeat=len(old)-1):
                for g, sign in product(range(1 << b.count(1)), (0, 1)):
                    z, new = route(len(old), b, y, g)
                    test = (lambda t: x >= t) if sign else (lambda t: x > t)
                    if sign and any(not any(test(t) for t in old[v]) for v in range(y+1)):
                        continue
                    if not sign and any(any(test(t) for t in old[v]) for v in range(y, len(old))):
                        continue
                    if sign and any(min(new[v]) > y for v in range(z+1)):
                        continue
                    if not sign and any(min(new[v]) < y for v in range(z, len(new))):
                        continue
                    for v, vs in enumerate(new):
                        roots = set().union(*(old[t] for t in vs))
                        if sign and z >= v:
                            assert any(test(t) for t in roots)
                        if not sign and z <= v:
                            assert not any(test(t) for t in roots)
                        trials += 1
    return trials


if __name__ == "__main__":
    print("one layer", local(7))
    print("two layers", double())
