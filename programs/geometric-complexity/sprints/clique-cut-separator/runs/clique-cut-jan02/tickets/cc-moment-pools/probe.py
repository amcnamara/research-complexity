"""Exact checks of a successful branch, including the missing-diagonal comparison."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt
from random import Random


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def independent(rows):
    basis = []
    for i, row in enumerate(rows):
        x = list(map(Q, row))
        for p, v in basis:
            x = [a-x[p]*b for a, b in zip(x, v)]
        if any(x):
            p = next(j for j, a in enumerate(x) if a)
            basis.append((p, [a/x[p] for a in x]))
            yield i


def inverse(rows):
    d = len(rows)
    a = [list(map(Q, row))+[Q(i == j) for j in range(d)] for i, row in enumerate(rows)]
    for p in range(d):
        r = next(j for j in range(p, d) if a[j][p])
        a[p], a[r] = a[r], a[p]
        a[p] = [v/a[p][p] for v in a[p]]
        for j in range(d):
            if j != p:
                a[j] = [u-a[j][p]*v for u, v in zip(a[j], a[p])]
    return [row[d:] for row in a]


def witness(profiles, layers):
    # Only the inclusion proof uses profiles to pick this list entry.
    cols = list(independent(zip(*profiles)))
    x = [tuple(v[i] for i in cols) for v in profiles]
    anchors = list(independent(x))
    d = len(anchors)
    while True:
        inv = list(zip(*inverse([x[i] for i in anchors])))
        coords = {w: tuple(dot(w, row) for row in inv) for w in set(x)}
        large = [(i, j) for i, w in enumerate(x) for j, a in enumerate(coords[w]) if abs(a) > 1]
        if not large:
            break
        i, j = large[0]
        anchors[j] = i
    states = [profiles[i] for i in anchors]
    forms = list(zip(*states))
    tests = list(independent([(*col, *(u*v for u in col for v in col)) for col in forms]))
    # The affine coefficients sum to one because each layer is one-hot.
    options = {}
    for w in product((0, 1), repeat=d):
        alpha = tuple(dot(w, row) for row in inv)
        if max(map(abs, alpha)) > 1 or sum(alpha) != 1:
            continue
        if any(dot(alpha, forms[j]) not in (0, 1) for j in tests):
            continue
        v = tuple(dot(alpha, form) for form in forms)
        assert set(v) <= {0, 1} and all(sum(v[i:i+3]) == 1 for i in range(0, 3*layers, 3))
        options[alpha] = v
    assert all(options[coords[w]] == v for w, v in zip(x, profiles))
    return anchors, options


def kernel(s):
    r, R = s+2, s**3
    n = 2*R-2*r-1
    a, b, c = Q(1, 3*r), Q(s, n), Q(s*(s-1), n*(n-1))
    return ((Q(1), a, b), (a, Q(0), a*b), (b, a*b, c))


def pool(p, s):
    n, d = len(p), isqrt(s)
    den = 4*n*n*d*n**(2*d)
    z = {(i, j): comb(n-2, s-2)*den + sum(((i+1)*(j+1))**l for l in range(1, d+1))
         for i, j in combinations(range(n), 2)}
    total = Q(sum(z.values()), comb(s, 2))
    h = [Q(sum(v for e, v in z.items() if i in e), s-1)/total for i in range(n)]
    return ({(p[i], p[j]): v/total for (i, j), v in z.items()}, dict(zip(p, h)))


def sample(s, perm, dust):
    R, r = s**3, s+2
    fixed = set(perm[:R-r+1])
    old = set(perm[R-r+1:R+2*r+1])
    rest = perm[R+2*r+1:]
    z, h = pool(rest, s)
    kind = [0 if i in fixed else 1 if i in old else 2 for i in range(3*R)]
    u = kernel(s)
    def pair(i, j):
        if kind[i] == kind[j] == 2:
            return z.get((i, j), z.get((j, i)))
        if kind[i] == 2 or kind[j] == 2:
            return (h[i] if i in h else h[j]) * (Q(1, 3*r) if 1 in (kind[i], kind[j]) else 1)
        return u[kind[i]][kind[j]]
    # Very small off-marker component with positive entries where old pairs were zero.
    mask = set(perm[1:R-r+1]+perm[R-r+1:R+1])
    assert len(mask) == R
    y = {(i, j): (1-dust)*pair(i, j)+dust*int({i, j} <= mask)
         for i, j in combinations(range(3*R), 2)}
    assert sum(y.values()) == comb(R, 2)
    if dust:
        e = tuple(sorted(perm[R-r+1:R-r+3]))
        assert y[e] == dust
    return kind, y


def sweep(lines, theta, tol):
    # A line is signed residual as a function of the one missing diagonal.
    # Find only the cell containing theta, as a check of full enumeration.
    signed = set(lines) | {(-a, -b) for a, b in lines}
    lo = hi = None
    for (m, c), (v, w) in combinations(signed, 2):
        if m == v:
            continue
        cross = (w-c)/(m-v)
        if cross <= theta and (lo is None or cross > lo):
            lo = cross
        if cross >= theta and (hi is None or cross < hi):
            hi = cross
    x = (lo+hi)/2 if lo is not None and hi is not None else (
        lo+1 if lo is not None else hi-1 if hi is not None else 0)
    def order(t):
        return sorted(signed, key=lambda line: (line[0]*t+line[1], line))
    assert order(x) == order(theta)
    size = sum(m*theta+c <= tol for m, c in signed)
    accepted = set(order(x)[:size])
    return [(m, c) in accepted and (-m, -c) in accepted for m, c in lines]


def trial(s, layouts, weights, dust=Q(), check_sweep=False, distinct=False):
    R = s**3
    labels = range(3*R)
    samples = [sample(s, a, dust) for a in layouts]
    def observed(i, j):
        return sum(w*z[min(i, j), max(i, j)] for w, (_, z) in zip(weights, samples))
    profiles = [tuple(int(k[i] == j) for k, _ in samples for j in range(3)) for i in labels]
    anchors, options = witness(profiles, len(samples))
    d = len(anchors)
    kernel3 = kernel(s)
    def ideal(v, w):
        return sum(q*kernel3[v[i:i+3].index(1)][w[i:i+3].index(1)]
                   for i, q in zip(range(0, len(v), 3), weights))
    y = {(i, j): observed(i, j) for i, j in combinations(labels, 2)}
    eps = max(abs(v-ideal(profiles[i], profiles[j])) for (i, j), v in y.items())
    gap = min(abs(ideal(u, u)+ideal(v, v)-2*ideal(u, v))
              for u, v in combinations(options.values(), 2))
    assert gap > 4*d*d*eps
    possible = {(i, a) for i in labels if i not in anchors for a in options}
    for p, x in enumerate(anchors):
        true = ideal(profiles[x], profiles[x])
        lines = {(i, a): (a[p], sum(c*observed(x, j) for c, j in zip(a, anchors) if j != x)
                           -observed(i, x)) for i, a in possible}
        if check_sweep:
            keep = sweep(list(lines.values()), true, d*eps)
            possible = {k for k, ok in zip(lines, keep) if ok}
        else:
            possible = {k for k, (m, c) in lines.items() if abs(m*true+c) <= d*eps}
    assert len(possible) == len(labels)-d and all(options[a] == profiles[i] for i, a in possible)
    h = [sum(v for e, v in y.items() if i in e)/(R-1) for i in labels]
    twins = sum(1 for i, j in combinations(labels, 2) if h[i] == h[j] and
                all(observed(i, t) == observed(j, t) for t in labels if t not in (i, j)))
    if distinct:
        assert twins == 0
    return d, len(options), twins, sum(h[i] == h[j] and profiles[i] != profiles[j]
                                     for i, j in combinations(labels, 2))


def strata(n=10, s=4):
    # Generate each endpoint column directly and compare every pair.
    d = isqrt(s)
    scale = 4*n*n*d*n**(2*d)
    pairs = list(combinations(range(n), 2))
    y = dict.fromkeys(pairs, Q())
    for e in pairs:
        bias = Q(sum(((e[0]+1)*(e[1]+1))**j for j in range(1, d+1)), scale)
        for status in product(range(2), repeat=2):
            j = sum(status)
            mass = Q(comb(n-2, s-j), len(pairs))+bias*[Q(s-2, s), -Q(s-2, s-1), Q(1)][j]
            assert mass > 0
            for u in pairs:
                if any(a in u and not keep for a, keep in zip(e, status)):
                    continue
                t = len(set(u)-set(e))
                y[u] += mass*Q(comb(s-j, t), comb(n-2, t))
    total = sum(y.values())/comb(s, 2)
    assert {e: v/total for e, v in y.items()} == pool(range(n), s)[0]
    return 4*len(pairs)


if __name__ == "__main__":
    print("uniform conditional columns", strata())
    s = 3
    R, r = s**3, s+2
    seq = list(range(3*R))
    cut = R+2*r+1
    disjoint = seq[cut:2*cut]+seq[:cut]+seq[2*cut:]
    same = [Q(1, 2)]*2
    print("markers in other pool", trial(3, [seq, disjoint], same, distinct=True))
    swap = seq[:]
    swap[0], swap[R-r+1] = swap[R-r+1], swap[0]
    ex = trial(3, [seq, swap], same, check_sweep=True)
    assert ex[-1] > 0
    print("singleton ambiguity", ex)
    print("tiny old pair", trial(3, [seq, disjoint], same, Q(1, 2**257)))
    rng = Random(27)
    for s, w in [(3, [1, 2]), (3, [1, 2, 3]), (4, [2, 5, 3])]:
        seq = list(range(3*s**3))
        print("independent", trial(s, [rng.sample(seq, len(seq)) for _ in w],
                                   [Q(v, sum(w)) for v in w]))
