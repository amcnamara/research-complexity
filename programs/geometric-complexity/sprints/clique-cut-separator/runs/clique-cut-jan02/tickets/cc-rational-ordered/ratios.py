"""Finite controls for the rank estimate, signed segment list and interpolation."""
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt, prod


def walsh(values):
    a = list(values)
    h = 1
    while h < len(a):
        for i in range(0, len(a), 2*h):
            for j in range(i, i+h):
                a[j], a[j+h] = a[j]+a[j+h], a[j]-a[j+h]
        h *= 2
    return a


def folded():
    m, t = 4, 2
    n = 1 << (m*t)
    blocks = [(2**m-1) << (j*m) for j in range(t)]

    def char(u, mask):
        return (-1)**((u & mask).bit_count())

    def ratio(u, j):
        p = 2048*(1-((u >> (j*m)) & 1))
        return p, p+((u >> ((1-j)*m+1)) & 1)

    good = [u for u in range(n) if all(
        char(u, mask) == 1 and ratio(u, j)[0] == 2048 for j, mask in enumerate(blocks))]
    assert any(ratio(u, 0)[1] == 0 for u in range(n))
    seen = 0
    inner = {u: Q() for u in good}
    for a in range(n):
        smaller = [block ^ (block & a) if (block & a).bit_count() > m//2
                   else block & a for block in blocks]
        reduced = sum(smaller)
        if reduced.bit_count() > 2:
            continue
        seen += 1
        poly = []
        for u in range(n):
            pairs = [ratio(u, j) for j in range(t)]
            p = char(u, reduced)*prod(pair[int(s == (block & a))]
                                      for pair, block, s in zip(pairs, blocks, smaller))
            poly.append(p)
            if u in inner:
                cell = Q(p, prod(y for x, y in pairs))
                assert abs(cell) <= 1
                inner[u] += cell*char(u, a)
        assert all(not v or j.bit_count() <= reduced.bit_count()+t
                   for j, v in enumerate(walsh(poly)))
    assert min(inner.values()) >= seen*Q(2047, 2048)**t
    assert all(sum(char(u, j)*char(v, j) for j in range(n)) == n*int(u == v)
               for u in good for v in good)
    return seen, len(good)


def tails():
    checks = 0
    for m in range(1, 97):
        d = sum(comb(m, i)*abs(2*i-m) for i in range(m+1))
        assert (2*d)**2 >= m*4**m
        for t in (1, 5, 10, 24, 48):
            n = t*m
            bound = (8*n-isqrt(m*t*t))//16
            # Include the rounded endpoint only when it still lies below the cutoff.
            while (8*n-16*bound)**2 < m*t*t:
                bound -= 1
            v = 1
            count = v
            for i in range(bound):
                v = v*(n-i)//(i+1)
                count += v
            assert count*129**t <= (1 << n)*128**t
            checks += 1
    return checks


def initial_sums(data):
    s = 0
    for v in data:
        s += v
        yield s


def split(data, limit):
    if max(map(abs, initial_sums(data))) <= limit:
        return [data]
    pivot = len(data)//2
    return split(data[:pivot], limit)+split(data[pivot:], limit)


def forests():
    checks = cuts = 0
    for n in (4, 8, 16):
        bound = isqrt(n)
        for data in product((-1, 1), repeat=n):
            leaves = split(data, bound)
            out = []
            for block in leaves:
                sign = -1 if sum(out)*sum(block) > 0 else 1
                out.extend(sign*x for x in block)
                assert abs(sum(out)) <= bound
            assert max(map(abs, initial_sums(out))) <= 2*bound
            checks += 1
            cuts += len(leaves)-1
    return checks, cuts


def interpolation():
    checks = 0
    q = 7
    for m in range(1, 41):
        for radius in (1, 2, 3, 5, 8):
            I = [i for i in range(m+1) if abs(m-2*i) <= radius]
            C = 16*q*(m+1)**(len(I)+1)
            for z in range(m+1):
                p = sum(prod(Q(z-j, i-j) for j in I if j != i) for i in I if i % 2)
                den = 1+C*prod((z-i)**2 for i in I)
                v = Q(p, den)
                assert abs(v-int(z in I and z % 2)) <= Q(1, 16*q)
                checks += 1
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Folded columns and selected rows", *folded())
    print("Binomial tail checks", tails())
    print("Signed prefixes and internal splits", *forests())
    print("Rational parity approximations", interpolation())
