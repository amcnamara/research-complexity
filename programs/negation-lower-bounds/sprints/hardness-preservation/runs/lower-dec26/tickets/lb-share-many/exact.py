"""Exact small examples for the many-class lift, using synthetic means."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import ceil, comb, prod


def splits(caps, s):
    if not caps:
        if s == 0:
            yield ()
        return
    for x in range(min(caps[0], s) + 1):
        for z in splits(caps[1:], s - x):
            yield (x,) + z


def down(z, i):
    assert z[i] > 0
    return z[:i] + (z[i] - 1,) + z[i+1:]


@cache
def weights(caps, z):
    """Direct labels, rather than assuming the fractional incidence formula."""
    w = prod(comb(n, x) for n, x in zip(caps, z, strict=True))
    cols = []
    for i, (n, x) in enumerate(zip(caps, z, strict=True)):
        other = prod(comb(nj, xj) for j, (nj, xj) in enumerate(zip(caps, z)) if j != i)
        zero = comb(n-1, x-1)*other if x else 0
        one = comb(n-1, x)*other
        assert zero + one == w and n * zero == w * x
        cols.extend((zero, one))
    return (w, *cols)


def observe(caps, table):
    out = [0] * (2*len(caps)+1)
    for z, number in table.items():
        for i, factor in enumerate(weights(caps, z)):
            out[i] += number * factor
    return tuple(out)


@cache
def law(d, n, h):
    assert h <= n
    return tuple(F(comb(n, i)*comb((d-1)*n, h-i), comb(d*n, h)) for i in range(h+1))


@cache
def quantile(d, n, h, q):
    p = law(d, n, h)
    g = [F(0)] * (h+1)
    for i in reversed(range(h+1)):
        g[i] = min(F(1), q / p[i])
        q -= g[i]*p[i]
    assert q == 0
    return tuple(g)


def next_mean(d, n, h, q):
    g = quantile(d, n, h, q) + (F(1),)
    return sum(x*y for x, y in zip(g, law(d, n, h+1), strict=True))


def graph(caps, d, n, b, limit, stats):
    # Round the synthetic prescribed masses UP on a fixed mesh to pass
    # the drift test. All subsequent quantiles keep those means exactly.
    amp = F(1, 10)
    means, values = [F(0)], {(0,)*len(caps): F(0)}
    q = F(7, 100)
    for s in range(1, limit+1):
        means.append(amp*q)
        cells = {}
        for z in splits(caps, s):
            h = sum(z[:d])
            g = quantile(d, n, h, q) if q < 1 else None
            value = amp*sum(g[i] for i in z[:d])/d if g else means[-1]
            cells[z] = values[z] = value
            for i, t in enumerate(z):
                if t:
                    assert values[down(z, i)] <= value
            if b and z[-1] == b:
                stats["saturated remainder cells"] += 1
        total = sum(caps)
        expected = (comb(total, s)*means[-1],) + (
            comb(total-1, s-1)*means[-1], comb(total-1, s)*means[-1]
        )*len(caps)
        assert observe(caps, cells) == expected
        # The real mean is also exact at each individual remainder pattern.
        for l in range(min(b, s)+1):
            conditional = sum(value * prod(comb(n, k) for k in z[:d])
                              for z, value in cells.items() if s-sum(z[:d]) == l)
            assert conditional == comb(d*n, s-l)*means[-1]
        if s < limit and q < 1:
            drift = max(next_mean(d, n, s-l, q) for l in range(min(s, b)+1))
            q = F(ceil(10000*drift)+211, 10000)
    stats["real graph entries"] += len(values)
    return means, values


def transport(caps, raw, stats):
    out = raw.copy()
    for z in sorted(out, key=sum, reverse=True):
        if sum(z) < 2:
            continue
        i, j = [k for k, x in enumerate(z) for _ in range(x)][:2]
        frac = out[z] % 1
        if not frac:
            continue
        stats["repeated sends" if i == j else "distinct sends"] += 1
        a, b = down(z, i), down(z, j)
        c = down(a, j)
        out[z] -= frac
        for t, sign in [(a, 1), (b, 1), (c, -1)]:
            out[t] += frac * sign * F(weights(caps, z)[0], weights(caps, t)[0])
    bound = 1+2*sum(caps)**2*(len(caps) + comb(len(caps)+1, 2))
    for z, x in out.items():
        assert x.denominator == 1 and abs(x-raw[z]) <= bound
    assert observe(caps, out) == observe(caps, raw)
    return out


def example(w, d, stats):
    q = comb(w, 2)
    n, b = divmod(q, d)
    caps = (n,)*d + ((b,) if b else ())
    limit = min(7, n)
    means, f = graph(caps, d, n, b, limit, stats)
    # Synthetic tree sizes give a strict slack larger than every correction.
    # A simple union bound suffices here for the upper shadows.
    r, H, scale = 10000, 18, 100000
    chosen = {}
    expected, got = [], []
    for v in range(H+limit+1):
        table, direct = {}, {}
        smax = v-H
        for z, value in f.items():
            s = sum(z)
            if s > smax:
                continue
            h = v-s
            base = (s+1)*10**12 * (2*r)**(h-H)
            direct[z] = base + scale*means[s]
            assert direct[z].denominator == 1
            # Deliberately omit one whole low tree rank to force (8).
            omit = (smax >= 2 and h == H)
            table[z] = F(base) + (0 if omit else scale*value)
        target = observe(caps, direct)
        if smax >= 2:
            current = observe(caps, table)
            E = [x-y for x, y in zip(target, current, strict=True)]
            assert E[0] > 0 and len(set(E[1::2])) == 1
            s = smax-1
            M, N = q*E[1] - (s-1)*E[0], s*E[0] - q*E[1]
            assert M > 0 and N < 0
            for z in table:
                if sum(z) == s:
                    table[z] += M / comb(q, s)
                elif sum(z) == s-1:
                    table[z] += N / comb(q, s-1)
            stats["two-layer repairs"] += 1
        assert observe(caps, table) == target
        out = transport(caps, table, stats)
        for z, value in out.items():
            h = v-sum(z)
            assert 0 <= value <= comb(r, h)
            if h > H:
                assert value >= (r-h+1)*chosen[h-1, z]
            for i, t in enumerate(z):
                if t:
                    assert value >= chosen[h, down(z, i)]
            chosen[h, z] = value
            stats["rounded entries"] += 1
        expected.append(target)
        got.append(observe(caps, out))
    assert expected == got
    padding = 8*w*w-q  # separate synthetic padding test
    for v in range(H+limit+1):
        for i in range(2*len(caps)+1):
            assert sum(comb(padding, v-u)*(got[u][i]-expected[u][i])
                       for u in range(v+1)) == 0
            stats["padded observations"] += 1
    stats["instances"] += 1
    stats["singleton instances"] += b == 1
    stats["no remainder"] += b == 0


if __name__ == "__main__":
    checks = Counter()
    for w in range(6, 12):
        for d in range(3, 8):
            example(w, d, checks)
    assert all(checks[k] for k in ("repeated sends", "distinct sends",
                                   "singleton instances", "no remainder"))
    # A flat tiny prescribed mass can violate quantile order.
    assert next_mean(5, 7, 1, F(1, 20)) > F(1, 20)
    for name, count in sorted(checks.items()):
        print(name, count)
