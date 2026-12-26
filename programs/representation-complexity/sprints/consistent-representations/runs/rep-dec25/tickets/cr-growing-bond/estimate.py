"""Rational controls for estimate.md. Run python3 -B estimate.py."""
from fractions import Fraction as F
from itertools import product
from math import prod
from collections import defaultdict


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def scale(x, s):
    return [v/s for v in x]


def unit(x):
    return scale(x, sum(x) or F(1))


def energy(p, x):
    return dot(p, [t*t for t in x])


def transfer(rows, p, a, x, k):
    # Every term is an explicit nonnegative weight times a square.
    y = [dot(row, x) for row in rows]
    out = []
    for w, b, t in zip(rows, p, y):
        assert sum(w) <= 1
        out.append(b*(1-sum(w))*t*t)
        out.extend(b*c*(f-t)**2 for c, f in zip(w, x))
    for j, mass in enumerate(a):
        slack = k*k*mass - sum(b*w[j] for w, b in zip(rows, p))
        assert slack >= 0
        out.append(slack*x[j]**2)
    assert min(out) >= 0 and sum(out) == k*k*energy(a, x)-energy(p, y)
    return scale(y, k), sum(out)/(k*k)


def correction(v, left, right, pi, w, k, delta):
    a, x, h = left
    b, y, t = right
    lam = 1+delta
    height = delta+lam*(h+t)+k*h*t
    assert 0 < height < 1
    pairs = list(product(range(len(a)), range(len(b))))
    rows_l = [[sum(s for s, (j, _) in zip(row, pairs) if j == z)
               for z in range(len(a))] for row in w]
    rows_r = [[sum(s for s, (_, j) in zip(row, pairs) if j == z)
               for z in range(len(b))] for row in w]
    for marg, prior in ((rows_l, a), (rows_r, b)):
        for j, base in enumerate(prior):
            assert sum(t*w[j] for t, w in zip(pi, marg)) <= lam*base
    one, two, three = (transfer(rows_l, pi, a, x, lam),
                       transfer(rows_r, pi, b, y, lam),
                       transfer(w, pi, [a[i]*b[j] for i, j in pairs],
                                [x[i]*y[j] for i, j in pairs], k))
    intercept = [(1-sum(row))/delta if any(row) else F(0) for row in w]
    assert all(0 <= z <= 1 for z in intercept)
    weights = scale([delta, lam*h, lam*t, k*h*t], height)
    assert sum(weights) == 1
    terms = [intercept, one[0], two[0], [-u for u in three[0]]]
    z = [dot(weights, column) for column in zip(*terms)]
    assert z == scale(v, height)
    gap = dot(weights, [1-energy(pi, intercept), one[1], two[1], three[1]])
    gap += sum(c*energy(pi, [r-s for r, s in zip(vec, z)])
               for c, vec in zip(weights, terms))
    X, Y, Z = energy(a, x), energy(b, y), energy(pi, z)
    observations = [F(1), X, Y, X*Y]
    H = dot(weights, observations)
    assert gap == H-Z and gap >= 0
    local = gap*(H+Z)+dot(weights, [(obs-H)**2 for obs in observations])
    _, c, d, e = weights
    assert local+(c+e*Y*Y)*(1-X*X)+(d+e)*(1-Y*Y) == 1-Z*Z
    return (pi, z, height), local, c+e*Y*Y, d+e


