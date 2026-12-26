"""Check all minimum-degree tails, the two-class split and nested witnesses."""
from collections import Counter
from itertools import chain
from math import comb

from graphs import add, mask, members, profile, reference, remove


def minima(g, rows, common, s):
    # Visit the larger endpoint first. All s joined vertices precede every
    # active one and form a clique. Counter equality tests every cutoff.
    joined = g.s-1+g.A
    hist = Counter({joined: comb(s, 2)})
    seen = 0
    for x in sorted(members(common), key=lambda x: rows[x].bit_count(), reverse=True):
        degree = g.s+rows[x].bit_count()
        assert degree <= joined
        hist[degree] += s + (rows[x] & seen).bit_count()
        seen |= 1 << x
    return hist


def info(g, rows, a, z):
    right = (1 << g.A)-1 if z is None else rows[z]
    L = rows[a] & right & ((1 << g.A)-1)
    data = profile(g, rows, a, z)
    hist = minima(g, rows, L, g.s-(z is None))
    assert data[-1] == hist.total()
    return (*data, hist)


def expected(g, main):
    old = reference(g, main)
    m, D, d, s = g.b*g.j, g.D(), g.d, g.s
    hist = Counter({s-1+g.A: comb(s, 2), s+116*d: comb(64*d, 2)+s*64*d,
                    s+D+17: 1536*d*m+198*m*m-3*m+s*30*m})
    hist[s+D] = old[-1]-hist.total()
    assert hist[s+D] > 0
    return (*old, hist)


def joined_switch(g, a, b, x, y):
    old = g.rows
    D = g.D()
    z = next(i for i in g.cyclic if i not in (x, y) and g.degree(i) == D)
    w = next(i for i in chain(*g.rem) if old[x] >> i & 1)
    t = next(i for i in g.spaces[2] if old[z] >> i & 1)
    small = old.copy()
    remove(small, x, w)
    remove(small, z, t)
    add(small, x, z)
    add(small, w, t)
    big = small.copy()
    add(big, x, y)
    now = old.copy()
    remove(now, a, b)
    add(now, a, x)
    add(now, b, y)
    naive = old.copy()
    add(naive, x, y)

    def data(rows):
        return list(map(int.bit_count, rows)), minima(g, rows, (1 << g.A)-1, g.s-2)

    assert data(old) == data(small)
    _, correct = data(now)
    assert data(now) == data(big)
    _, failed = data(naive)
    assert failed-correct == Counter({g.s+D+1: 1})
    assert correct-failed == Counter({g.s+D: 1})


def nested(g, a, z, b, T, y, L, low, q, p0, p1):
    """Construct the two graphs at (8). All rows except S are explicit."""
    old = g.rows
    now = old.copy()
    remove(now, a, b)
    for t in T:
        add(now, a, t)
    add(now, b, y)
    left = old[a]
    right = (1 << g.A)-1 if z is None else old[z]
    small = [0]*(g.A+300*g.d)
    for x in members(left):
        add(small, a, x)
    if z is not None:
        for x in members(right & ~(1 << a)):
            add(small, z, x)
    for x in members(L):
        small[x] |= old[x] & L
    counts = {x: (small[x] & L).bit_count() for x in members(low)}
    switches = 0
    while counts and max(counts.values()) > g.D()-10:
        u, v = max(counts, key=counts.get), min(counts, key=counts.get)
        assert counts[u] >= counts[v]+2
        w = next(members(L & small[u] & ~small[v] & ~(1 << v)))
        remove(small, u, w)
        add(small, v, w)
        counts[u] -= 1
        counts[v] += 1
        switches += 1

    # Distinct columns within a row. No column totals are prescribed.
    first0 = max(0, q-(L ^ low).bit_count(), p0-(len(T)-1)*low.bit_count())
    for bits, p, first in [(low, p0, first0), (L ^ low, p1, q-first0)]:
        columns = list(members(bits))
        assert 0 <= first <= min(len(columns), p)
        for x in [b]+T[1:]:
            count = first if x == b else min(p, len(columns))
            for u in columns[:count]:
                add(small, x, u)
            p -= count
        assert p == 0

    events = [0]*(300*g.d+1)
    observed = (left | right) & ~(1 << a) & ~(0 if z is None else 1 << z)
    for x in members(observed):
        missing = old[x].bit_count()-small[x].bit_count()
        assert 0 <= missing < 300*g.d
        small[x] |= mask(range(g.A, g.A+missing))
        events[0] |= 1 << x
        events[missing] ^= 1 << x
    bits = 0
    for j in range(300*g.d):
        bits ^= events[j]
        small[g.A+j] = bits
    big = small.copy()
    for t in T[1:]:
        add(big, a, t)
    for x in (b, y):
        add(big, x, len(small)-1)
    assert all((x & ~y) == 0 for x, y in zip(small, big))
    assert info(g, small, a, z) == info(g, old, a, z)
    assert info(g, big, a, z) == info(g, now, a, z)
    return switches


