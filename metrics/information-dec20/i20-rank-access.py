"""Backward suffix grouping with fresh samples only at original path prefixes."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil
from random import Random


def log_upper(x):
    return ceil(x).bit_length()


def tv(p, q):
    return sum((abs(p.get(x, 0)-q.get(x, 0)) for x in p.keys() | q.keys()), F(0))/2


def normalize(counts):
    mass = sum(counts.values())
    return {c: F(v, mass) for c, v in counts.items() if v}


def decode(weights, assignment):
    kernels = [Counter() for _ in range(max(assignment.values())+1)]
    for c, w in weights.items():
        kernels[assignment[c]][c] += w
    assert all(kernels)
    return [normalize(row) for row in kernels]


def group_pairs(pairs, D, tau):
    """Original and sibling compressed symbols. Missing letters map to zero."""
    counts = Counter()
    joint = Counter()
    for c, d in pairs:
        counts[c] += 1
        joint[c, d] += 1
    m = sum(counts.values())
    w = normalize(counts)
    gamma = tau/(4*D)
    def gram(c, d):
        return F(m*joint[c, d], counts[c]*counts[d])
    centers = []
    groups = {}
    for c in sorted(w):
        if w[c] < 2*gamma:
            continue
        scale = 1+gram(c, c)
        if scale > 1/tau**2:
            continue
        for j, d in enumerate(centers):
            dist2 = gram(c, c)+gram(d, d)-gram(c, d)-gram(d, c)
            if dist2 <= 4*tau**2*scale**2:
                groups[c] = j
                break
        else:
            groups[c] = len(centers)
            centers.append(c)
    for c in w:
        groups.setdefault(c, 0)
    return groups, decode(w, groups)


def swap(w, dist, k, tau):
    points = sorted(w)
    k = min(k, len(points))
    def result(S):
        h = {c: min(range(k), key=lambda i: (dist[c, S[i]], c != S[i], i))
             for c in points}
        return sum(w[c]*dist[c, S[h[c]]] for c in points), h
    centers = points[:k]
    value, h = result(centers)
    changes = 0
    while True:
        best = value
        for x in points:
            if x not in centers:
                for j in range(k):
                    trial = centers[:j]+[x]+centers[j+1:]
                    cost, assign = result(trial)
                    if cost < best:
                        best, new, newh = cost, trial, assign
        if value-best <= tau/k:
            return h, value, changes
        value, centers, h = best, new, newh
        changes += 1
        assert changes <= k/tau


def group_rows(rows, cap, tau):
    columns = {}
    for i, row in enumerate(rows):
        for c, v in row.items():
            if v:
                columns.setdefault(c, Counter())[i] = v
    w = normalize({c: sum(col.values()) for c, col in columns.items()})
    z = {c: normalize(col) for c, col in columns.items()}
    dist = {(c, d): tv(z[c], z[d]) for c in w for d in w}
    assignment, cost, _ = swap(w, dist, cap, tau)
    return assignment, decode(w, assignment)


def compress(y, maps):
    label = 0
    assert len(y) == len(maps)+1
    for a, h in zip(reversed(y[1:]), maps, strict=True):
        label = h.get((a, label), 0)
    return y[0], label


def budgets(n, q, r, eps, failure, robust=False):
    """Return exact integer counts without materializing the proof grid."""
    eps, failure = F(eps), F(failure)
    L = ceil((108 if robust else 16*(r+1))*n/eps)
    cap = (1+2*L)**(r-1) if robust else (1 if r == 1 else 2*(8*L)**(r-1))
    D = q*cap
    root = (D**2*L**2*log_upper(8*n*D/failure)+7)//8
    if robust:
        log_bound = (log_upper(8*n/failure)+D*log_upper(cap)
                     + D*cap*log_upper(D*L+1))
        m = (L**2*log_bound+1)//2
        R = (D**2*L**2*log_upper(8*n*m*D/failure)+7)//8
    else:
        tau = F(1, L)
        gamma = tau/(4*D)
        b = tau**2 * gamma**4/64
        m = ceil(log_upper(8*n*(D+D**2)/failure)/(2*b*b))
        R = 1
    return L, cap, m, R, root


def learn(original, n, q, r, eps, failure, robust=False, diagnostic=None):
    """original() gives (path, sibling), where sibling(t) only accepts a cut.
    Diagnostic overrides (L,cap,paths per cut,extra suffixes,root samples).
    """
    eps, failure = F(eps), F(failure)
    assert 0 < eps <= 1 and 0 < failure < 1 and min(n, q, r) >= 1
    L, cap, m, R, root = diagnostic or budgets(n, q, r, eps, failure, robust)
    tau = F(1, L)
    D = q*cap
    def batch(t):
        for _ in range(m):
            path, sibling = original()
            if robust:
                yield [sibling(t) for _ in range(R)]
            else:
                yield [path[t:], sibling(t)]
    # This entire transcript can be collected before forming any encoder.
    data = [list(batch(t)) for t in reversed(range(1, n))]
    roots = [original()[0] for _ in range(root)]
    maps = []
    kernels = []
    for layer in data:
        if robust:
            counts = [Counter(compress(y, maps) for y in row) for row in layer]
            h, decoder = group_rows(counts, cap, tau)
        else:
            pairs = ((compress(y, maps), compress(z, maps)) for y, z in layer)
            h, decoder = group_pairs(pairs, D, tau)
        if len(decoder) > cap:
            return [[{(0, 0): F(1)}] for _ in range(n)]
        maps.append(h)
        kernels.append(decoder)
    initial = normalize(Counter(compress(y, maps) for y in roots))
    return [[initial]]+kernels[::-1]


def check():
    # Integer ceiling regression. The former floating division lost eight
    # root samples here. Larger alphabets can also exceed float range.
    assert budgets(3, 2, 3, 1, F(1, 20), True) == (
        324, 421201, 540091672458893640, 819448159434404544, 270045416177246952)
    assert budgets(3, 2, 100, 1, F(1, 20), True)[-1] > 10**308
    def distribution(model):
        hist = {((), 0): F(1)}
        for layer in model:
            nxt = Counter()
            for (u, i), mass in hist.items():
                assert sum(layer[i].values()) == 1 and min(layer[i].values()) >= 0
                for (a, j), p in layer[i].items():
                    nxt[u+(a,), j] += mass*p
            hist = nxt
        assert all(j == 0 for _, j in hist)
        return {u: p for (u, j), p in hist.items()}

    # Every suffix has positive probability under either first bit.
    n = 5
    law = {w: F(3 if w[0] == w[-1] else 1, 64) for w in product(range(2), repeat=n)}
    assert sum(law.values()) == 1
    for robust, bounds in [(False, (16, 8, 25000, 1, 10000)),
                           (True, (16, 2, 100, 160, 10000))]:
        rng = Random(198)
        paths = 0
        calls = Counter()
        def original():
            nonlocal paths
            paths += 1
            pid = paths
            first = rng.getrandbits(1)
            def draw(t):
                last = first ^ int(rng.randrange(4) == 0)
                return tuple(rng.getrandbits(1) for _ in range(n-1-t))+(last,)
            def sibling(t):
                assert t == n-1-(pid-1)//bounds[2] and 1 <= t < n
                calls[pid] += 1
                assert calls[pid] <= bounds[3]
                return draw(t)
            return (first,)+draw(1), sibling
        model = learn(original, n, 2, 2, F(1, 4), F(1, 20), robust, bounds)
        err = tv(law, distribution(model))
        print("repeated" if robust else "single", paths, sum(calls.values()),
              "widths", list(map(len, model)), "TV", float(err))
        assert paths == (n-1)*bounds[2]+bounds[4]
        assert sum(calls.values()) == (n-1)*bounds[2]*bounds[3]
        assert err < F(1, 8)

    # Exercise rare, overlarge, and missing columns in the pair calculation.
    pairs = [(0, 0)]*999 + [(1, 1)]
    groups, decoder = group_pairs(pairs, 3, F(1, 32))
    assert groups[0] == groups[1] == groups.get(2, 0) and len(decoder) == 1
    groups, decoder = group_pairs(pairs, 64, F(1, 16))
    assert groups[0] == groups[1] and len(decoder) == 1
    # Weighted swaps on a line with coincident points. Check against optimum.
    values = [0, 0, 1, 3, 7, 8, 9, 10]
    w = normalize(dict(enumerate([1, 2, 2, 3, 7, 1, 9, 5])))
    d = {(i, j): F(abs(values[i]-values[j]), 10) for i in w for j in w}
    for k in range(1, len(w)+1):
        h, cost, changes = swap(w, d, k, F(1, 100))
        opt = min(sum(w[i]*min(d[i, j] for j in s) for i in w)
                  for s in combinations(w, k))
        assert cost <= 5*opt+F(1, 100) and len(set(h.values())) == k
        if k == 2:
            assert changes > 0
    # Empirical rows with a rare diagonal tail beyond rank one.
    rows = [{0: 999, i: 1} for i in range(1, 17)]
    h, decoder = group_rows(rows, 1, F(1, 100))
    actual = sum(tv(normalize(row), decoder[0]) for row in rows)/len(rows)
    assert actual == F(15, 16000)
    print("one-label diagonal tail loss", actual)
    # Rank-one approximation despite high squared posterior dispersion.
    k, h = 1024, F(1, 64)
    posterior = lambda j: {0: 1-h, j: h}
    mu = {0: 1-h, **{i: h/k for i in range(1, k+1)}}
    assert tv(posterior(1), mu) == h*(1-F(1, k))
    second = sum(v*v/mu[i] for i, v in posterior(1).items())
    assert second == 1+h*(k-1)
    assert sum((posterior(1).get(i, 0)-posterior(2).get(i, 0))**2/mu[i]
               for i in mu) == 2*h*k
    print("posterior second moment", second)


if __name__ == "__main__":
    check()
