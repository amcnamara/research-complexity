"""Exact checks on the inherited one-bit, three-leaf patch, including
both center executions, the signed mixture, and the common preimage shift.
"""
from fractions import Fraction as F
from pathlib import Path
from random import Random
import sys

# The unchanged, published arithmetic for the two retractions and probes.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ir-internal"))
from simplex_check import (A, B, BASE, D, DA, DB, FIX, H, MIX, P, Wire,
                           count, d, pairs, raw, ray, retract, scores,
                           square, z, zero)

aux = ((z, z), (1, z))
ret = [i for i in raw if i[1] < z]
single = (3, 3)
price = ray()


def run(w0, u):
    count[:] = [0, 0]
    q0, q1 = square(0), square(1)
    w = {i: Wire([w0[i], q0[i], q1[i]]+[u[i]]*5) for i in raw}
    a = -w[z, z]-w[0, z]
    left = H(a)
    right = left-a
    w = retract(retract(w, 0), 1)
    assert all(w[i][A:] == (0, 0)+(u[i],)*5 for i in raw)
    for i in aux:
        w[i] = Wire(w[i][:3]+(-max(0, F(u[single], 3)),)*5)
    t = F(1, 3)*w[single]
    tol = F(1, 16*D)*t
    err = [w[i]-price[i]*t for i in raw]
    margin = H(t-16*sum((H(x-tol)+H(-x-tol) for x in err), zero))
    shrunk = {}
    for i in raw:
        radius = (F(4, 3) if i in aux else 4)*margin
        shrunk[i] = H(w[i]-radius)-H(-w[i]-radius)
    assert all(v[A] == v[B] == 0 for v in shrunk.values())
    fallback = Wire(max(scores(shrunk, j)) for j in range(8))-(4*D)*margin
    x, y, v = [w[i, i]+w[j, j]+w[i, j] for i, j in pairs]

    def double(g):
        before = count[1]
        h = H(H(g+left)-left+right)-right
        assert count[1]-before == 2
        assert h[MIX] == g[MIX]
        return Wire(h[:FIX]+(max(0, g[FIX]),))

    p = v+double(y-v)
    # Include the fallback as the fourth choice at the root.
    p = fallback+double(p-fallback)
    extra = double(x-p)
    gap = p-x-2*extra+H(extra-left)
    active = p[BASE]-x[BASE]
    assert gap[DA] == active-2*max(-active, 0)
    assert gap[DB] == gap[BASE] == active-max(-active, 0)
    assert gap[MIX] == 3*(y[MIX]-x[MIX])
    # Supply just the ordinary inner maxima. The final gap omits both
    # inactive terms, not merely their old values on the old sign pattern.
    out = x+H(Wire(gap[:FIX]+(p[FIX]-x[FIX],)))
    assert count[0] == 6*d+4*D+3+3+4
    assert out[P] == max(scores({i: (w0[i],) for i in raw}, P))
    truth = max(scores({i: (u[i],) for i in raw}, P))
    assert all(out[j] == truth for j in (BASE, DA, DB, FIX))
    return out[MIX] != truth, gap[DA] != gap[DB], margin[P] > 0, margin[FIX] > 0


def lift(u):
    return {i: u[i] if i in ret else -max(0, F(u[single], 3)) if i in aux else 0
            for i in raw}


def preimage(u):
    def shifted(a):
        return lift({i: u[i]+a*((u[i] > 0)-(u[i] < 0)) for i in ret})

    def forms(a):
        w = shifted(a)
        t = w[single]/3
        return [s*(w[i]-t*price[i])-t/(16*D) for i in raw for s in (-1, 1)]

    def diff(a):
        d0 = shifted(a)[single]/3-16*sum(max(0, x) for x in forms(a))
        return 4*d0-a

    # The forms are affine in the common shift since the signs do not change.
    end = F(max(1, u[single]))
    assert diff(end) < 0
    a = F(0)
    if diff(a) > 0:
        breaks = {a, end}
        for x, y in zip(forms(a), forms(end)):
            if x*y < 0:
                breaks.add(end*x/(x-y))
        cuts = sorted(breaks)
        for l, r in zip(cuts, cuts[1:]):
            vl, vr = diff(l), diff(r)
            if vl > 0 and vr <= 0:
                a = l+(r-l)*vl/(vl-vr)
                break
        assert diff(a) == 0 and a > 0
    assert max(0, diff(a)+a) == a
    w = shifted(a)
    for i, x in lift(u).items():
        t = a/3 if i in aux else a
        assert max(0, w[i]-t)-max(0, -w[i]-t) == x
    return a > 0


if __name__ == "__main__":
    rng = Random(580)
    stats = []
    for j in range(90):
        u = {i: rng.randint(-5, 5) if i in ret else 0 for i in raw}
        w = {i: rng.randint(-5, 5) for i in raw}
        if j % 3 == 0:
            w = price.copy()
            u = {i: w[i] if i in ret else 0 for i in raw}
            u[pairs[(j//3) % 3]] += F(1, 32*D)
        elif j % 3 == 1:
            w = {i: square(j % 2)[i]+F(w[i], 100000) for i in raw}
        stats.append((*run(w, u), preimage(u)))
    print("trials, mixed errors, changed inactive gaps, parent and child patches, positive shifts",
          len(stats), *map(sum, zip(*stats)))
    print("wrapper, unique hits", *count)
