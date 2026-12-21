"""Independent exact tests of endpoint duality and a signed grid candidate."""
from fractions import Fraction as F
from itertools import product
from math import prod


def words(n):
    return product((-1, 1), repeat=n)


def signed(w):
    a, b, c = 1, 0, 0
    for y in w:
        a, b, c = a + y * F(3, 4) * b, y * F(3, 4) * c, -y * F(3, 4) * a
    return a


def check_signed():
    for n in range(6):
        for w in words(n):
            expected = 1 - F(27, 64) * sum(prod(w[i:i+3]) for i in range(n - 2))
            assert expected == signed(w)
            assert abs(expected) <= 2**n
        assert sum(map(signed, words(n))) == 2**n
    assert signed((1,) * 5) == -F(17, 64)
    # Upper bound on V throughout the disk, with B = 10*(96+4+1).
    assert 2 * 63**2 < 9 * 1010**2 * 30


def check_law(n, t):
    # Consecutive products of iid signs of mean t.
    p = {w: F(0) for w in words(n)}
    for s in words(n+1):
        w = tuple(x*y for x, y in zip(s, s[1:]))
        p[w] += prod((1 + t*x)/2 for x in s)
    assert sum(p.values()) == 1
    g = {w: F((i*11 + i*i) % 17 - 8, 8) for i, w in enumerate(p)}
    j = energy = F(0)
    count = 0
    for i in reversed(range(n)):
        pp, gg = {}, {}
        for w in words(i):
            a, c = w + (1,), w + (-1,)
            pp[w], gg[w] = p[a] + p[c], (g[a] + g[c])/2
            if not pp[w]:
                continue
            count += 1
            b = (p[a] - p[c])/pp[w]
            z = (g[a] - g[c])/2
            u = z + b*gg[w]
            assert pp[w]*u == p[a]*g[a] - p[c]*g[c]
            assert pp[w]*(u*u + (1-b*b)*gg[w]**2) == p[a]*g[a]**2 + p[c]*g[c]**2
            energy += pp[w]*u*u
            j += pp[w]*b*b
        p, g = pp, gg
    assert energy <= 1 + j
    return count


if __name__ == "__main__":
    check_signed()
    means = [F(0), F(1, 2**30), F(1, 3), F(1) - F(1, 2**30), F(1)]
    count = sum(check_law(n, t) for n in range(1, 8) for t in means)
    print(f"checked {count} positive histories, signed all-plus density {signed((1,)*5)}")
