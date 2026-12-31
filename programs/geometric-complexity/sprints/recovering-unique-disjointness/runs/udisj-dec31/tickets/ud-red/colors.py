"""Integer expansion of colors.md, with all equations multiplied by four."""

from itertools import combinations, product
from math import comb, prod


def words(n):
    return list(product((0, 1), repeat=n))


def F(t):
    return (t - 1) * (t - 2) // 2


def signs(a, coloring):
    x = [1 - 2 * bit for bit in a]
    y = tuple(prod(x[i] for i, c in enumerate(coloring) if c == label)
              for label in range(max(coloring) + 1))
    return x, y


def row(a, orient, coloring):
    labels = range(len(a))
    x, y = signs(a, coloring)
    u = {("read", y): 1}
    excess = {}
    for i in labels:
        u["orient", i, orient[i]] = a[i]
        u["fixed", i, 0] = a[i]
        u["fixed", i, 1] = 1 - a[i]
        for j in labels:
            if i != j:
                for bit in (0, 1):
                    u["fixedpair", i, bit, j] = (a[i] ^ bit) * a[j]
        for s, z in product([-1, 1], repeat=2):
            u["sign", i, s, z] = max(0, z * (x[i] - s * y[coloring[i]]))
    for i, j in combinations(labels, 2):
        u["orientpair", i, j, orient[i], orient[j]] = a[i] * a[j]
        e = a[i] * a[j] * ((2 * i + j + orient[j]) % 4)
        excess[i, j] = e
        u["extra", i, j, orient[i], orient[j]] = e
        for s, z in product([-1, 1], repeat=2):
            u["signpair", i, j, s, z] = max(
                0, z * (x[i] * x[j] - s * y[coloring[i]] * y[coloring[j]]))
    return {key: v for key, v in u.items() if v}, excess


def column(w, eta, c, free, coloring):
    labels = range(len(w))
    b = [v ^ e for v, e in zip(w, eta)]
    _, fixed = signs(c, coloring)
    v = {}

    def add(key, value):
        v[key] = v.get(key, 0) + value

    def single(i, weight):
        # weight * (a_i - predicted_i), with weight divisible by 2
        if i in free:
            for z in [-1, 1]:
                add(("sign", i, fixed[coloring[i]], z), -(weight // 2) * z)
        else:
            add(("fixed", i, c[i]), weight * (1 - 2 * c[i]))

    for y in product([-1, 1], repeat=len(fixed)):
        pred = [(1 - fixed[coloring[i]] * y[coloring[i]]) // 2
                if i in free else c[i] for i in labels]
        add(("read", y), 4 * F(sum(a * t for a, t in zip(pred, b))))
    for i in labels:
        single(i, -4 * b[i])
        for h in [0, 1]:
            add(("orient", i, h), 4 * (b[i] - (w[i] ^ h)))
    for i, j in combinations(labels, 2):
        t = b[i] * b[j]
        for h, l in product([0, 1], repeat=2):
            raw = (w[i] ^ h) * (w[j] ^ l)
            add(("orientpair", i, j, h, l), 4 * (raw - t))
            add(("extra", i, j, h, l), 4 * raw)
        if i in free and j in free:
            single(i, 2 * t)
            single(j, 2 * t)
            for z in [-1, 1]:
                add(("signpair", i, j, fixed[coloring[i]] * fixed[coloring[j]], z), t * z)
        else:
            first, other = (j, i) if i in free else (i, j)
            add(("fixedpair", first, c[first], other), 4 * t * (1 - 2 * c[first]))
            single(other, 4 * t * c[first])
    return v


def replay(coloring, free):
    n = len(coloring)
    assert len({coloring[i] for i in free}) == len(free)
    masks = words(n)
    data = []
    for a, orient in product(masks, repeat=2):
        u, excess = row(a, orient, coloring)
        scores = []
        for w in masks:
            b = [v ^ o for v, o in zip(w, orient)]
            hits = sum(bit * val for bit, val in zip(a, b))
            scores.append(4 * (F(hits) + sum(e * b[i] * b[j] for (i, j), e in excess.items())))
        data.append((a, orient, u, scores))
    count = own = 0
    for c, eta in product(masks, repeat=2):
        if any(c[i] for i in free):
            continue
        columns = [column(w, eta, c, free, coloring) for w in masks]
        keys = set(columns[0])
        assert all(set(v) == keys for v in columns)
        offset = {k: max(0, -min(v[k] for v in columns)) for k in keys}
        assert all(v[k] + offset[k] >= 0 for k in keys for v in columns)
        for a, orient, u, scores in data:
            ok = all(i in free or a[i] == c[i] for i in range(n))
            ok &= all(not a[i] or orient[i] == eta[i] for i in range(n))
            if ok:
                assert sum(val * offset.get(k, 0) for k, val in u.items()) == 0
            for v, score in zip(columns, scores):
                assert sum(val * v.get(k, 0) for k, val in u.items()) == score
            count += len(columns)
            own += ok * len(columns)
    return count, own


def budget():
    # The binomial bound and the leading constant, with denominators cleared.
    assert (4 ** 11) ** 5 * 2 ** 6 < (5 ** 10) ** 5
    assert 14 * 6 > 3 * 25
    assert 14 * (2 * 512 // 8 + 8) * 32 == 119 * 512
    assert 119 < 4 * 32
    checked = 0
    for logn in range(80, 161):
        n = 1 << logn
        D = n * (n + 1) // 2
        r = 5 * ((D.bit_length() - 1 - 8) // 5)
        m = n // 8
        paid = 6 * n + 18 * comb(n, 2)
        paid += 8 * 14 * logn * ((1 << r) + 4 * m + 4 * comb(m, 2))
        # Use a dyadic partition to lower-bound the bit length of (2n-2)!.
        lower = sum(i * (1 << i) for i in range(logn)) + (n - 1) * logn
        assert paid < 2 * n * lower
        checked += 1
    return checked


if __name__ == "__main__":
    print("columns across all rows, then own rows", replay((0, 1, 0, 1), {0, 1}))
    print("second coloring", replay((0, 0, 1, 2), {1, 2, 3}))
    print("finite budget samples", budget())
