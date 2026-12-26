"""Structural checks on the prescribed schedules and all twenty block types."""
from collections import Counter
from copy import copy
from itertools import product
from math import comb
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
root = next(p for p in here.parents if (p/"research/board.py").exists())
prev = here.parent/"sim-rank-recompute"
revision = "130336b17eb41dca57a89066423c218affb3a764"
for name in ("fixture.py", "observations.py"):
    path = prev/name
    assert path.read_bytes() == subprocess.check_output(
        ["git", "show", revision+":"+str(path.relative_to(root))], cwd=root)
sys.path.insert(0, str(prev))
from fixture import Fixture, mask, members
from observations import data, fixed


def attach(g):
    # Bit rows over old nonsupply labels. Both supplies see every block.
    d = g.d
    allrows = (1 << len(g.rows))-1
    rest = allrows
    neutral = 0
    for side in range(2):
        for L in g.cyc[side]:
            neutral |= mask(L)
    rest &= ~neutral
    for side in range(4):
        rest &= ~mask(g.main[side])
        for lists in g.pref[side]:
            for f in lists:
                rest &= ~mask(f)
    for x in g.rem+g.stat:
        rest &= ~mask(x)
    blocks = []
    for i, alpha, beta, gamma in product(range(2), repeat=4):
        row = mask(g.main[i]) | mask(g.main[2+i])
        for r in range(4):
            for j in range(4):
                row |= mask(g.pref[j][r][alpha ^ (r % 2)])
            if r % 2 == gamma:
                row |= mask(g.rem[r]) | mask(g.stat[r])
        for j, L in enumerate(g.cyc[i]):
            if j//4 % 2 == beta:
                row |= mask(L)
        if not gamma:
            row |= rest
        blocks.append(row)
    blocks += [neutral]*4
    deg = [g.size(row)+1024*d+160*d for row in blocks]
    assert deg[:8] == deg[8:16]
    incident = [0]*len(g.rows)
    for i, row in enumerate(blocks):
        for x in members(row):
            incident[x] |= 1 << i
    assert all(x.bit_count() == 8 for x in incident)
    supply = [mask(x for x, y in enumerate(g.side) if y == j and x not in g.fixed)
              for j in (0, 1)]
    shared = {}
    exceptional = []
    for x, ix in enumerate(incident):
        if ix not in shared:
            u = 0
            for j in members(ix):
                u |= blocks[j]
            shared[ix] = u
        allowed = shared[ix]
        if x not in g.fixed:
            allowed |= supply[g.side[x]]
        other = 0
        for i, A in enumerate(g.main):
            if x in A:
                other = mask(g.main[i ^ 1])
        exceptional.append((allowed, other))
    return blocks, deg, exceptional


def coverage(g, rows, exceptional, c, tally):
    # Filter all old active rows by the joint block and supply masks.
    # Directly count support of each remaining edge.
    assert c < 80*g.d
    for x, (allowed, other) in enumerate(exceptional):
        if x not in g.fixed:
            assert g.supply[x] >= 166*g.d
        assert g.degree(x)+1920*g.d-1 >= c
        unresolved = rows[x] & ~allowed
        assert not unresolved & ~other
        for y in members(unresolved):
            if x < y:
                assert g.size(rows[x] & rows[y]) >= c
                tally["cross edges"] += 1
    tally["snapshots"] += 1


def incident(g, i, p, q, blocks, tally):
    a, b = g.main[i][p], g.main[1-i][q]
    ts = g.new(i, p)
    cand = mask(ts)
    pad = mask(g.low[i])
    # All possible boundary choices for old observers. The cyclic
    # comparison uses the first two lists of each nonomitted group.
    choices = [ts[:8], ts[:8:2], ts[1:8:2]]
    choices += [ts[2*j:2*j+2] for j in range(4)]
    choices += [[u for j, u in enumerate(ts[8:16]) if j % 4 != r] for r in range(4)]
    for row in blocks:
        if not row >> b & 1:
            assert (cand & ~row).bit_count() >= 3
        if row >> a & 1:
            assert not row >> b & 1
            for T in choices:
                assert mask(T) & ~row
                tally["added columns"] += 1
        if not row >> b & 1:
            continue
        assert not row >> a & 1
        L = g.rows[a] & row & ~(1 << b)
        T = [u for u in ts[:8] if row >> u & 1]
        assert len(T) == 4 and not mask(T) & g.rows[a]
        union, inter = 0, L
        for t in T:
            assert not g.rows[t] & (pad | mask(T))
            union |= g.rows[t]
            inter &= g.rows[t]
        assert not L & g.rows[b] & ~union
        assert not inter & ~g.rows[b]
        tally["new observers"] += 1


