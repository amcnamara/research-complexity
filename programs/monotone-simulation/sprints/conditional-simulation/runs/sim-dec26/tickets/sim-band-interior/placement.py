"""Consistency controls on the literal edge placement and the count relation."""
from itertools import combinations, product
from math import comb, isqrt


def tree(bits):
    layer = [[b] for b in bits]
    k = 0
    while len(layer) > 1:
        nxt = []
        for a, b in zip(layer[::2], layer[1::2]):
            z, carry = [], 0
            for p, q in zip(a, b):
                k += 1
                z.append(p ^ q ^ carry)
                carry = p*q | p*carry | q*carry
            nxt.append(z+[carry])
        layer = nxt
    return sum(c << i for i, c in enumerate(layer[0])), k


def counters():
    checks = 0
    for u in range(2, 15):
        depth = (u-1).bit_length()
        p = 1 << depth
        for bits in product((0, 1), repeat=u):
            value, k = tree(list(bits)+[0]*(p-u))
            assert value == sum(bits) and k == 2*p-depth-2
            checks += 1
    return checks


def cells():
    # On four cells of order 3, an active two-set is one of three edges.
    # The truth table includes all enables, even non-prefix masks.
    def bit(mask, pos):
        return (mask >> pos) & 1
    bad = [0]*4
    for x in range(1 << 16):
        expected = any(bit(x, c) and ((x >> (4+3*c)) & 7) for c in range(4))
        active = [(a, b) for a, b in product(range(2), repeat=2) if bit(x, 2*a+b)]

        def check(left, right, edge):
            return bit(x, 4+3*(2*left+right)+edge)
        actual = any(check(a, b, e) for a, b in active for e in range(3))
        assert actual == expected
        if not actual:
            bad[0] += any(check(i, b, e) for _, b in active for i, e in product(range(2), range(3)))
            bad[1] += any(check(a, i, e) for a, _ in active for i, e in product(range(2), range(3)))
            bad[2] += bool(active)  # choose all right bits zero
            bad[3] += bool(active)  # choose both sides empty, losing the count
    assert all(bad)
    return bad


def dimensions():
    checks = 0
    for u in range(2, 80):
        depth = (u-1).bit_length()
        p = 1 << depth
        cnt = 2*p-depth-2
        for j in range(1, 91):
            l = isqrt(j-1)+1
            size = (u+1)*2*l+2*u+8*cnt
            parts = 2*u+2+cnt
            for v in (80*l*u, 80*l*u+1):
                B = (v+1)//2
                assert parts <= B and size <= v//2
                assert size+B-parts <= v
                assert j*(comb(u, 2)+1)-1 <= comb(v, 2)
                checks += 1
    for u in range(3, 12):
        for j in range(1, 11):
            l = isqrt(j-1)+1
            flags = set()
            for c in range(j):
                a, b = divmod(c, l)
                flags.add((('row', a), ('col', b)))
                for p, q in combinations(range(u), 2):
                    flags.add((('L', p, a), ('R', q, b)))
            assert len(flags) == j*(1+comb(u, 2))
    return checks


if __name__ == "__main__":
    print("adder trees", counters())
    print("false positives without row, column, equality, count", cells())
    print("sizes", dimensions())
