"""Exact finite controls for the whole-word discriminator reduction, no training oracle."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def bitwords(n):
    return list(product((0, 1), repeat=n))


def distance(p, q):
    return sum(abs(p.get(i, 0) - q.get(i, 0)) for i in set(p) | set(q)) / 2


def draw_decoder(p, n, tests):
    """Use exact population and optimal 2-median, collapse ties. Store actual future laws."""
    label = {(): 0}
    future = {0: {(): F(1)}}
    tape = {}
    for t in reversed(range(n)):
        joint = defaultdict(F)
        mass = defaultdict(F)
        for w, a in p.items():
            c = (w[t], label[w[t+1:]])
            joint[w[:t], c] += a
            mass[c] += a
        tails = {(x, s): {(x,) + v: a for v, a in future[s].items()} for x, s in mass}
        probes = tests.get(t, [])
        prefixes = bitwords(t)
        response = {c: tuple(sum(joint[u, c] * f[u] for u in prefixes)/mass[c]
                             for f in probes) for c in mass}

        def dist(c, d):
            return max((abs(x-y) for x, y in zip(response[c], response[d])), default=F(0))/2

        k = min(2, len(mass))
        centers = min(combinations(mass, k),
                      key=lambda z: sum(mass[c]*min(dist(c, d) for d in z) for c in mass))
        encode = {c: min(range(k), key=lambda i: dist(c, centers[i])) for c in mass}
        total = {s: sum(mass[c] for c in mass if encode[c] == s) for s in set(encode.values())}
        decoder = {c: mass[c]/total[encode[c]] for c in mass}
        future = {s: {v: a*decoder[c] for c in mass if encode[c] == s
                      for v, a in tails[c].items()} for s in total}
        assert all(sum(r.values()) == 1 for r in future.values())
        residual = {(u, c): joint[u, c]-decoder[c] *
                    sum(joint[u, d] for d in mass if encode[c] == encode[d])
                    for u in prefixes for c in mass}
        old = sum(max((abs(sum(f[u]*residual[u, c] for u in prefixes))
                       for f in probes), default=F(0)) for c in mass)/2
        tape[t] = tails, residual, old
        label = {(x,) + v: encode[x, s] for x in (0, 1) for v, s in label.items()}
    assert len(future) == 1
    return future[0], tape


def responses(fit, n, t, f):
    """Before any regrouping, using all original suffixes of the fit."""
    return tuple(sum(fit[u + v]*f[u] for u in bitwords(t)) /
                 sum(fit[u + v] for u in bitwords(t)) for v in bitwords(n-t))


def expose(n, rare, limited):
    fit = {w: prod(F(3 if a == b else 1, 8) for a, b in zip(w[::2], w[1::2]))
           for w in bitwords(n)}
    p = {w: x*(1-rare)+rare*int(not any(w)) for w, x in fit.items()}
    alpha = distance(p, fit)
    tests = {t: [dict.fromkeys(bitwords(t), F(1))] for t in range(1, n)}
    tau = F(1, 10**8)
    steps = novelty = controls = 0
    for _ in range(n+3):
        g, tape = draw_decoder(p, n, tests)
        d = distance(p, g)
        if limited == 2:
            pos = max(range(0, n, 2), key=lambda i:
                      sum(p[w]-g[w] for w in p if w[i] == w[i+1]))
            h = {w: 1 if w[pos] == w[pos+1] else -1 for w in p}
        elif limited:
            wmax = max(p, key=lambda w: p[w]-g[w])
            h = {w: 1 if w == wmax else -1 for w in p}
        else:
            h = {w: 1 if p[w] > g[w] else -1 for w in p}
        gap = sum((p[w]-g[w])*h[w] for w in p)/2
        if not limited:
            assert gap == d
        telescope = F(0)
        new = False
        for t in range(1, n):
            tails, residual, old = tape[t]
            assert old <= 42*alpha + 64*tau
            layer = F(0)
            close = True
            added = []
            for c, r in tails.items():
                f = {u: sum(a*h[u+v] for v, a in r.items()) for u in bitwords(t)}
                layer += sum(residual[u, c]*f[u] for u in f)/2
                vec = responses(fit, n, t, f)
                if all(max(abs(x-y) for x, y in zip(vec, responses(fit, n, t, z))) > tau
                       for z in tests[t]):
                    new = True
                    close = False
                added.append(f)
                controls += 1
            if close:
                assert abs(layer) <= old + 4*alpha + tau
            telescope += layer
            tests[t].extend(added)
        assert telescope == gap
        steps += 1
        if abs(gap) > 46*(n-1)*alpha + 66*n*tau:
            assert new
            novelty += 1
        if d <= 46*(n-1)*alpha + 66*n*tau:
            break
    assert novelty and d <= 46*(n-1)*alpha + 66*n*tau
    return steps, novelty, controls


def gates(ell, w, blank):
    d = 2**ell
    n = 2*ell+1
    p = defaultdict(F)
    for x, y in product(bitwords(ell), repeat=2):
        p[(0,) + ((0,)*ell if blank else x) + y] += (1-w)/(d*d)
        if x == y:
            p[(1,) + x + y] += w/d
    checked = 0
    for t in range(1, n):
        mass, active = defaultdict(F), defaultdict(F)
        for z, a in p.items():
            mass[z[t:]] += a
            active[z[t:]] += z[0]*a
        for v, a in mass.items():
            if not blank:
                assert active[v] <= 2*d*w*a
            checked += 1
        if blank and t == 2:
            for bit in (0, 1):
                x = (bit,)+(1,)*(ell-1)
                v = x[1:]+x
                assert p[(1, bit)+v] == mass[v] > 0
    return checked


if __name__ == "__main__":
    runs = [expose(n, eta, limited) for n in (4, 6, 8)
            for eta in (F(0), F(1, 2**60)) for limited in (0, 1, 2)]
    assert max(z[1] for z in runs) >= 4
    print("candidate rounds, novel rounds, stored projections", tuple(map(sum, zip(*runs))))
    print("gate posteriors", sum(gates(ell, F(1, 2**k), blank)
          for ell in range(2, 7) for k in (20, 1200) for blank in (False, True)))