def lifted(g, pair, block_degree, side, ref):
    delta = 1920*g.d
    v = copy(g)
    v.A += 4800*g.d
    dg = [g.degree(x)+delta for x in range(len(g.rows))]
    got = data(v, g.rows, dg, pair)
    # New blocks are exclusive. They are absent from the induced histogram.
    old = fixed(g, ref)
    joined = g.s-1+g.A

    def shift(c):
        return Counter({x+(4800*g.d if x == joined else delta): k for x, k in c.items()})

    def extra(j):
        return Counter({g.s+x: 240*g.d*k for x, k in Counter(
            block_degree[8*j:8*j+8]).items()})
    ans = (got[0], got[1], got[2]+extra(side), got[3]+extra(1-side), got[4])
    assert ans == (old[0], shift(old[1]), shift(old[2])+extra(0),
                   shift(old[3])+extra(1), shift(old[4]))
    return ans


def run(d, odd, steps):
    g = Fixture(d, 1, steps, odd, 17)
    g.v = 32768*d+odd
    g.s = (g.v+1)//2-g.H
    g.start = g.weight()
    g.sync()
    blocks, block_degree, exceptional = attach(g)
    tally = Counter()
    s, h = g.s, g.s+g.H
    z = g.H-2
    target = comb(h, 2)+s*z+comb(z, 2)-1+2*d*(s+z)
    assert comb(s, 2)+240*d*s > target
    assert comb(s, 2)+80*d*s >= comb(h-2, 2)
    while g.r <= g.r1:
        c = g.H-2+8*(d+1+2*g.r)
        for j in range(steps):
            p, q, t = g.central(0)[0], g.central(1)[-1], g.central(2)[j % 2]
            a, b = g.main[0][p], g.main[1][q]
            u, w = g.pair(t)
            old = g.rows.copy()
            coverage(g, old, exceptional, c, tally)
            incident(g, 0, p, q, blocks, tally)
            incident(g, 1, q, p, blocks, tally)
            U = lifted(g, (a, b), block_degree, 0, True)
            V = lifted(g, (w, u), block_degree, 1, False)
            assert U[1] == V[1] and U[4] == V[4]
            assert U[1].total() == s+c
            common = old[a] & old[b]
            for candidates in (g.new(0, p), g.new(1, q)):
                hits = 0
                for x in candidates:
                    hits |= old[x]
                assert not common & ~hits
            g.step([[p], [q], [t]])
            g.remove(a, b)
            coverage(g, g.rows, exceptional, c, tally)
            for x, row in enumerate(old):
                loss = (1 << b) if x == a else (1 << a) if x == b else 0
                assert row & ~g.rows[x] == loss
            for x in (a, b):
                for y in members(common):
                    assert g.size(g.rows[x] & g.rows[y]) >= g.size(old[x] & old[y])
                    tally["incident supports"] += 1
            assert g.rows[u] >> w & 1
            dg = [g.degree(x)+1920*d for x in range(len(g.rows))]
            now = copy(g)
            now.A += 4800*d
            pair = data(now, g.rows, dg, (u, w))
            assert pair[1].total() == s+c+16
            assert pair[4].total() >= max(comb(h-2, 2), U[4].total())
            g.add(a, b)
            dg[a] += 1
            dg[b] += 1
            assert pair == data(now, g.rows, dg, (u, w))
            tally["partners"] += 1
        g.complete()
    print(g.v, dict(sorted(tally.items())), flush=True)


if __name__ == "__main__":
    for cfg in [(48, 0, 1), (96, 1, 2)]:
        run(*cfg)
