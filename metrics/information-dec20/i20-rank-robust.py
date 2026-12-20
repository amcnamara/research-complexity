"""Conditional learner for unknown approximate cut fits, using rational arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor, isqrt
from pathlib import Path
from random import Random
from runpy import run_path

helpers = run_path(str(Path(__file__).with_name("i20-rank-samples.py")))
geometry = run_path(str(Path(__file__).with_name("i20-rank-search.py")))
log_upper, empirical = helpers["log_upper"], helpers["empirical"]


def distance(profile, i, anchors, x, B):
    return sum(mult*abs(z[i]-sum(w*z[j] for j, w in zip(anchors, x, strict=True)))
               for z, mult in profile.items()) / (2*B)


def continuation(profile, i, costs, B, tau, iterations=None):
    js = range(len(costs))
    size = len(next(iter(profile)))
    def value(x):
        return distance(profile, i, js, x, B) + sum(c*w for c, w in zip(costs, x))
    if len(js) == 1:
        return value([F(1)]), [F(1)]
    if len(js) == 2:
        breaks = {F(0), F(1)}
        for z in profile:
            if z[0] != z[1]:
                t = (z[i]-z[1])/(z[0]-z[1])
                if 0 < t < 1:
                    breaks.add(t)
        return min((value([t, 1-t]), [t, 1-t]) for t in breaks)
    step = tau/(4*size**3)
    x = [F(1, len(js))]*len(js)
    best = (value(x), x)
    for _ in range(iterations or ceil(8*size**3/tau**2)):
        best = min(best, (value(x), x))
        if not best[0]:
            break
        g = list(costs)
        for z, count in profile.items():
            sign = helpers["sign"](sum(z[j]*x[j] for j in js)-z[i])
            for j in js:
                g[j] += z[j]*count*sign/(2*B)
        x = helpers["project"]([x[j]-step*g[j] for j in js])
    return best


def proxies(profile, B, r, tau):
    """Grid fit by signed combinations. Skip affine stretches in one dimension."""
    m = len(next(iter(profile)))
    mesh = tau/r
    cap = int(3/tau/mesh)
    def choices(i, anchor):
        k = len(anchor)
        if k == 2:
            p, q = anchor
            grid = {-cap, cap}
            for z in profile:
                if z[p] != z[q]:
                    pos = (z[i]-z[q])/(z[p]-z[q])/mesh
                    if abs(pos) <= cap:
                        grid.update([floor(pos), ceil(pos)])
            for j in sorted(grid):
                yield (j*mesh, 1-j*mesh)
        else:
            for js in product(range(-cap, cap+1), repeat=k-1):
                yield tuple(j*mesh for j in js)+(1-sum(js)*mesh,)
    best = None
    for k in range(1, min(m, r)+1):
        for anchor in combinations(range(m), k):
            entries = [min((distance(profile, i, anchor, x, B)+tau, x)
                           for x in choices(i, anchor)) for i in range(m)]
            score = sum(e[0] for e in entries)
            if best is None or score < best[0]:
                best = (score, anchor, entries)
    return best[1:]


def select(profile, B, r, tau, costs):
    _, entries = proxies(profile, B, r, tau)
    if max(u for u, x in entries) > 2:
        return []
    points = [x+(u+c,) for (u, x), c in zip(entries, costs, strict=True)]
    return geometry["choose"](geometry["chart"](points), tau/5)


def learn(oracle, n, q, r, eps, failure, diagnostic=None):
    """Diagnostic can override (m,K0,B,K,iterations), without confidence bounds."""
    eps, failure = F(eps), F(failure)
    assert 0 < eps <= 1 and 0 < failure < 1 and min(n, q, r) >= 1
    L = ceil((4*r+24)*n/eps)
    tau, A = F(1, L), 8*r*L
    W = 2*r*(1+2*(1+isqrt(5*r*L)))**(r-1)
    m = W*L
    while 2*(m-W)*tau**2 < log_upper(10*n*(1+m*(L+1))**W/failure):
        m *= 2
    k0 = ceil(q*q*log_upper(20*n*m*q/failure)/(8*tau**2))
    rounds = None
    if diagnostic:
        m, k0, _, _, rounds = diagnostic

    def measure(pool):
        l = len(pool)
        K = 16*l*l*A*A*n*n*q*L*L
        B = 2*l*A*A*L*L*log_upper(20*n*(1+8*A*l*L)**l/failure)
        if diagnostic:
            B, K = diagnostic[2:4]
        return empirical(oracle, pool, B, K), B

    labels, costs, kernels = [], [], []
    for t in reversed(range(n)):
        names = [oracle(())[:t] for _ in range(m)] if t else [()]
        rows = [{} for _ in names]
        totals = [F(0) for _ in names]
        pool = list(labels)
        observed = []
        for i, u in enumerate(names):
            counts = Counter(oracle(u)[0] for _ in range(k0))
            for a, c in sorted(counts.items()):
                observed.append((i, a, F(c, k0), len(pool)))
                pool.append(u+(a,))
        if labels:
            profile, B = measure(pool)
        for i, a, p, index in observed:
            if labels:
                f, x = continuation(profile, index, costs, B, tau, rounds)
                totals[i] += p*min(1, f+tau)
            else:
                x = [F(1)]
            rows[i].update({(a, j): p*w for j, w in enumerate(x) if w})
        candidate = [min(F(1), tau*ceil((v+tau)/tau)) for v in totals]
        ids = select(*measure(names), r, tau, candidate) if t else [0]
        if not ids or len(ids) > W:
            return [[{(0, 0): F(1)}] for _ in range(n)]
        labels = [names[i] for i in ids]
        costs = [candidate[i] for i in ids]
        kernels.append([rows[i] for i in ids])
    return kernels[::-1]


def propagate(kernels):
    live = {((), 0): F(1)}
    for layer in kernels:
        out = Counter()
        for (w, i), p in live.items():
            assert sum(layer[i].values()) == 1 and min(layer[i].values()) >= 0
            for (a, j), z in layer[i].items():
                out[w+(a,), j] += p*z
        live = out
    assert all(i == 0 for w, i in live)
    return {w: p for (w, i), p in live.items()}


def tv(p, q):
    return sum(abs(p.get(w, 0)-q.get(w, 0)) for w in p.keys() | q.keys())/2


def check():
    tau = F(1, 100)
    # Exact profiles ordered R,C,D,W with a high continuation cost at R.
    # Last-bit means 0,0,1,1/3; factor out identical fair bits.
    z0 = (F(3, 8), F(3, 8), F(0), F(1, 4))
    z1 = (F(0), F(0), F(3, 4), F(1, 4))
    profile = Counter({z0: 8, z1: 4})
    costs = [F(1), F(0), F(0), F(0)]
    anchors, entries = proxies(profile, 3, 2, tau)
    assert max(u for u, x in entries) == tau
    ids = select(profile, 3, 2, tau, costs)
    assert 1 in ids and 2 in ids
    for i, want in enumerate(([1, 0], [1, 0], [0, 1], [F(2, 3), F(1, 3)])):
        small = Counter({(z[1], z[2], z[i]): mult for z, mult in profile.items()})
        assert continuation(small, 2, costs[1:3], 3, tau) == (0, want)
    same = Counter({(F(1, 3),)*3: 3})
    assert continuation(same, 2, costs[:2], 1, tau) == (0, [0, 1])
    multi = Counter({(F(1, 4),)*4: 4})
    assert continuation(multi, 3, costs[:3], 1, F(1, 2), 600)[0] == 0
    print("priced tie", ids, "anchors", anchors)

    # Sample-only diagnostics. No fit rows or cost values are provided.
    h = F(1, 2**30)
    rng = Random(432)
    calls = 0
    def tie(w):
        nonlocal calls
        calls += 1
        assert len(w) <= 7 and all(x in (0, 1) for x in w[1:])
        a = w[0] if w else max(0, 4-rng.randrange(1, 2**30+1))
        assert 0 <= a < 4
        end = int(a == 2 or (a == 3 and not rng.randrange(3)))
        return ((a,) if not w else ()) + tuple(rng.randrange(2) for _ in
                   range(7-max(1, len(w)))) + (end,)
    law = {(a,)+w+(v,): mass*(p if v else 1-p)/64
           for a, (mass, p) in enumerate(zip([1-3*h, h, h, h], [0, 0, 1, F(1, 3)]))
           for w in product(range(2), repeat=6) for v in range(2)}
    model = learn(tie, 8, 4, 2, F(1, 2), F(1, 10), (3, 2000, 3, 16, 10))
    err = tv(law, propagate(model))
    print("rare", calls, "widths", list(map(len, model)), "TV", float(err))
    assert err < F(1, 4)
    size = 64
    target = {(0, 0, 0): 1-h}
    target.update({(1, j, j): h/size for j in range(1, size+1)})
    calls = 0
    def hidden(w):
        nonlocal calls
        calls += 1
        assert len(w) < 3 and w == (0,)*len(w)
        return (0,)*(3-len(w))
    model = learn(hidden, 3, size+1, 1, F(1, 2), F(1, 10), (4, 20, 2, 4, 6))
    err = tv(target, propagate(model))
    assert err == h and calls*h < F(1, 1000)
    print("unseen flag", calls, "rank", size+1, "TV", err)


if __name__ == "__main__":
    check()