def check(g, edge, ts, stats, realize):
    rows, d, D = g.rows, g.d, g.D()
    active = (1 << g.A)-1
    a, b = edge
    both = rows[a] & rows[b]
    joined_switch(g, a, b, ts[0][8], ts[1][8])
    stats["switches for S"] += 1
    candidates = ts[0] + ts[1]
    for z in members(both):
        covered = 0
        for t in candidates:
            if rows[z] >> t & 1:
                covered |= rows[t]
        assert both & ~covered == 0
        assert all(sum(1 for t in side if not rows[z] >> t & 1) >= 3 for side in ts)
    stats["both common pairs"] += comb(both.bit_count()+g.s, 2)
    low_mask = mask(x for x in range(116*d) if g.degree(x) == D)
    assert all(g.degree(x) == D or g.degree(x) >= D+17 for x in range(116*d))
    for i in range(2):
        a, b = edge[i], edge[1-i]
        cand, other = ts[i], ts[1-i]
        assert all(not rows[a] >> x & 1 and g.degree(x) == D for x in cand)
        choices = mask(cand)
        # This larger set contains L for every incident observer.
        # The direct bound avoids any balancing on actual low vertices.
        upper = rows[a] & ~(1 << b)
        for u in members(upper & low_mask):
            assert (rows[u] & upper).bit_count() <= D-11
            stats["direct capacities"] += 1
        for z in members(active & ~rows[b] & ~(1 << b)):
            assert 17-(rows[z] & choices).bit_count()-int(z in cand) >= 3
        stats["misses opposite"] += g.v-2-g.s-(g.degree(b)-1)
        examples = set()
        for z in [None, *members(rows[b] & ~(1 << a))]:
            row = active if z is None else rows[z]
            if z in g.main[i]:
                kind = "same"
                T = [x for x in cand[:8] if row >> x & 1]
                assert len(T) == 4
            elif z is None or z in g.main[1-i] or z in g.cyclic:
                kind = "S" if z is None else "opposite" if z in g.main[1-i] else "cyclic"
                T = cand[:8]
            else:
                kind = "prefix" if z in g.prefix else "remainder"
                T = [x for j in range(4) if row >> cand[8+j] & 1
                     for x in (cand[8+j], cand[12+j])][:6]
                assert len(T) == 6
            k = len(T)
            chosen = mask(T)
            assert chosen & ~row == 0 and all(rows[x] & chosen == 0 for x in T)
            y = next(x for x in other[8:] if x != z)
            assert not rows[a] >> y & 1
            L = rows[a] & row & ~(1 << b)
            low = L & low_mask
            l, q = L.bit_count(), (rows[b] & L).bit_count()
            h0 = low.bit_count()
            h1 = l-h0
            p0 = sum((rows[x] & low).bit_count() for x in T)
            p1 = sum((rows[x] & (L ^ low)).bit_count() for x in T)
            assert l+1 <= D and q >= max(48*d-1, l-27*d-1) and h0 <= 45*d+1
            assert p1 >= h1 and p1 <= k*h1-32*d+2
            assert max(0, p0-(k-1)*h0)+max(0, p1-(k-1)*h1) <= q
            assert q <= h1+min(p0, h0)
            if l-1 > D-10:
                assert z is None or z in g.C
                assert (low & mask(g.help)).bit_count() >= 16*d
                assert 16*d*(16*d-1) >= h0*(l-1-D+10)
            stats["sees opposite"] += g.s if z is None else 1
            if realize and i == 0 and kind not in examples:
                stats["low transfers"] += nested(g, a, z, b, T, y, L, low, q, p0, p1)
                examples.add(kind)
                stats["nested "+kind] += 1
        if realize and i == 0:
            assert len(examples) == 6
