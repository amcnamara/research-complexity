"""Small arithmetic and probability replays for (16)–(22) in menu.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, exp, factorial, fsum, log

counts = Counter()


def check(x, y):
    assert abs(x-y) < 1e-10, (x, y)


def bern(k, a, p):
    return p**a.bit_count() * (1-p)**(k-a.bit_count())


def conditional(k, s):
    """Compute both conditional losses by direct summation, with correlated groups."""
    alpha = log(2*s - s**(-2))
    q = (2*s**3 - 1)/(2 + 2*s**3)
    v = s**3/(1+s**3)
    assert q+(1-q)/3 == v
    check(exp(alpha)*v/2, s*q)
    check(1.5*v**(1/3)*(1-v)**(2/3), s*(1-q))
    rows, groups = range(2**k), range(3)
    kernel = {(a, w): Q(2**(k-w.bit_count()), 3**(k-a.bit_count()))
              for a, w in product(rows, repeat=2) if a & w == a}
    prior = {a: bern(k, a, q) for a in rows}
    mass = {(a, g): (a+3*g+1)*(g+2) % 11 for a, g in product(rows, groups)
            if a and (a + 2*g) % 5}
    total = sum(mass.values())
    ag = {key: Q(value, total) for key, value in mass.items() if value}
    agw, aw, wg, w0, a0, g0, ref = (Counter() for _ in range(7))
    for (a, w), cond in kernel.items():
        ref[w] += prior[a]*cond
        for g in groups:
            if (a, g) not in ag:
                continue
            p = ag[a, g]*cond
            agw[a, g, w] = p
            aw[a, w] += p
            wg[w, g] += p
            w0[w] += p
            a0[a] += p
            g0[g] += p
    assert sum(agw.values()) == 1 and all(ref[w] == bern(k, w, v) for w in rows)
    actual = fsum(p*log(p*ref[w]/(wg[w, g]*prior[a]*kernel[a, w]))
                  for (a, g, w), p in agw.items())
    info = fsum(p*log(p*w0[w]/(wg[w, g]*aw[a, w]))
                for (a, g, w), p in agw.items())
    kl_a = fsum(p*log(p/prior[a]) for a, p in a0.items())
    kl_w = fsum(p*log(p/ref[w]) for w, p in w0.items())
    check(actual, kl_a-kl_w + info)
    assert -1e-10 <= info <= log(len(groups))
    original = fsum(p*(alpha*a.bit_count()-log(p/(g0[g]*bern(k, a, Q(1, 4)))))
                    for (a, g), p in ag.items())
    original += fsum(p*log(p*2**k/g0[g]) for (w, g), p in wg.items())
    check(original, k*log(s)-actual)
    counts["posterior atoms"] += len(agw)


def readings(k, rows):
    """Three possible added points, supported on the singles coordinates."""
    vertices = [[0]*k, [3*(-1)**i*(i+1) for i in range(k)], [2-4*i for i in range(k)]]
    return {a: [sum(v[i] for i in range(k) if a & (1 << i)) for v in vertices]
            for a in rows}


def support_gap(prices, z):
    return (sum(t*max(prices[a]) for a, t in z.items())
            - max(sum(t*prices[a][i] for a, t in z.items()) for i in range(3)))


def common(k):
    rows = [a for a in range(1, 1 << k) if a % 5]
    p = readings(k, rows)
    s = Q(21, 20)
    weights = {a: (s**3/2)**a.bit_count()*(3*s/2)**(k-a.bit_count())/(1+s**3)**k
               for a in rows}
    d = {a: Q(a.bit_count(), 2) for a in rows}
    for j in range(3):
        t = {a: Q(1, 1 + max(p[a])-p[a][j]) for a in rows}
        z = {a: d[a]*t[a]**2 for a in rows}
        value = sum(d[a]*(2*t[a]-t[a]**2) for a in rows)-support_gap(p, z)
        assert value == max(sum(d[a]*(2*t[a]-(1+max(p[a])-p[a][i])*t[a]**2)
                                for a in rows) for i in range(3))
    def tilt(i):
        return {a: weights[a]*exp(d[a]/(1+max(p[a])-p[a][i])) for a in rows}
    j = max(range(3), key=lambda i: sum(tilt(i).values()))
    m = tilt(j)
    total = fsum(m.values())
    t = {a: 1/(1+max(p[a])-p[a][j]) for a in rows}
    mu = {a: x/total for a, x in m.items()}
    check(log(total), fsum(mu[a]*(d[a]*(2*t[a]-t[a]**2)-log(mu[a]/weights[a]))
                           for a in rows) -
          support_gap(p, {a: mu[a]*d[a]*t[a]**2 for a in rows}))
    counts["common translation rows"] += len(rows)


def sliced(k, u, v, cap):
    rows = [a for a in range(2**k) if a.bit_count() == u and a % 7]
    cols = [b for b in range(2**k) if b.bit_count() == v]
    p = readings(k, rows)
    hits = {a: [j for j, b in enumerate(cols) if (a & b).bit_count() == 1] for a in rows}
    deg = u*comb(k-u, v-1)
    assert all(len(h) == deg for h in hits.values())
    lam = u*v/(k-u-v+1)
    def losses(choices):
        return {a: sum(min(cap, max(p[a])-p[a][choices[j]]) for j in hits[a])
                for a in rows}
    def terms(choices):
        return {a: exp(-lam*x/deg)/comb(k, u) for a, x in losses(choices).items()}
    choices = list(product(range(3), repeat=len(cols)))
    winner = max(choices, key=lambda c: fsum(terms(c).values()))
    m = terms(winner)
    total = fsum(m.values())
    for weights in ({a: Q(a+1, deg) for a in rows}, {a: m[a]/(total*deg) for a in rows}):
        value = 0
        for j, b in enumerate(cols):
            atoms = [a for a in rows if j in hits[a]]
            mass = sum(weights[a] for a in atoms)
            def debit(subset):
                z = {a: weights[a] for a in subset}
                return cap*(mass - sum(z.values())) + support_gap(p, z)
            masks = [debit(x) for size in range(len(atoms)+1) for x in combinations(atoms, size)]
            actual = min(sum(weights[a]*min(cap, max(p[a])-p[a][i]) for a in atoms)
                         for i in range(3))
            if isinstance(weights[rows[0]], Q):
                assert actual == min(masks)
            check(actual, min(masks))
            counts["trimmed strictly"] += min(masks) < masks[-1]-1e-9
            counts["singleton masks"] += len(masks)
            value += min(masks)
        check(value, min(sum(weights[a]*x for a, x in losses(c).items()) for c in choices))
    mu = {a: x/total for a, x in m.items()}
    check(log(total), -fsum(x*log(x*comb(k, u)) for x in mu.values()) - lam*value)
    counts["joint column choices"] += len(choices)


if __name__ == "__main__":
    x = Q(2687, 2500)
    assert x**125 > 2**13
    assert 2*x - x**(-2) < sum(Q(1, 4)**i/factorial(i) for i in range(5))
    for k in range(2, 8):
        for s in (Q(21, 20), x, Q(7, 6)):
            conditional(k, s)
        common(k)
    for cap in (1, 3, 10, 200):
        for args in ((4, 1, 2), (4, 2, 2), (5, 2, 1), (5, 3, 1)):
            sliced(*args, cap)
    assert counts["trimmed strictly"]
    for name, number in counts.items():
        print(f"{name} = {number}")
