"""Exact diagnostics, using count symmetry of the sign emissions."""
from fractions import Fraction as F
from itertools import product
from math import comb


def markers(n):
    e = F(1, 2**n)
    rows = {}
    for m in range(1, n):
        rows[m] = {}
        for k in range(m+1):
            a = (1+e)**k * (1-e)**(m-k)
            b = (1-e)**k * (1+e)**(m-k)
            rows[m][k] = (comb(m, k)*(a+b) / 2**(m+1), (a-b)/(a+b))
        assert sum(p for p, x in rows[m].values()) == 1
        assert sum(p*x for p, x in rows[m].values()) == 0
    tests = 0
    for i in range(1, n):
        pre = rows[i]
        v = sum(p*x*x for p, x in pre.values())
        assert 0 < v <= (i*e)**2
        for j in range(1, n+1-i):
            post = rows[j]
            assert v * sum(p*abs(y) for p, y in post.values())**2 <= (i*j*e**2)**2
            # A list of arbitrary histories has mean posterior a in this interval.
            # Check every single-prefix denominator. Convexity covers arbitrary lists.
            for _, a in pre.values():
                r = 0
                for p, y in post.values():
                    assert F(3, 4) <= 1+a*y <= F(5, 4)
                    r += p*v*y*y / (1+a*y)
                assert 0 < r <= 2*(i*j*e**2)**2
                tests += 1
    return tests


def index(d):
    # Q output probabilities in units of 1/(4*2**d), first component factor 1/2.
    t = 2**d
    masks = 0
    for sign in (1, -1):
        p = [F(1, 2) + sign * F(2*x-t+1, 4*t) for x in range(t)]
        assert min(p) >= F(1, 4) and max(p) <= F(3, 4)
        assert sum(p)/t == F(1, 2)
        assert sum(F(1, 2)+sign*(2*(x >= t//2)-1)*(p[x]-F(1, 2))
                   for x in range(t))/t == F(5, 8)
        # The hidden selector waits with probability 1/t until a fresh fair draw.
        for x in range(t):
            val = F(1, 2*t) + sum(F((x >> (d-j)) & 1, 2**j) for j in range(1, d+1))
            assert F(1, 2) + sign*(val-F(1, 2))/2 == p[x]
            masks += 1
    return masks


def cuts():
    d = 2
    words = {}
    for x, y, i in product(range(4), range(4), range(d)):
        p = F(1, 2) + F(2*(x, y)[i]-3, 16)
        for z in (0, 1):
            words[f"{x:02b}{y:02b}{i}{z}"] = (p if z else 1-p)/32
    assert sum(words.values()) == 1
    count = 0
    for first in range(5):
        for last in range(first+2, 7):
            for k in range(first+1, last):
                a, b, ab = {}, {}, {}
                for w, p in words.items():
                    u, v = w[first:k], w[k:last]
                    for table, key in ((a, u), (b, v), (ab, (u, v))):
                        table[key] = table.get(key, 0) + p
                for (u, v), p in ab.items():
                    assert F(1, 3) <= p/(a[u]*b[v]) <= 3
                    count += 1
    return count


if __name__ == "__main__":
    print("marker denominators", markers(24), "selector branches",
          sum(index(d) for d in (2, 4, 8)), "interval cells", cuts())
