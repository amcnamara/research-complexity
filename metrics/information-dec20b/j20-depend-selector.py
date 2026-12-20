"""Exact selector and overlap checks. Scores use base two throughout."""
from fractions import Fraction
from math import comb


def transform(vals):
    a = list(vals)
    for j in range((len(a) - 1).bit_length()):
        b = 1 << j
        for x in range(len(a)):
            if x & b:
                a[x] -= a[x ^ b]
    return a


def check(d, m, radius):
    n = d * m
    assert n % 2 == 0
    masks = [((1 << d) - 1) << (d * i) for i in range(m)]
    words = range(1 << n)
    t = [sum((x & b).bit_count() % 2 for b in masks) for x in words]
    k = [x.bit_count() - n // 2 for x in words]
    for x in words:
        ns = [(x & b).bit_count() for b in masks]
        assert (sum(j - 2 * comb(j, 2) for j in ns) - t[x]) % 4 == 0

    def g(i):
        return (1, 1, -1, -1)[i % 4]

    def h(i):
        if radius == 0:
            return 0
        return -i*i if abs(i) <= radius else radius*(radius - 2*abs(i))

    true = [g(u) + h(c) for u, c in zip(t, k)]
    rival = [-c*c if radius else 0 for c in k]
    coeffs = [transform(z) for z in (t, k, [c*c for c in k])]
    models = {}
    two = 0
    for x in words:
        r, c = t[x] % 4, k[x]
        if (r, c) not in models:
            a = (g(r+1) - g(r-1)) // 2
            b = (g(r+1) + g(r-1) - 2*g(r)) // 2
            l = Fraction(h(c+1) - h(c-1), 2)
            w = Fraction(h(c+1) + h(c-1) - 2*h(c), 2)
            assert abs(a) == abs(b) == 1
            assert 2*l == h(c+1) - h(c-1)
            assert 2*w == h(c+1) + h(c-1) - 2*h(c)
            models[r, c] = a, b+w, l
            top = {u: a*i+(b+w)*(j-2*c*s)+l*s
                   for u, (i, s, j) in enumerate(zip(*coeffs))
                   if u.bit_count() >= d}
            assert {u: v for u, v in top.items() if v} == {
                mask: a * (-2)**(d-1) for mask in masks}
            assert sum(v*v for v in top.values()) == 4**(d-1)*m

        def fit(y):
            a, v, l = models[r, c]
            return a*t[y] + v*(k[y]-c)**2 + l*(k[y]-c)

        def cubic(y):
            z = k[y]-c
            return z**3-z

        for j in range(n):
            y = x ^ (1 << j)
            assert abs(true[y]-true[x]) <= 2+2*radius
            assert t[y] % 4 != r
            assert true[y]-true[x] == fit(y)-fit(x)
            assert cubic(y) == cubic(x) == 0
        if not radius:
            i, j = next((i, j) for i, j in ((0, 1), (0, 2), (1, 2))
                        if (x >> i) % 2 == (x >> j) % 2)
            y = x ^ (1 << i) ^ (1 << j)
            assert true[x] == true[y] and abs(fit(y)-fit(x)) == 4
            two += 1

    p, q = ([Fraction(2)**v for v in law] for law in (true, rival))
    sp, sq = sum(p), sum(q)
    common = sum(min(u*sq, v*sp) for u, v in zip(p, q))
    assert 4*common >= sp*sq
    if radius:
        assert sum(abs(c)*u for c, u in zip(k, p)) <= 16*sp
    return len(models), n * len(t), two


if __name__ == "__main__":
    examples = [check(d, m, r) for d, m in ((3, 4), (4, 3), (5, 2), (6, 2))
                for r in (0, 2)]
    print("models, directed edges, frozen-label failures:", *map(sum, zip(*examples)))
