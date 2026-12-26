"""Reference profiles, the new incident case and recomputed filters.
Degrees and thresholds are residual. S is added explicitly to the profiles.
"""
from collections import Counter
from math import comb

from fixture import members, mask


def data(g, rows, deg, pair):
    a, z = pair
    assert g.supply[a] == g.supply[z] == 0
    x, y = rows[a] & ~(1 << z), rows[z] & ~(1 << a)
    common = x & y
    joined = g.s-1+g.A

    def counts(bits):
        out = Counter()
        for i in members(bits):
            out[g.s+deg[i]] += g.mass[i]
        return out

    both = counts(common)
    both[joined] += g.s
    hist = Counter({joined: comb(g.s, 2)})
    seen = 0
    for i in sorted(members(common), key=deg.__getitem__, reverse=True):
        hist[g.s+deg[i]] += g.mass[i]*(g.s+g.size(rows[i] & seen))
        seen |= 1 << i
    return (rows[a] >> z & 1, both, counts(x ^ common), counts(y ^ common), hist)


def fixed(g, main):
    m, D, d, s, r, M = g.b*g.j, g.D(), g.d, g.s, g.r, g.M
    W = d+1+2*r
    c = g.H-2+8*W
    E = (comb(g.H-2, 2)+8*((50*d-2)*W+comb(W, 2)
         -comb(d, 2)-(d+r)*(1+r))+4*W**2)
    joined = g.s-1+g.A
    both = Counter({joined: s, s+M: 64*d, s+D+17: 30*m, s+D: c-64*d-30*m})
    one = Counter({s+D+17: 21*m, s+D: g.B+12*d-3-int(main)+r-21*m})
    hist = Counter({joined: comb(s, 2), s+M: comb(64*d, 2)+s*64*d,
                    s+D+17: 1536*d*m+198*m*m-3*m+30*s*m})
    hist[s+D] = E+24*m+comb(s, 2)+s*c-hist.total()
    return int(main), both, one, one, hist


def minimum(g, deg, tally):
    d, D, M = g.d, g.D(), g.M
    assert set(deg) <= {D, D+17, M}
    for t, k in [(D, D+1), (D+1, 64*d+51*g.j*g.b), (M, 64*d), (M+1, 0)]:
        high = mask(x for x, dx in enumerate(deg) if dx >= t)
        values = [g.size(row & high) + g.supply[x] + int(deg[x] >= t)
                  for x, row in enumerate(g.rows)]
        # All supplies see the opposite 512d high labels. At higher
        # cutoffs the distinguished active count is zero.
        assert min(values) == k < 512*d
        assert all(values[g.main[i][p]] == k for i in (0, 1) for p in g.central(i))
        assert all(values[x] == k for p in g.central(2) for x in g.pair(p))
        tally["minimum bands"] += 1


def compare_rows(g, rows, deg, edge, ts, tally):
    a, b = edge
    common = rows[a] & rows[b]
    all_candidates = ts[0]+ts[1]
    for z in members(common):
        seen = 0
        for x in all_candidates:
            if rows[z] >> x & 1:
                seen |= rows[x]
        assert not common & ~seen
        assert all(sum(1 for t in side if not rows[z] >> t & 1) >= 3 for side in ts)
    tally["covered pairs"] += comb(g.size(common)+g.s, 2)
    for i in (0, 1):
        a, b = edge[i], edge[1-i]
        cand = ts[i]
        assert all(deg[x] == g.D() and not rows[a] >> x & 1 for x in cand)
        # Supplies from either part miss one entire kind of candidate.
        assert [g.side[x] for x in cand] == [0]*8+[1]*9
        own_pad = mask(g.low[i])
        for z in g.low[1-i]:
            k = z-g.low[1-i].start
            assert rows[b] >> z & 1
            L = rows[a] & rows[z] & ~(1 << b)
            assert not L & (own_pad | ~rows[b])
            expected = mask(g.main[1-i][p] for p in g.I if g.main[1-i][p] != b)
            expected |= rows[a] & mask(range(g.pref[i][k][0].start, g.pref[i][k][1].stop))
            assert expected == L
            x, y = cand[2*k:2*k+2]
            assert rows[z] >> x & rows[z] >> y & 1 and not rows[x] >> y & 1
            assert L & ~(rows[x] | rows[y]) == 0
            assert rows[x] & rows[y] & L == L & mask(g.main[1-i])
            # First row all columns. Second row the doubly covered ones.
            old = Counter()
            new = Counter()
            target = Counter()
            for u in members(L):
                old[min(deg[b], deg[u])] += 1
                for t in (x, y):
                    if rows[t] >> u & 1:
                        target[min(deg[t]+1, deg[u])] += 1
                new[min(deg[b]+1, deg[u])] += 1
                if rows[x] >> u & rows[y] >> u & 1:
                    new[min(deg[y]+1, deg[u])] += 1
            assert old == Counter({g.D(): L.bit_count()}) and target == new
            tally["private classes"] += 1
            tally["private labels"] += g.mass[z]
        assert not rows[b] & own_pad
        assert all(not rows[x] & own_pad for x in cand)
        assert all(not rows[a] >> x & 1 for x in ts[1-i][8:])
        # Concrete edges for (9). Supply neighbor w has index zero
        # on side one, beyond all ordinary degrees.
        x, y = cand[8], ts[1-i][8]
        t = next(u for u in g.main[i] if u != a and deg[u] == g.D())
        z = next(u for u in g.cyc[i][1] if rows[t] >> u & 1 and deg[u] == g.D())
        assert g.side[x] == 1 and g.supply[x] > 0 and g.supply[t] == 0
        assert len({a, b, x, y, z, t}) == 6
        assert not (rows[x] >> z | rows[x] >> y) & 1
        assert deg[x] == deg[y] == deg[z] == deg[t] == g.D()
        tally["switches"] += 1


