"""Exact all-pair signed maps, full distance products, and interval checks.

The starting signed maps are the two oriented slots per bit per right
label. The residual uses gate truth tables with a strict margin on both
inputs. This realizes the LP argument in mixing.md in a small example.
"""

from fractions import Fraction as F
from itertools import product
from math import lcm


def make(t, p, q, blocks, theta):
    n = t*p
    domain = list(product(range(2), repeat=n))
    par = [sum(a) % 2 for a in domain]
    s, dim = 2*n*q, (t+p)*q
    delta = (1-theta)/(16*blocks*s)
    raw_budget = [F(1)]*n
    rows = []  # (kind, payment f, payment g, signed U, signed V)
    zero = {}  # Sparse signed rows indexed by vectorized positions.

    def cut(kind, where, mass, uv):
        rows.append((kind, where, [mass*(1-b) for b in where],
                     [u if b else zero for b, (u, v) in zip(where, uv)],
                     [zero if b else v for b, (u, v) in zip(where, uv)]))

    def xor_gate(left, right, cost, demand):
        # A product per row state pays the entire local deficit. Each
        # column function is positive exactly off its defining row state.
        assert cost > demand
        for a, b in product(range(2), repeat=2):
            f = [int((x, y) == (a, b)) for x, y in zip(left, right)]
            g = [cost*((x != a)+(y != b))-demand*((x ^ y) != (a ^ b))
                 for x, y in zip(left, right)]
            rows.append(("residual", f, g, None, None))

    for tag in range(2):
        where = [int(x == tag) for x in par]
        for h in range(dim):
            uv = []
            for a in domain:
                if h < p*q:
                    left, j = divmod(h, q)
                    u = {h: 1}
                    v = {i*q+j: -a[i*p+left] for i in range(t)}
                else:
                    i, j = divmod(h-p*q, q)
                    u = {l*q+j: a[i*p+l] for l in range(p)}
                    v = {i*q+j: 1}
                uv.append((u, v))
            cut("direct", where, theta/dim, uv)

    for b, h, j, orient in product(range(blocks), range(n), range(q), range(2)):
        i, l = divmod(h, p)
        inside = h % blocks == b
        c = [int((a[h] if inside else 0) == orient) for a in domain]
        where = [z ^ w for z, w in zip(par, c)]
        xor_gate(par, c, 2*delta, delta)
        if inside:
            raw_budget[h] -= 2*delta
        for tag in range(2):
            uv = []
            for v, z in zip(c, par):
                urow = {l*q+j: 1} if z == tag and v else zero
                vrow = {i*q+j: 2*orient-1} if z == tag and not v else zero
                uv.append((urow, vrow))
            cut("block", [w ^ tag for w in where], delta, uv)

    # Pay the global parity via nested prefixes. The small strictly
    # positive margins permit the use of complete products throughout.
    demand = theta+2*delta*blocks*s
    for i in reversed(range(1, n)):
        cost = demand+(1-theta)/(4*n)
        xor_gate([sum(a[:i]) % 2 for a in domain], [a[i] for a in domain], cost, demand)
        raw_budget[i] -= cost
        demand = cost
    raw_budget[0] -= demand
    for i, available in enumerate(raw_budget):
        assert available > 0
        for tag in range(2):
            f = [int(a[i] == tag) for a in domain]
            rows.append(("residual", f, [available*(1-v) for v in f], None, None))

    scale = lcm(*(x.denominator for _, _, g, _, _ in rows for x in g))
    scaled = []
    for tag, f, g, u, v in rows:
        assert all(x >= 0 and y >= 0 and bool(x) != bool(y) for x, y in zip(f, g))
        if tag != "residual":
            assert sum(f)*2 == len(domain)
            toggles = sum(all(x != f[idx ^ (1 << i)] for idx, x in enumerate(f))
                          for i in range(n))
            assert toggles >= n-(n+blocks-1)//blocks
        scaled.append((tag, f, [int(x*scale) for x in g], u, v))
    return domain, scaled, scale

def check(t, p, q, k, theta):
    labels, rows, scale = make(t, p, q, k, theta)
    points = range(len(labels))
    pay = {key: {} for key in ("residual", "direct", "block")}
    for a, b in product(points, repeat=2):
        dist = (a ^ b).bit_count()
        observed = [0]*(t*q*p*q)
        for key in pay:
            pay[key][a, b] = 0
        for key, f, g, u, v in rows:
            charge = f[a]*g[b]
            pay[key][a, b] += charge
            if key != "residual" and u[a] and v[b]:
                assert charge > 0 and ((key == "direct") == (dist % 2 == 1))
                for r, x in v[b].items():
                    for c, y in u[a].items():
                        observed[r*p*q+c] += x*y
        assert sum(z[a, b] for z in pay.values()) == dist*scale
        assert pay["direct"][a, b] == theta*scale*(dist % 2)
        for i, j, l, h in product(range(t), range(q), range(p), range(q)):
            z = i*p+l
            target = (labels[a][z]-labels[b][z])*(j == h)
            assert observed[(i*q+j)*p*q+l*q+h] == target
    intervals = sharp = 0
    res = pay["residual"]
    for a, z, b in product(points, repeat=3):
        if (a ^ z) & (b ^ z):
            continue
        intervals += 1
        for key in ("direct", "block"):
            cut = pay[key]
            assert cut[a, b] <= cut[a, z]+cut[z, b]
        if a != z != b and (a ^ b).bit_count() == 2:
            total = res[a, z]+res[z, b]
            assert 0 < total <= (1-theta)*2*scale
            assert (1-theta)*res[a, b] >= total
            assert any((1-theta)*f[a]*g[b] >= f[a]*g[z]+f[z]*g[b] > 0
                       for tag, f, g, _, _ in rows if tag == "residual")
            sharp += 1
    assert intervals == 6**(t*p)
    print(f"{t}x{p} q={q} k={k} theta={theta}, {len(rows)} slots, "
          f"{len(points)**2} pairs, {intervals} triples, {sharp} strict two-edge paths")


if __name__ == "__main__":
    check(2, 2, 2, 2, F(9, 10))
    check(2, 3, 2, 3, F(999, 1000))
