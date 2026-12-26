"""Incident comparison (10)-(11), including the largest possible common set."""
from collections import Counter

from fixture import Fixture, mask, members


def check(g, side, p, q, tally):
    a, b = g.main[side][p], g.main[1-side][q]
    cand = g.new(side, p)
    assert g.degree(a) == g.degree(b) == g.D()
    pad = mask(g.low[side])
    own = mask(g.main[side])
    opposite = mask(g.main[1-side])
    prefix = mask(range(g.pref[0][0][0].start, g.pref[1][-1][1].stop))
    high = mask(x for x in range(len(g.rows)) if g.degree(x) > g.D())
    largest = g.rows[a] & ~(1 << b)
    assert not g.supply[a] and not g.supply[b]
    assert not pad & g.rows[b]
    assert all(not pad & g.rows[u] for u in cand)
    slack = []
    for u in members(largest):
        internal = g.size(g.rows[u] & largest)
        room = g.degree(u)-internal
        assert room >= 10
        if not (own >> u & 1):
            assert internal <= 180*g.d
            continue
        assert g.rows[u] >> a & 1 and not (largest >> a & 1)
        for bank in g.cyc[side]:
            assert g.rows[u] & mask(bank) & ~g.rows[a]
            tally["cyclic differences"] += 1
        if internal > 180*g.d:
            tally["violations of old cap"] += 1
        slack.append(room)
    tally["same-side rows"] += len(slack)
    if g.j:
        tally["advanced rows"] += (largest & own & high).bit_count()

    def incident(z):
        L = largest if z is None else largest & g.rows[z]
        L0 = L & ~pad
        assert g.size(L0) <= 116*g.d
        visible = (1 << len(g.rows))-1 if z is None else g.rows[z]
        if z is None or z in g.main[side] or z in g.main[1-side]:
            T = [u for u in cand[:8] if visible >> u & 1]
            assert len(T) == (4 if z in g.main[side] else 8)
        elif z in g.low[1-side]:
            T = [u for u in cand[:8] if visible >> u & 1]
            assert len(T) == 2
        elif (prefix >> z & 1) or z in g.C:
            assert not ((own | opposite) >> z & 1)
            omit = next((i for i, R in enumerate(g.rem) if z in R), 3)
            T = [u for i, u in enumerate(cand[8:16]) if i % 4 != omit]
            assert len(T) == 6
        else:
            assert any(z in bank for bank in g.cyc[1-side])
            T = cand[:8]
        k = len(T)
        chosen = mask(T)
        assert not chosen & ~visible and not chosen & g.rows[a]
        assert all(not chosen & g.rows[u] and g.degree(u) == g.D() for u in T)
        assert not chosen & L
        need = g.size(g.rows[b] & L0)
        bounds = []
        for col in (L0 & ~high, L0 & high):
            h = g.size(col)
            total = sum(g.size(col & g.rows[u]) for u in T)
            bounds.append((max(0, total-(k-1)*h), min(h, total)))
        (l0, u0), (l1, u1) = bounds
        n0 = max(l0, need-u1)
        assert l0 <= n0 <= u0 and l1 <= need-n0 <= u1
        tally["split "+str(k)] += 1
        tally["labels"] += g.s if z is None else g.mass[z]

    incident(None)
    for z in members(g.rows[b] & ~(1 << a)):
        incident(z)
    return min(slack)


if __name__ == "__main__":
    totals = Counter()
    for d, steps, odd in [(48, 1, 0), (96, 2, 1)]:
        g = Fixture(d, 1, steps, odd, 37)
        rooms = []
        while g.r <= g.r1:
            for j in range(steps):
                seq = [g.central(i) for i in range(3)]
                p, q = seq[0][0], seq[1][-1]
                rooms.append(check(g, 0, p, q, totals))
                rooms.append(check(g, 1, q, p, totals))
                g.step([[p], [q], [seq[2][0]]])
            g.complete()
        print(d, "orientations", len(rooms), "least slack", min(rooms), flush=True)
    assert totals["violations of old cap"] and totals["advanced rows"]
    print(dict(sorted(totals.items())))
