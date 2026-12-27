"""Exact controls for cutoff.md. No search for a high-rank labeling."""

from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def graph_words(q, d, p):
    assert all(q % k for k in range(2, isqrt(q) + 1)) and p >= q*q
    assert 1 <= d < q
    words = []
    for f in product(range(q), repeat=d + 1):
        v = [0]*p
        for x in range(q):
            y = sum(c*x**j for j, c in enumerate(f)) % q
            v[q*x + y] = 1
        words.append(tuple(v))
    assert len(words) == q**(d + 1)
    assert all(dot(v, v) == q for v in words)
    assert max(dot(u, v) for u, v in combinations(words, 2)) == d
    return words


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def signed(words):
    return [tuple(s*x for x in a) for s in (1, -1) for a in words]


def left(a, t):
    mass = list(map(abs, a))
    mass[0] += t - sum(mass)
    out = tuple(F(m + s*x, 2) for m, x in zip(mass, a, strict=True)
                for s in (1, -1))
    assert min(out) >= 0
    return out


def right(b, sign):
    out = tuple(1 - sign*s*x for x in b for s in (1, -1))
    assert min(out) >= 0
    return out


def example(q, d, p):
    v = graph_words(q, d, p)
    eye = [tuple(int(i == j) for j in range(p)) for i in range(p)]
    a = [tuple(d*x for x in u) for u in eye] + v[::2]
    b = eye + v[1::2]
    assert all(dot(a[i], b[j]) == d*(i == j)
               for i in range(p) for j in range(p))
    a, b = signed(a), signed(b)
    assert max(abs(dot(x, y)) for x in a for y in b) == d
    # A point's own missing equation is impossible strictly below q.
    for scale in (F(q, 2), q - F(1, 10**60)):
        assert all(scale - dot(x, x) < 0 for x in v)
    # Equality admits every test point, including the omitted ones.
    for x in v:
        assert dot(left(x, q), right(x, 1)) == 0
    return a, b


def dictator(q, d, p):
    a, b = example(q, d, p)
    n = 2 + (max(len(a), len(b)) - 1).bit_length()
    zero = (0,)*p
    # x, y here are suffixes after removing the fixed dictator bit.
    # Their top bits are the reserved oriented mismatch.
    h = 1 << (n - 2)
    a = [zero]*h + a + [zero]*(h - len(a))
    b = b + [zero]*(2*h - len(b))
    assert len(a) == len(b) == 2*h
    for eps, sign in product((F(1), F(2, 5), F(1, 2**37)), (1, -1)):
        # Existing product replaces the one reserved summand by 2p terms.
        u = [left(x, q/eps) if i >= h else (0,)*(2*p) for i, x in enumerate(a)]
        v = [right(y, -sign) if j < h else (0,)*(2*p) for j, y in enumerate(b)]
        # The added correction also has to work outside the rectangle.
        l, r = [left(x, q) for x in a], [right(y, sign) for y in b]
        worst = 0
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                factors = [1 - eps, int(i < h <= j)]
                for k in range(n-2):
                    f, g = (i >> k) & 1, (j >> k) & 1
                    factors.extend((f*(1-g), (1-f)*g))
                assert len(factors) + len(u[i]) == 2*n - 2 + 2*p
                prod = sum(factors) + eps/q * dot(u[i], v[j])
                fix = eps/q * dot(l[i], r[j])
                dist = 1 + (i ^ j).bit_count()
                err = dist - eps - prod
                assert err == -sign * eps/q * dot(x, y)
                worst = max(worst, abs(err))
                assert prod + fix == dist and min(prod, fix) >= 0
        assert worst == d*eps/q
    print(f"N={n}, both signs, three shifts, all {4*h*h} input pairs each")


def count(q, a, c):
    # Integer certificate of (1), taking the next power of two upward.
    assert all(q % k for k in range(2, isqrt(q)+1))
    p, d = q*q, 6*a
    assert d < q
    w, m = c*p**a, q**(d+1)
    k = p + 1 + w
    bits = k*k*((24*(w+1)*m - 1).bit_length() + k + w + 1)
    assert bits < m - 1
    n = 2 + (2*(m+p)-1).bit_length()
    print(f"p={p}, D={d}, w={w}, N={n}, sign bits <= {bits} < m-1={m-1}")


if __name__ == "__main__":
    dictator(3, 1, 10)
    example(5, 2, 26)
    for a in range(1, 5):
        count(101, a, 2)
