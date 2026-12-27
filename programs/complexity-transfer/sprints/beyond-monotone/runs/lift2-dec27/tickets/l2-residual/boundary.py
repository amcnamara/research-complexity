"""Exact checks of the projected support and the Walsh boundary identity."""
from itertools import combinations
from math import prod
from random import Random


def walsh(values):
    out = list(values)
    k = 1
    while k < len(out):
        for j in range(0, len(out), 2 * k):
            for i in range(j, j + k):
                a, b = out[i], out[i + k]
                out[i], out[i + k] = a + b, a - b
        k *= 2
    return out


def check(n, edges):
    rows = 1 << len(edges)
    full = rows - 1
    stars = [sum(1 << j for j, pair in enumerate(edges) if u in pair)
             for u in range(n)]
    # Omit one random edge. Each realization stays connected.
    masks = [full ^ (1 << j) for j in range(len(edges))]
    par = [sum(((star & x).bit_count() % 2) << u for u, star in enumerate(stars))
           for x in range(rows)]
    info = []
    for s in range(1, (1 << n) - 1):
        parts = [1 << i for i in range(n) if s >> i & 1]
        for d in masks:
            co = [sum(bool(par[d & x] & bit) << i for i, bit in enumerate(parts))
                  for x in range(rows)]
            m = 1 << len(parts)
            assert [co.count(z) for z in range(m)] == [rows // m] * m
            cuts = [sum(((co[1 << j] & t).bit_count() % 2) << j
                        for j in range(len(edges))) for t in range(m)]
            assert len(set(cuts)) == m
            info.append((co, cuts, m, d))
    seen = nonzero = long_only = 0
    random = Random(417)
    if n == 3:
        sets = range(1 << rows)
    else:
        tests = {0, (1 << rows) - 1}
        for u in range(rows):
            tests.add(1 << u)
            tests.add(sum(((u & x).bit_count() % 2) << x for x in range(rows)))
        tests.update(random.getrandbits(rows) for _ in range(128))
        sets = sorted(tests)
    for s in sets:
        f = [s >> x & 1 for x in range(rows)]
        coeff = walsh(f)
        mass = sum(f)
        proj = {d: 2 * len({x & d for x in range(rows) if f[x]}) for d in masks}
        # Product of projection densities >= p^(masks-1).
        assert prod(proj.values()) >= rows * mass ** (len(masks) - 1)
        for co, cuts, m, d in info:
            seen += 1
            bins = [0] * m
            for z, bit in zip(co, f):
                bins[z] += bit
            zero = [int(c == 0) for c in bins]
            assert (m - sum(zero)) * rows >= proj[d] * m
            g = walsh(bins)
            zhat = walsh(zero)
            assert g == [coeff[t] for t in cuts]
            joint = [a * b for a, b in zip(g, zhat)]
            assert sum(joint) == 0
            flux = sum(bins[z] * zero[z ^ (1 << j)]
                       for z in range(m) for j in range(m.bit_length() - 1))
            assert m * flux == -2 * sum(t.bit_count() * a for t, a in enumerate(joint))
            assert (m * flux) ** 2 <= (
                4 * sum((t.bit_count() * a) ** 2 for t, a in enumerate(g))
                * m * sum(zero))
            if flux:
                nonzero += 1
                long_only += all(not joint[t] for t in range(1, m)
                                 if t.bit_count() * 2 <= n)
    assert nonzero and long_only
    print("n, row predicates, masked list cases, positive flux, only large shores",
          n, len(sets), seen, nonzero, long_only)


if __name__ == "__main__":
    for order in (3, 4):
        check(order, list(combinations(range(order), 2)))
