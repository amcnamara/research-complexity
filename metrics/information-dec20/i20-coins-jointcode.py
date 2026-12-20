"""Replay signed split, entropy identities, library clipping and noisy controls."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def symbolic(keys):
    # Evaluate linear identities on each formal joint entropy basis vector.
    # x,y,z label the first site and a,b,c the second.
    def h(v, w=""):
        return int(set(v + w) == keys) - int(set(w) == keys)

    def i(v, w, u=""):
        return h(v, u) - h(v, w + u)

    def prices(x, y, z, u):
        # Omit cross entropies, which are additive.
        g = -h(x + y) + i(y, u, x) + i(x, z, u + y)
        t = -h(x + z)
        d = i(x, u) - i(y, u)
        c = i(z, u, x)
        assert prices_empty(x, y, z) - g == d - i(x, u, y + z)
        return g, d, t, c

    def prices_empty(x, y, z):
        return -h(x + y) + i(x, z, y)

    joint = prices("xa", "yb", "zc", "u")
    split1 = prices("x", "y", "z", "ub")
    split2 = prices("a", "b", "c", "ux")
    g, d, t, c = [l + r - j for l, r, j in zip(split1, split2, joint)]
    loss = i("x", "c", "uybz") + i("a", "yz", "uxbc")
    gap = i("z", "b", "ux") - i("z", "ac", "ux") - i("y", "b")
    assert g == -i("x", "a") - loss
    assert g + d == -i("y", "b") - loss
    assert t == -i("xz", "ac")
    assert t + c + d == gap
    assert gap + i("z", "a", "uxb") == (
        i("z", "b", "uxa") - i("z", "c", "uxa") - i("y", "b")
    )


def pos(x):
    return max(x, 0)


def allocations():
    cases = 0
    for d, e, c, f, r, s in product(range(4), range(4), range(4), range(4),
                                    range(11), range(9)):
        def pour(total):
            return min(total, d) + min(c, pos(total - d - e)) + pos(total - d - e - c - f)

        r1 = pour(r)
        s1 = pour(r + s) - r1
        assert 0 <= r1 <= r and 0 <= s1 <= s
        assert pos(d - r1) + pos(e - r + r1) == pos(d + e - r)
        assert pos(d+c-r1-s1) + pos(e+f-r-s+r1+s1) == pos(d+e+c+f-r-s)
        cases += 1
    return cases


def libraries():
    for p, n, cap in product((F(1, 16), F(1, 2), F(1)), (1, 2, 4), (F(1, 3), F(1))):
        law = [(cap * k/n, comb(n, k)*p**k*(1-p)**(n-k)) for k in range(n+1)]
        yield law, p * cap, 1 + 1/(n*p)


def clipping():
    cases = 0
    strict = 0
    for (a, u, c), (b, v, d), t, s in product(
            libraries(), libraries(), (F(1, 64), F(1, 4), F(1)), (F(1, 8), F(1))):
        mu = u*v
        cap = t*s
        overlap = sum(p*q*min(x*y, cap) for x, p in a for y, q in b)
        separate = sum(p*q*min(x, t)*min(y, s) for x, p in a for y, q in b)
        assert overlap >= separate
        assert overlap >= mu*cap/(mu*c*d+cap) >= min(mu, cap/(c*d))/2
        strict += (overlap > separate)
        cases += 1
    return cases, strict


def noisy():
    # Each support record has coordinates input, auxiliary, reveal, report, mass.
    from collections import Counter
    rows = Counter()
    for x, u, r in product(range(3), range(3), range(2)):
        if u == x:
            continue
        z = 3-x-u if r else u
        rows[x, u, z] += F(1, 2)
    assert all(rows[x, u, z] == F(1, 2) for x, u, z in product(range(3), repeat=3)
               if u != x and z != x)
    assert F(64, 63) < F(25, 24) and F(3, 2)**2 > 2
    assert F(3, 5)*F(2, 3) + F(2, 5) == F(4, 5)
    assert F(7, 16) < F(29, 64) < F(15, 32)
    # Under the validity weight, blank count tilts to Bin(n,1/2).
    for n in range(1, 81):
        for k in range(n + 1):
            assert (F(3, 5)**k * F(2, 5)**(n-k) * F(2, 3)**k
                    == F(4, 5)**n * F(1, 2)**n)


if __name__ == "__main__":
    for size in range(1, 8):
        for keys in combinations("xyzabcu", size):
            symbolic(set(keys))
    print("formal entropy coefficients", 127)
    print("wire and seed splits", allocations())
    print("clipping cases and strict gains over separate clipping", clipping())
    noisy()
    print("ternary tilt, strict rational inequalities, 80 lengths")