class View:
    """The evaluated cutoffs keep every supply and S in every round.
    All selected thresholds below are residual after subtracting s.
    """
    def __init__(self, g):
        self.g = g
        self.rows = g.rows.copy()
        self.sup = g.supply.copy()
        self.weight = g.weight()
        self.deg = [g.degree(i) for i in range(len(g.mass))]
        self.all = (1 << len(g.mass))-1

    def apply(self, alive, t, k):
        g = self.g
        assert t <= g.M and k <= 166*g.d
        # S sees both supplies. The opposite supply has size 512d
        # and no supply-to-supply edge is ever removed here.
        if alive == self.all:
            degree = self.deg
        else:
            degree = [g.size(row & alive)+self.sup[i]
                      for i, row in enumerate(self.rows)]
        high = mask(x for x in members(alive) if degree[x] >= t)
        result = []
        for x in members(alive):
            if degree[x] >= g.H-1 and (
                    self.sup[x]+int(degree[x] >= t)+g.size(self.rows[x] & high) >= k):
                result.append(x)
        return mask(result)

    def retained(self, edge, alive):
        a, b = edge
        return (alive >> a & alive >> b & self.rows[a] >> b & 1) != 0


def rounds(g, old, now, edge, ts, m, tally):
    assert all(a <= b for a, b in zip(old.deg, now.deg))
    assert all(a <= b for a, b in zip(old.sup, now.sup))
    a, b = edge
    for x, (left, right) in enumerate(zip(old.rows, now.rows)):
        lost = (1 << b) if x == a else (1 << a) if x == b else 0
        assert left & ~right == lost
    for x, y, new in [(a, b, ts[0]), (b, a, ts[1])]:
        assert all(now.rows[x] >> u & 1 and now.deg[u] >= old.deg[y] for u in new)

    d, D = g.d, g.D()
    assert not now.retained(edge, now.all)
    controls = [(116*d-1, 64*d), (g.H-1, g.H)]
    for view in [old, now]:
        alive = view.all
        for t, k in controls:
            alive = view.apply(alive, t, k)
            assert alive == view.all
        assert view.weight > comb(g.s+g.H, 2)
    tally["old control false positives"] += 1

    for t, k in [(D+1, 64*d+51*m), (g.M, 64*d)]:
        for shift in [0, 1]:
            L, R = old.apply(old.all, t, k+shift), now.apply(now.all, t, k+shift)
            assert not L & ~R
            if shift:
                assert not old.retained(edge, L)
                tally["ordered"] += 1
            else:
                assert L == old.all and R == now.all
                tally["unchanged"] += 1
            # The second pass recomputes the degrees on the actual subgraphs.
            L2 = old.apply(L, D+1, 64*d+51*m+1)
            R2 = now.apply(R, D+1, 64*d+51*m+1)
            assert not L2 & ~R2 and not old.retained(edge, L2)
            tally["ordered after two"] += 1
            if L2 != L:
                tally["additional removals"] += 1
