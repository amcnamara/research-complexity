"""Check coverage for all observers and construct sample nested realizations."""
from collections import Counter

from fixture import add, induced, mask, members, remove


def profile(g, rows, a, z):
    """Active data with the unchanged joined clique counted explicitly.
    The representative z=None stands for any vertex of S.
    """
    A = (1 << g.A)-1
    left = rows[a] & A
    right = A if z is None else rows[z] & A
    bit = 1 if z is None else (left >> z) & 1
    if z is not None:
        left &= ~(1 << z)
    right &= ~(1 << a)
    common = left & right
    s = g.s - (z is None)
    size = common.bit_count()
    inside = induced(rows, common) + s*size + s*(s-1)//2

    def degrees(bits):
        return Counter(g.s + rows[x].bit_count() for x in members(bits))

    both = degrees(common)
    both[g.s-1+g.A] += s
    return bit, both, degrees(left ^ common), degrees(right ^ common), inside


def nested(g, a, z, b, triple, y, delta):
    """Build both pairs of graphs for (8), including actual spare edges.
    Sparse auxiliary rows represent only the links outside S.
    """
    old = g.rows
    now = old.copy()
    remove(now, a, b)
    for x in triple:
        add(now, a, x)
    add(now, b, y)
    left = old[a]
    right = (1 << g.A)-1 if z is None else old[z]
    common = left & right
    count = induced(old, common)
    labs = list(members(common))
    n = len(labs)
    small = [0]*(g.A+300*g.d)

    for x in members(left):
        add(small, a, x)
    if z is not None:
        for x in members(right & ~(1 << a)):
            add(small, z, x)
    # A circulant graph and part of its next distance class.
    width, tail = divmod(count, n)
    for i, x in enumerate(labs):
        bits = 0
        for u, w in ((i+1, i+width+1), (i-width, i)):
            if u < 0:
                bits |= mask(labs[u:]) | mask(labs[:w])
            elif w > n:
                bits |= mask(labs[u:]) | mask(labs[:w-n])
            else:
                bits |= mask(labs[u:w])
        assert bits.bit_count() == 2*width and not bits >> x & 1
        small[x] |= bits
    for i in range(tail):
        add(small, labs[i], labs[(i+width+1) % n])
    assert induced(small, common) == count
    _, t2, t3 = triple
    for i, x in enumerate((t2, t3)):
        for u in labs[:(delta+i)//2]:
            add(small, x, u)
    # Each observed active neighbor is padded to its actual residual degree.
    events = [0]*(300*g.d+1)
    for x in members((left | right) & ~(1 << a) & ~(0 if z is None else 1 << z)):
        missing = old[x].bit_count() - small[x].bit_count()
        assert 0 <= missing < 300*g.d
        small[x] |= mask(range(g.A, g.A+missing))
        events[0] |= 1 << x
        events[missing] ^= 1 << x
    bits = 0
    for j in range(300*g.d):
        bits ^= events[j]
        small[g.A+j] = bits
    big = small.copy()
    for t in (t2, t3):
        add(big, a, t)
    for x in (b, y):
        add(big, x, len(small)-1)
    assert all((x & ~y) == 0 for x, y in zip(small, big))
    assert profile(g, small, a, z) == profile(g, old, a, z)
    assert profile(g, big, a, z) == profile(g, now, a, z)


def check_observers(g, edge, ts, stats, realize):
    rows, d, D = g.rows, g.d, g.D()
    all_active = mask(range(g.A))
    a, b = edge
    old_common = rows[a] & rows[b]
    all_candidates = ts[0] + ts[1]
    # Every active pair seeing both endpoints has a common candidate.
    # The diagonal also checks all pairs with one member in S.
    for z in members(old_common):
        covered = 0
        for t in all_candidates:
            if rows[z] >> t & 1:
                covered |= rows[t]
        assert old_common & ~covered == 0
    c = old_common.bit_count() + g.s
    stats["both common pairs"] += c*(c-1)//2
    for i in range(2):
        a, b = edge[i], edge[1-i]
        cand = ts[i]
        assert all(not rows[a] >> x & 1 and g.degree(x) == D for x in cand)
        other = mask(ts[1-i])
        assert all((other & ~rows[x]).bit_count() >= 6 for x in cand)
        choices = mask(cand)
        # Any observer missing the opposite endpoint. Inactive labels
        # see none of the candidates.
        for z in members(all_active & ~rows[b] & ~(1 << b)):
            missed = 17-(rows[z] & choices).bit_count()-int(z in cand)
            assert missed >= 3
        stats["misses opposite"] += g.v-2-g.s-(g.degree(b)-1)
        examples = set()
        for z in [None, *members(rows[b] & ~(1 << a))]:
            row = all_active if z is None else rows[z]
            picks = {}
            for j, t in enumerate(cand):
                if row >> t & 1:
                    group = j//2 if j < 8 else (j-8) % 4
                    picks[group] = t
            assert len(picks) >= 3
            three = list(picks.values())[:3]
            y = next(x for x in ts[1-i][8:] if x != z)
            assert not rows[a] >> y & 1
            base = rows[a] & row & ~(1 << b)
            l, q = base.bit_count(), (rows[b] & base).bit_count()
            p = sum((rows[t] & base).bit_count() for t in three)
            p += sum(rows[x] >> y & 1 for j, x in enumerate(three) for y in three[j+1:])
            assert l+1 <= D and l <= q+27*d+1 and p >= 96*d-3
            assert p+2*(16*d-1) <= 3*l+3
            assert 0 <= p-q <= min(2*l+3, 2*(D-2))
            if l > D-4:
                helpers = base & mask(g.help)
                assert helpers.bit_count() >= 19*d
                assert z is None or z in g.C
                assert 2*19*d*(16*d-1) >= (l+1)*(l-D+4)
            stats["sees opposite"] += 1 if z is not None else g.s
            if realize and i == 0:
                category = ("joined" if z is None else "main" if z < 2*d else
                            "remainder" if z in g.C else "prefix" if z in g.prefix else "cyclic")
                if category not in examples:
                    examples.add(category)
                    nested(g, a, z, b, three, y, p-q)
                    stats["nested "+category] += 1
        if realize and i == 0:
            assert len(examples) == 5
