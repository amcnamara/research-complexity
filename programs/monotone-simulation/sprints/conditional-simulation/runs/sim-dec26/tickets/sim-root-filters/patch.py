"""Exhaust the supplier on a finite increasing function with two witnesses."""

from itertools import product


def mask(items):
    return sum(1 << i for i in items)


m, l, r = 14, 5, 3
s = r - 1
all_bits = (1 << m) - 1
I = mask(range(5))
Q = mask(range(4, m))
J = mask(range(4, 11))
other = mask([0, 1, 2, 3, 11])
e = 1 << 11
hi_blocks = (mask(range(5, 10)), mask([4, 10]))
fillers = (1 << 12, 1 << 13)
p = l + 1
a = m - l


def subset(u, v):
    return not u & ~v


def h(x):
    return subset(I, x) or subset(other, x)


def gates(x, u):
    # Packed output bits. Head entries indexed by child 0,1.
    old = (x, min(2*u, m+s), 3 * h(x))
    inside = (x & Q).bit_count()
    total = x.bit_count() + u
    drop = max((x & ~(1 << i)).bit_count() for i in range(l))
    g = (x & ~Q).bit_count() > r and bool(x & ~I) and drop + u >= m
    f = inside + u >= m and (x & J).bit_count() >= l
    t = total >= m and subset(I, x)
    z, adr, head = old if g else (0, 0, 0)
    if f or t:
        adr, head = max(adr, a), head | 2
    z |= (x & J if f else 0) | (I if t else 0)
    assert subset(z, x) and 0 <= adr <= m+s and head in (0, 2, 3)
    return z, adr, head


def bits(triple):
    z, adr, head = triple
    return z | (((1 << adr)-1) << m) | (head << (2*m+s))


def subwords(w):
    x = w
    while True:
        yield x
        if x == 0:
            return
        x = (x-1) & w


def candidates():
    for first in subwords(hi_blocks[0]):
        for second in subwords(hi_blocks[1]):
            if (first.bit_count(), second.bit_count()) == (4, 1):
                yield first | second


def main():
    tab = [[bits(gates(x, u)) for u in range(m+r+1)] for x in range(1 << m)]
    tests = order = 0
    for x, line in enumerate(tab):
        u = m-x.bit_count() + (0 if h(x) else r)
        z, adr, head = gates(x, u)
        q = z.bit_count() + adr
        child = q > m+s or q >= m and h(z)
        assert (head >> child) & 1 == h(x)
        tests += 1
        for j in range(m):
            if not (x >> j) & 1:
                larger = tab[x | (1 << j)]
                assert all(subset(v, w) for v, w in zip(line, larger))
                order += len(line)
        assert all(subset(v, w) for v, w in zip(line, line[1:]))
        order += len(line)-1
    print("ordered covers and required tests", order, tests)

    def trace(x, expect):
        u = m-p
        for _ in range(2*(r+1)):
            x, adr, head = gates(x, u)
            assert (x, adr, head) == (expect, a, 2)
            u = adr+1
            assert m+1 <= x.bit_count() + u <= m+r

    replayed = probes = 0
    for F in fillers:
        trace(F | I, I)
        trace(F | J | e, J)
        replayed += 2
        for W in candidates():
            assert not h(F | W) and subset(F | W, F | J | e)
            trace(F | W, W)
            replayed += 1
    for W in list(candidates()) + [I]:
        for x, u in product(subwords(W), range(m+r+1)):
            expected = (W, a, 2) if x == W and u >= a else (0, 0, 0)
            assert gates(x, u) == expected
            probes += 1
    print("paired traces with repetitions and terminal probes", replayed, probes)
    print("all false extensions per paired upper row", len(set(candidates())))


if __name__ == "__main__":
    main()