def check(mode):
    dense = mode == 'dense'
    n, r, k = 5, 3, 3 if dense else 1024
    delta = F(1, 2*n*k)
    tree = {5: (0, 1), 6: (2, 3), 7: (6, 4), 8: (5, 7)}
    root = 8
    sites = range(n)
    hidden = range(r)

    def leaf(i, t):
        if dense:
            return [F(1+((i+2*j+t*(j+1)) % 5)) for j in hidden]
        if i == 0 and t == 0:
            return [F(0)]*r
        return [F(j == (i+t) % r or (j == 1 and t == 1)) for j in hidden]

    def entry(v, i, j, l):
        if dense:
            return 1+F((i*7+j*j+v+l*5+i*l+j*l) % 9, 2000)
        if v == root:
            return F(j == l)
        return F(i == (j+l) % r or (i == j and l != 0))

    table = {v: [(i, j, l, entry(v, i, j, l))
                 for i, j, l in product(range(1 if v == root else r), hidden, hidden)]
             for v in tree}

    def apply(v, u, w):
        ans = [F(0)]*(1 if v == root else r)
        for i, j, l, val in table[v]:
            ans[i] += val*u[j]*w[l]
        return ans

    def marg(v, parent, other, first):
        ans = [F(0)]*r
        for i, j, l, val in table[v]:
            a, b = (j, l) if first else (l, j)
            ans[a] += parent[i]*val*other[b]
        return ans

    def rounded(s):
        grid = 8*n*k*2**20
        return unit([F(-(-u*grid//1), grid) if u else F(0) for u in s])

    def label(s, default):
        # Dense control forgets all internal inputs. Sparse control rounds
        # local directions, preserving zeros and checking the ratio directly.
        p = default if dense else rounded(unit(s))
        assert [bool(z) for z in p] == [bool(z) for z in s]
        ratios = [z/t for z, t in zip(s, p) if t]
        assert not ratios or max(ratios) <= (1+delta)*min(ratios)
        return p

    defaults = {i: unit(leaf(i, 0)) for i in sites}
    for v, (u, w) in tree.items():
        defaults[v] = unit(apply(v, defaults[u], defaults[w]))
    context = {root: [F(1)]}
    for v, (u, w) in reversed(tree.items()):
        for z, sibling in ((u, w), (w, u)):
            context[z] = unit(marg(v, context[v], defaults[sibling], z == u))

    inactive = corrections = 0
    labels = defaultdict(set)
    for word in product((0, 1), repeat=n):
        g = {i: leaf(i, word[i]) for i in sites}
        p = {i: unit(g[i]) for i in sites}
        scale_at = {i: sum(g[i]) or F(1) for i in sites}
        raw = {}
        for v, (u, w) in tree.items():
            g[v] = apply(v, g[u], g[w])
            raw[v] = apply(v, p[u], p[w])
            p[v] = label(raw[v], defaults[v])
            scale_at[v] = max((s/t for s, t in zip(raw[v], p[v]) if t), default=F(1))
        if not any(p[root]):
            assert not any(g[root])
            inactive += 1
            continue
        q = {root: [F(1)]}
        for v, (u, w) in reversed(tree.items()):
            q[u] = label(marg(v, q[v], p[w], True), context[u])
            q[w] = label(marg(v, q[v], p[u], False), context[w])
        pi = {v: unit([a*b for a, b in zip(p[v], q[v])]) for v in p}
        assert all(sum(m) == 1 for m in pi.values())
        for v in p:
            labels[v].add((tuple(p[v]), tuple(q[v])))
        msg = {i: (pi[i], [F(0)]*r, F(0)) for i in sites}
        factor = dict(scale_at)
        slots = {i: [F(1)] for i in sites}
        for v, (u, w) in tree.items():
            factor[v] *= factor[u]*factor[w]
            rows = [[F(0)]*(r*r) for _ in p[v]]
            for i, j, l, val in table[v]:
                if p[v][i]:
                    rows[i][r*j+l] = val*p[u][j]*p[w][l]/(scale_at[v]*p[v][i])
            dev = [1-y/(factor[v]*t) if t else F(0) for y, t in zip(g[v], p[v])]
            msg[v], local, first, second = correction(dev, msg[u], msg[w], pi[v],
                                                       rows, k, delta)
            slots[v] = [local]+[first*s for s in slots[u]]+[second*s for s in slots[w]]
            corrections += int(local > 0)
        _, (z,), h = msg[root]
        mass = 1-h+h*(2*(1-z)**2+(1-z*z)**2+sum(slots[root]))/4
        assert mass*factor[root] == g[root][0]
    print(mode, 2**n, 'words', inactive, 'zeros', corrections, 'positive local losses',
          max(map(len, labels.values())), 'distinct label pairs at a cut')


if __name__ == '__main__':
    check('dense')
    check('unit')
