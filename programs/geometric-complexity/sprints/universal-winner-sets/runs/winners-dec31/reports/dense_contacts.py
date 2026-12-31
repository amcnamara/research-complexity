"""Finite identities behind the density test. All calculations are exact."""
from fractions import Fraction as F
from itertools import product


def bits(x, n):
    return [(x >> j) & 1 for j in range(n)]


def label(a, table):
    return sum(((a & row).bit_count() % 2) << j for j, row in enumerate(table))


def orient(x, m):
    return x + ((m - x.bit_count()) << m)


def trace(a, c, choices):
    u = v = charge = 0
    for j, active in enumerate(choices):
        x, y = (a >> j) & 1, (c >> j) & 1
        r = u ^ (active & x)
        s = v ^ (active & y)
        inc = (u != v) + (x != y) - (r != s)
        assert inc >= 0
        charge += inc
        u, v = r, s
    return charge, u != v


def replay(d, m):
    words = range(1 << d)
    tables = list(product(words, repeat=m))
    pairs = collisions = 0
    for table in tables:
        for a, c in product(words, repeat=2):
            b, e = label(a, table), label(c, table)
            y, z = orient(b, m), orient(e, m)
            assert (b == e) == (y & ~z == 0)
            h, p = (a ^ c).bit_count(), (b ^ e).bit_count()
            g = m.bit_length()
            q = (y ^ z).bit_count() - p
            assert sum(trace(a, c, bits(r, d))[0] for r in table) == m*h - p
            u = v = cost = 0
            for i, j in zip(bits(b, m), bits(e, m)):
                r, s = u + 1-i, v + 1-j
                w = (u != v) + (i != j) - (r != s)
                assert w >= 0
                cost += w
                u, v = r, s
            diff = g*(u != v) - q
            assert diff >= 0 and g*cost + diff == g*p - q
            payment = 0
            for x in bits(a, d):
                for i, j in zip(bits(y, m+g), bits(z, m+g)):
                    payment += (1-i)*j + (1-x)*i*(1-j) + x*i*(1-j)
            assert payment == d*(p+q)
            assert d*(1+g)*(m*h-p)+d*(g*p-q)+payment == d*m*(1+g)*h
            pairs += 1
    for a, x in product(words, repeat=2):
        if not x or x & a:
            continue
        for c in words:
            if (x & c).bit_count() != 1:
                continue
            assert sum(label(a, t) == label(c, t) for t in tables)*2**m == len(tables)
            collisions += 1
    return pairs, collisions


def tilted():
    count = 0
    for i in range(1, 10):
        p = F(i, 10)
        for j in range(1, 10):
            t = F(j, 20)
            mu = (1-p)*(2-t)/(2*(1-t))
            if mu > 1:
                continue
            a = (1-t)/(2-t)
            assert (mu*a, mu*(1-a)*(1-t), (1-mu)+mu*(1-a)*t) == ((1-p)/2, (1-p)/2, p)
            for q in (2, 4, 8):
                v = 1-t
                w = v - v**q
                k = (1+v)*w/v
                for n in range(9):
                    for r in range(n+1):
                        assert a**r * (1-a)**(n-r) * k**n <= w**r
                        count += 1
    return count


if __name__ == "__main__":
    print("tilted row checks", tilted())
    print("corner pairs, collision tests", replay(3, 3), replay(4, 2))
