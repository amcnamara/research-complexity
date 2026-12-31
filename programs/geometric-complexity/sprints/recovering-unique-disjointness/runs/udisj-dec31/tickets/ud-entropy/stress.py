"""Finite checks of bound.md and caps.md. No optimization routines required."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, fsum, log

TOL = 1e-10
counts = Counter()


def close(a, b):
    assert abs(a - b) < TOL, (a, b)


def entropy(masses):
    return -fsum(p * log(p) for p in masses if p)


def js(a, b):
    return fsum(z * log(2 * z / (a + b)) for z in (a, b) if z)


def mean(xs):
    seq = tuple(xs)
    return Q(sum(seq), len(seq))


def thresholds(k, left, right):
    """Produce the rectangle labels and their threshold masses on every cell."""
    levels = {Q(0), Q(1)}
    for f, g in zip(left, right):
        levels.update(min(Q(1), x * y) for x in f.values() for y in g.values())
    table = defaultdict(Counter)
    endpoints = sorted(levels)
    for lo, hi in zip(endpoints, endpoints[1:]):
        for i, (f, g) in enumerate(zip(left, right)):
            rank = [(x, 1, a) for a, x in f.items()]
            rank.extend((hi / y, 0, b) for b, y in g.items() if y)
            codes = {(side, key): j for j, (_, side, key) in enumerate(sorted(rank))}
            assert len(codes) <= 2 ** (k + 1)
            for a, b in product(f, g):
                if f[a] * g[b] < hi:
                    continue
                x, y = codes[1, a], codes[0, b]
                assert x > y
                bit = (x ^ y).bit_length() - 1
                prefix = x >> (bit + 1)
                assert prefix == y >> (bit + 1)
                table[a, b][i, hi, bit, prefix] = hi - lo
    for a, b in product(left[0], right[0]):
        expected = sum(min(1, f[a] * g[b]) for f, g in zip(left, right))
        assert sum(table[a, b].values()) == expected
    return table


def check_corners(k, weights):
    """Take all four hypothetical corners using base bits, then average selectors."""
    full = range(1 << k)
    delta = Q(0)
    payment = 0.0
    for j in range(k):
        bit = 1 << j
        others = [s for s in full if not s & bit]
        pooled = defaultdict(lambda: [Q(0)] * 4)
        for w in others:
            local = defaultdict(lambda: [Q(0)] * 4)
            for u in others:
                a, b = w & u, u & ~w
                pairs = ((a, b), (a | bit, b), (a, b | bit), (a | bit, b | bit))
                for index, pair in enumerate(pairs):
                    for label, z in weights.get(pair, {}).items():
                        local[label][index] += z
                        pooled[label][index] += z
            for a, b, c, d in local.values():
                assert a * d == b * c
                counts["conditional products"] += 1
                delta += (b + c - a - d) / 8
                payment += (js(a, b) + js(a, c)) / 4
        counts["products broken without selectors"] += sum(
            a * d != b * c for a, b, c, d in pooled.values()
        )
    return delta / 4 ** (k - 1), payment / 4 ** (k - 1)


def audit(k, weights, width, expected, capped):
    """Evaluate conditional entropies independently of the corner calculation."""
    selector, selector_bit, selector_label, marginals = (Counter() for _ in range(4))
    joint, level, label_cost, overlap = Counter(), Counter(), [], []
    for w, u in product(range(1 << k), repeat=2):
        cell = (w & u, u & ~w)
        for label, z in weights.get(cell, {}).items():
            mass = z / 4**k
            selector[w] += mass
            selector_bit[w, u] += mass
            selector_label[w, label] += mass
            joint[w, u, label] = mass
            for j in range(k):
                marginals[w, label, j, u >> j & 1] += mass
            if capped is not None:
                level[w, label[:2]] += mass
                overlap.append(mass * log(capped[cell]))
    assert sum(joint.values()) == 1
    h_k = entropy(selector_label.values())
    h_u = entropy(selector_bit.values()) - entropy(selector.values())
    h_uk = entropy(joint.values()) - h_k
    information = h_u - h_uk
    conditional_sum = entropy(marginals.values()) - k * h_k
    # Each of the k marginals has mass one.
    assert h_uk <= conditional_sum + TOL
    if capped is not None:
        by_level = defaultdict(list)
        for (w, label), mass in selector_label.items():
            key = w, label[:2]
            by_level[key].append(mass / level[key])
        for key, probs in by_level.items():
            assert sum(probs) == 1
            code = entropy(probs)
            assert code <= log(2 * (k + 1) ** 3) + TOL
            label_cost.append(level[key] * code)
            counts["conditional prefix laws"] += 1
        close(h_k - entropy(level.values()), fsum(label_cost))
        assert information <= log(width) - fsum(overlap) + fsum(label_cost) + TOL
    else:
        assert information <= log(width) + TOL
    delta, payment = check_corners(k, weights)
    assert delta == expected, (delta, expected)
    close(payment, k * log(2) - conditional_sum)
    assert delta <= payment + TOL
    assert payment <= k * log(2) - h_u + information + TOL
    counts["tilted experiments"] += 1


def full_case(k, left, right):
    """Exercise omitted rows, nonconstant disjoint heights and the optimized sum."""
    full = range(1 << k)
    width = len(left)
    table = {(a, b): {i: f[a] * g[b] for i, (f, g) in enumerate(zip(left, right))
                      if f[a] * g[b]} for a, b in product(full, repeat=2)}
    probs = {a: Q(3 ** (k - a.bit_count()), 4**k) for a in full}
    # Choose a non-product family so omitted-row accounting is visible.
    nu = {a: Q(a + 2) for a in full if a % 3 and sum(table[a, 0].values())}
    total = sum(nu.values())
    weights = {}
    expected = Q(0)
    price = []
    for a in nu:
        outside = k - a.bit_count()
        base = {b: Q(2 ** (outside - b.bit_count()), 3**outside)
                for b in full if not a & b}
        assert sum(base.values()) == 1
        m = sum(p * sum(table[a, b].values()) for b, p in base.items())
        for b in full:
            weights[a, b] = {i: x * nu[a] / (total * probs[a] * m)
                             for i, x in table[a, b].items()}
        dist = {b: p * sum(table[a, b].values()) / m for b, p in base.items()}
        hit = sum(1 - sum(p * sum(table[a, b | (1 << j)].values()) / m
                          for b, p in base.items()) for j in range(k) if a >> j & 1)
        bias = sum(q * b.bit_count() for b, q in dist.items()) - Q(outside, 3)
        local = hit / 2 + Q(3, 4) * bias
        expected += nu[a] / total * local
        kl = fsum(q * log(q / base[b]) for b, q in dist.items() if q)
        price.append(probs[a] * exp(local - kl))
    assert fsum(price) <= width + TOL
    audit(k, weights, width, expected, None)


def sliced_case(k, u, v, left, right):
    rows = [a for a in range(1 << k) if a.bit_count() == u]
    cols = [b for b in range(1 << k) if b.bit_count() == v]
    f = [{a: x[a] for a in rows} for x in left]
    g = [{b: x[b] for b in cols} for x in right]
    table = thresholds(k, f, g)
    caps = {pair: sum(cell.values()) for pair, cell in table.items()}
    r = len(f)
    pi = Q(comb(k, u) * comb(k-u, v), 2 ** (k+u+v))
    gamma = Q(3 * (u+v) - k, 4)
    lam = Q(u*v, k-u-v+1)
    raw = {(a, b): sum(x[a] * y[b] for x, y in zip(f, g))
           for a, b in product(rows, cols)}
    disjoint = {a: [b for b in cols if not a & b] for a in rows}
    hit = {a: [b for b in cols if (a & b).bit_count() == 1] for a in rows}
    m = {a: mean(caps[a, b] for b in disjoint[a]) for a in rows}
    nu = {a: Q(a + 1) for a in rows if m[a]}
    total = sum(nu.values())
    expected = gamma
    weights, price = {}, []
    for a in nu:
        n = mean(caps[a, b] for b in hit[a])
        w = nu[a] * len(rows) / (total * pi * m[a])
        for b in cols:
            weights[a, b] = {l: w * x for l, x in table[a, b].items()}
        expected -= lam * nu[a] * n / (total * m[a])
        h = mean(min(1, raw[a, b]) for b in disjoint[a])
        d = mean(min(r, raw[a, b]) for b in hit[a])
        assert h <= m[a] and n <= d
        price.append(h * exp(gamma - lam * d / h))
    assert pi * fsum(price) / len(rows) <= r * 2 * (k+1)**3 + TOL
    audit(k, weights, r, expected, caps)


def controls():
    for x, y, z, w in product(range(16), repeat=4):
        a, b, c, d = x*z, y*z, x*w, y*w
        assert js(a, b) + js(a, c) >= (b + c - a - d)/2 - TOL
        counts["scalar corners"] += 1
    for k in range(2, 33):
        for u in range(1, k):
            for v in range(1, k-u+1):
                assert Q(u * comb(k-u, v-1), comb(k-u, v)) == Q(u*v, k-u-v+1)
                assert Q(4*(u+v)-2*(k-u-v), 8) == Q(3*(u+v)-k, 4)
                assert Q(1, 2 ** (k-1+u+v-2)) == 8*Q(1, 2 ** (k+u+v))
                counts["slice constants"] += 1
    for k in range(1, 8):
        bits = [1 << j for j in range(k)]
        full = range(1 << k)
        singles = 0
        for a, b in product(full, repeat=2):
            t = (a & b).bit_count()
            singles += t == 1
            # With q_B = -1_B in the box the promised gap vanishes.
            slack = (1-t)**2 + t
            dec = 1 + 2 * sum(bool(a & b & i) and bool(a & b & j)
                              for i in bits for j in bits if i < j)
            assert slack == dec
            if t <= 1:
                assert slack == 1
            counts["box cells"] += 1
            if not a:
                continue
            price = [(k+1)*bool(a & i) - a.bit_count() for i in bits]
            assert all((w > 0) == bool(a & i) and w != 0 for i, w in zip(bits, price))
            # The pinned construction uses one further bit and zero single prices.
            assert t - t*(t-1) == 1 - (1-t)**2
            assert -t*(t-1) <= 0
        assert singles == k * 3 ** (k-1)
        # Both bounds on each independent coordinate tighten to the selected value.
        for scale in (Q(1, 10**20), Q(10**20)):
            for theta in (Q(0), Q(1, 3), Q(1)):
                for j in range(k):
                    values = [scale * theta for _ in full]
                    assert max(values) == -max(-x for x in values) == scale*theta
                    counts["fixed product coordinates"] += 1
    for l in (2, 3, 4):
        k = 4*l
        rows = [a for a in range(1 << k) if a.bit_count() == l]
        b0 = (1 << l) - 1
        for b in rows:
            extremes = (b & -b) | (1 << (b.bit_length() - 1))
            hits, errors = 0, 0
            for a in rows:
                t = (a & b).bit_count()
                t0 = (a & b0).bit_count()
                loss = (a & extremes).bit_count() + 10**30 * (b == b0) * (1-t0)**2
                if t == 1:
                    hits += 1
                    errors += loss
                elif not t:
                    assert loss == 10**30 * (b == b0)
                counts["column spike cells"] += 1
            assert Q(errors, hits) == Q(2, l)
    for k in (3, 4, 5):
        full = range(1 << k)
        f = [[Q(((a + 2*i) % 5)**2, i+1) for a in full] for i in range(3)]
        g = [[Q((3*b + i + 1) % 4, 3) for b in full] for i in range(3)]
        # One high term, no effect on the single-hit layer of the selected row.
        f.append([Q(10**30 if a == 1 else 0) for a in full])
        g.append([Q(not b & 1) for b in full])
        full_case(k, f, g)
        for u, v in ((1, 1), (2, 1), (1, 2)):
            sliced_case(k, u, v, f, g)
    assert counts["products broken without selectors"]
    for what, total in counts.items():
        print(f"{what} = {total}")
    for rho in (1, 2, 3, 4):
        print(f"rho={rho} row exponent in bits = {log((3+exp(1/(2*rho)))/4, 2):.9f}")


if __name__ == "__main__":
    controls()
