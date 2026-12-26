"""Whole-cube tests of the layer replacement, using parallel truth tables."""
from itertools import product
from math import comb


MAJ = sum(1 << j for j in range(8) if j.bit_count() >= 2)


def up_table(n, f):
    return all(not ((f >> x) & 1) or ((f >> (x | 1 << i)) & 1)
               for x in range(1 << n) for i in range(n))


def covers(n, b):
    h = n // 2
    gap = comb(n-3, h-2) - comb(n-3, h-3)
    occupied = max(comb(n-b, k-r) for k in range(h-1, h+2) for r in (1, b-1))
    return occupied, gap


class Circuit:
    """Each binary construction costs one. Reusing a computed mask is free."""

    def __init__(self, n):
        self.n = n
        self.cost = 0
        self.one = (1 << (1 << n)) - 1
        self.bits = [(self.one // ((1 << (1 << i))+1)) << (1 << i)
                     for i in range(n)]
        self.atleast = [self.one] + [0]*n
        for i, x in enumerate(self.bits):
            for k in range(i+1, 0, -1):
                self.atleast[k] = self.disj(self.atleast[k], self.conj(self.atleast[k-1], x))

    def conj(self, a, b):
        self.cost += 1
        return a & b

    def disj(self, a, b):
        self.cost += 1
        return a | b

    def lex(self, c):
        if not 0 < c < (1 << self.n):
            return self.one if c <= 0 else 0
        i = (c & -c).bit_length() - 1
        gate = self.bits[i]
        for j in range(i+1, self.n):
            op = self.conj if (c >> j) & 1 else self.disj
            gate = op(gate, self.bits[j])
        return gate

    def switch(self, d):
        hit, dual = 0, self.one
        for i in range(d):
            a, b = self.bits[i], self.bits[d+i]
            hit = self.disj(hit, self.conj(a, b))
            dual = self.conj(dual, self.disj(a, b))
        s, t = self.bits[2*d:2*d+2]
        return self.disj(self.conj(s, self.disj(t, hit)), self.conj(t, dual))


def small_window():
    # With b=4 an assignment forced by the layer below is deleted.
    n, b = 14, 4
    x, y = 8747, 8751
    h = n//2
    gap = covers(n, b)[1]
    assert (x | 4) == y and (x.bit_count(), y.bit_count()) == (h-1, h)
    assert sum(z.bit_count() == h-1 for z in range(1 << (n-1), x+1)) > gap
    assert (y >> (n-b)) == 1 << (b-1)
    assert not (Circuit(n).switch(h-b) >> y) & 1
    print(f"adverse n={n} b={b} true {x} < false {y}")


def check(n, b):
    h, d = n//2, n//2-b
    assert n == 2*h and d >= 2 and b >= 2
    occupied, gap = covers(n, b)
    assert occupied <= gap
    c = Circuit(n)
    layer = [[] for _ in range(n+1)]
    for x in range(1 << n):
        layer[x.bit_count()].append(x)
    half = 1 << (n-1)
    width = 1 << (n-b)
    switch = c.switch(d)
    # The desired truth table on the special layer, extended positively.
    central = c.disj(c.lex(half+width), c.conj(c.lex(half-width), switch))
    funcs = [f for f in range(256) if up_table(3, f)]
    assert len(funcs) == 20
    answers = {}
    for f in funcs:
        table = 0
        for k, words in enumerate(layer):
            # Original truth table has the pivots in its three low positions.
            a = sum((f >> (x & 7)) & 1 for x in words)
            cut = words[-a] if a else 1 << n
            gate = central if f == MAJ and k == h else c.lex(cut)
            table = c.disj(table, c.conj(c.atleast[k], gate))
        for k, words in enumerate(layer):
            # Compute counts a second way, without a table enumeration.
            a = sum(comb(n-3, k-i.bit_count()) for i in range(8)
                    if (f >> i) & 1 and 0 <= k-i.bit_count() <= n-3)
            mask = c.atleast[k] ^ (c.atleast[k+1] if k < n else 0)
            assert (mask & table).bit_count() == a
            if f != MAJ or k != h:
                cut = words[-a] if a else 1 << n
                assert mask & table == mask & (c.one << cut)
        for j, bit in enumerate(c.bits):
            assert not ((table & (c.one ^ bit)) << (1 << j)) & ~table
        answers[f] = table

    comparable = [(f, g) for f in funcs for g in funcs if not (f & ~g)]
    for f, g in comparable:
        assert not answers[f] & ~answers[g]
    # Compose all 27 statuses by the positive upper-set formula.
    statuses = list(product(range(3), repeat=3))
    def residual(s):
        return sum(1 << x for x in range(8)
                   if sum(y == 2 or (y == 1 and (x >> i) & 1)
                          for i, y in enumerate(s)) >= 2)
    for s in statuses:
        total = 0
        for t in statuses:
            if all(i <= j for i, j in zip(t, s)):
                total |= answers[residual(t)]
        assert total == answers[residual(s)]

    # Check the stronger restriction on every weight of the two arrays.
    base = half | (((1 << (b-2))-1) << (2*d+2)) | (1 << (2*d))
    assert base.bit_count() == b
    mask = (1 << d) - 1
    restricted = (answers[MAJ] >> base) & ((1 << (1 << (2*d)))-1)
    assert restricted.bit_count() > 0
    alternating = 0
    for z in range(1 << (2*d)):
        x, y = z & mask, z >> d
        weight = z.bit_count()
        value = (restricted >> z) & 1
        assert value == int(weight >= d and y != (mask ^ x))
        alternating += (-1)**weight * value
    assert alternating == (-1)**d * (comb(2*d-1, d-1) - 2**d)

    # Test the layer of weight h with the two complementary encodings.
    l = d//2
    small = (1 << l) - 1
    def rail(x):
        return x | ((small ^ x) << l)
    for x, y in product(range(1 << l), repeat=2):
        z = rail(x) | ((mask ^ rail(y)) << d)
        assert (base | z).bit_count() == h
        assert (restricted >> z) & 1 == (x != y)
    print(f"n={n} b={b} d={d} window={occupied} gap={gap} "
          f"comparable={len(comparable)} statuses={len(statuses)} "
          f"gates_for_all_tables={c.cost} alternating={alternating}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    small_window()
    for n, b in ((14, 5), (16, 6), (18, 6), (20, 6)):
        check(n, b)
    for n in range(32, 1002, 2):
        b = 1 + (n*n-1).bit_length()
        occupied, gap = covers(n, b)
        assert occupied <= 1 << (n-b) <= gap
    print("asymptotic choice checked on 486 even lengths")
