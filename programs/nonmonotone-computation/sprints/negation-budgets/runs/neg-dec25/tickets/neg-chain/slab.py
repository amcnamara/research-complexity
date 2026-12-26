"""Independent truth-table checks for the total-weight slab transfer in slab.md."""

from functools import lru_cache

from padding import decreases, words


@lru_cache(None)
def edges(size):
    return [(y ^ (1 << i), y) for y in range(size)
            for i in range(y.bit_length()) if y >> i & 1]


def parity(x, a=0):
    return 1 - ((x.bit_count() + a) & 1)


def vertices(table, a=0):
    return tuple(value == parity(x, a) for x, value in enumerate(table))


def valid(V, label):
    return ((not V[0] or label[0]) and (not V[-1] or not label[-1])
            and all(label[x] <= label[y] for x, y in edges(len(V)) if V[x] and V[y]))


@lru_cache(maxsize=256)
def labels(V):
    """All choices up to 3 bits including off-graph entries, then reachability."""
    if len(V) <= 8:
        return [p for p in words(len(V)) if valid(V, p)]
    seen = [False] * len(V)
    seen[0] = V[0]
    for x, y in edges(len(V)):
        seen[y] |= V[y] and seen[x]
    return [] if seen[-1] else [seen]


def check(n, m, a, f, exterior):
    # The low m bits hold data. The exterior gives values only off the slab.
    rows = range(1 << n)
    top = (1 << m) - 1
    slab = [a <= v.bit_count() <= a+m for v in rows]
    g = [f[v & top] if slab[v] else exterior[v] for v in rows]
    h = [parity(v & top, a) if slab[v] else exterior[v] for v in rows]
    vf, vg, vh = vertices(f, a), vertices(g), vertices(h)
    Lf, Lg, Lh = labels(vf), labels(vg), labels(vh)
    assert bool(Lg) == bool(Lf or Lh)
    assert bool(Lg) == (decreases(g)[-1] < (n+1) // 2)

    def glue(outer, middle):
        def label(v):
            x, z = v & top, v >> m
            if not slab[v]:
                return outer[v]
            if z.bit_count() != a:
                return z.bit_count() < a
            return middle(x, z)
        return [label(v) for v in rows]

    # Both ways of making labels for G.
    for p in Lf:
        assert valid(vg, glue([v.bit_count() < a for v in rows], lambda x, z: p[x]))
    for p in Lh:
        assert valid(vg, glue(p, lambda x, z: p[(z << m) | x]))

    # From an arbitrary choice on G, find either a core or a replacement label.
    for p in Lg:
        if not vf[0] or not vf[-1]:
            assert valid(vf, [vf[0]] * len(vf))
            continue
        for z in range(1 << (n-m)):
            y = z << m
            if z.bit_count() == a and p[y] and not p[y | top]:
                assert valid(vf, p[y:y+len(vf)])
                break
        else:
            assert valid(vh, glue(p, lambda x, z: p[z << m]))

    # Check that these choices also give admissible integer scores.
    for p in Lg:
        scores = [v.bit_count() + (2*p[v]-1 if vg[v] else 0) for v in rows]
        assert min(scores) >= 0 and max(scores) <= n
        assert all(scores[v] % 2 == g[v] for v in rows)
        assert all(scores[x] <= scores[y] for x, y in edges(len(vg)))
    return len(Lg)


def small():
    count = label_count = 0
    for n in (1, 3):
        for m in range(n+1):
            for a in range(n-m+1):
                outside = [v for v in range(1 << n) if not a <= v.bit_count() <= a+m]
                for bits in words(len(outside)):
                    exterior = dict(zip(outside, bits))
                    for f in words(1 << m):
                        label_count += check(n, m, a, f, exterior)
                        count += 1
    print("Exhaustive instances, labels on G:", count, label_count)


def larger():
    n = 7
    rows = range(1 << n)
    count = 0
    for m in range(1, 4):
        for a in range(n-m+1):
            for f in words(1 << m):
                for keep in (lambda v: True, lambda v: False, lambda v: v % 5 != 2,
                             lambda v: v.bit_count() != 1):
                    exterior = [parity(v) ^ (not keep(v)) for v in rows]
                    check(n, m, a, f, exterior)
                    count += 1
    print("Seven-bit instances:", count)


def short_slab():
    # m=2, a=1, n=3. Keep OR only at weights 1 and 2.
    rows = range(8)
    f = (0, 1, 1, 1)
    g = [f[v & 3] if 1 <= v.bit_count() <= 2 else parity(v) for v in rows]
    assert labels(vertices(f, 1))
    assert [g[v] for v in (0, 4, 5, 7)] == [1, 0, 1, 0]
    assert decreases(g)[-1] == 2
    g[7] = 1  # Restore the last required layer.
    assert decreases(g)[-1] == 1


def interval_label(f, m, controls, a, b):
    """Propagate from the lower layer of each data interval, independently."""
    low, high = a-controls, b-controls
    if low < 0:
        return [False] * len(f)
    if high > m:
        return [True] * len(f)
    retained = vertices(f, controls)
    alive = [ok and x.bit_count() == low for x, ok in enumerate(retained)]
    for x, y in edges(len(f)):
        if retained[y] and y.bit_count() <= high:
            alive[y] |= alive[x]
    if any(mark and x.bit_count() == high for x, mark in enumerate(alive)):
        return None
    return alive


def all_intervals():
    cases = 0
    for n in (1, 3):
        for m in range(n+1):
            for f in words(1 << m):
                for a in range(n+1):
                    for b in range(a, n+1):
                        pieces = [interval_label(f, m, c, a, b) for c in range(n-m+1)]
                        rows = range(1 << n)
                        g = [f[v % len(f)] if a <= v.bit_count() <= b else parity(v)
                             for v in rows]
                        feasible = decreases(g)[-1] < (n+1) // 2
                        assert feasible == (None not in pieces)
                        if feasible:
                            label = [pieces[(v >> m).bit_count()][v % len(f)]
                                     if a <= v.bit_count() <= b else v.bit_count() < a
                                     for v in rows]
                            assert valid(vertices(g), label)
                        cases += 1
    print("All intervals with even-parity exterior:", cases)


if __name__ == "__main__":
    short_slab()
    small()
    larger()
    all_intervals()
