"""Finite controls for the three shifts, using the field of order 16."""
from collections import Counter
from fractions import Fraction
from itertools import product
from functools import reduce
from operator import xor


def mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= 0b10011
    return out


F = range(16)
M = [[mul(a, b) for b in F] for a in F]


def power(a, n):
    out = 1
    for _ in range(n):
        out = M[out][a]
    return out


def value(h, z):
    a, b, c = h
    return a ^ M[b ^ M[c][z]][z]


def dot(a, b):
    return reduce(xor, (M[x][y] for x, y in zip(a, b)), 0)


def check_equations():
    # D=4, t=2, d=1. The four field elements pack all 16 bits of
    # a binary constraint. Shifting the same polynomial by 0 and 1
    # gives the two rows below after extension of scalars.
    roots = Counter()
    for row in product(F, repeat=4):
        a, b, c, d = row
        h = (M[b][d] ^ M[c][c], M[c][b] ^ M[a][d], M[a][c] ^ M[b][b])
        if not any(h):
            x, y, _ = row[:3] if any(row[:3]) else row[1:]
            h = (y, x, 0) if (x or y) else (1, 0, 0)
        assert any(h) and dot(row[:3], h) == dot(row[1:], h) == 0
        count = sum(value(h, z) == 0 for z in F)
        assert count <= 2
        roots[count] += 1
    print("all binary constraints by number of distinct roots", sorted(roots.items()))


def packed(i, x):
    return sum(power(x, a * (1 << i)) << (4*a) for a in range(4))


def image(rows):
    # All words induced by binary linear tests. Fibers have equal size.
    words = {0}
    for j in range(16):
        column = sum(((v >> j) & 1) << i for i, v in enumerate(rows))
        words |= {word ^ column for word in words}
    return words


def check_shifts():
    assert all(power(x, 15) == 1 for x in F if x)
    assert len({power(x, 3) for x in F}) < 16
    # Adversarial roots cover exactly 6 addresses in the three blocks.
    h = []
    for i in range(3):
        assert len({power(x, 1 << i) for x in F}) == 16
        a, b = [power(2*i + bit, 1 << i) for bit in (0, 1)]
        h.append((M[a][b], a ^ b, 1))
    for size in (6, 7, 8):
        addresses = range(size)
        c = []
        for x in addresses:
            v = 1
            for i in range(3):
                v = M[v][value(h[i], power(x, 1 << i))]
            c.append(v)
        assert sum(v != 0 for v in c) == size - 6
        moments = []
        for shift in range(8):
            lhs = 0
            for x in addresses:
                triple = 1
                for i in range(3):
                    z = power(x, 1 << i)
                    bit = (shift >> i) & 1
                    coefs = [0]*bit + list(h[i]) + [0]*(1-bit)
                    row = [power(z, j) for j in range(4)]
                    # Evaluate the extended vector on the actual bit expansion.
                    vector = [M[a][1 << j] for a in coefs for j in range(4)]
                    bits = [(packed(i, x) >> j) & 1 for j in range(16)]
                    evaluation = dot(vector, bits)
                    assert evaluation == dot(coefs, row)
                    triple = M[triple][evaluation]
                lhs ^= triple
            assert lhs == dot(c, [power(x, shift) for x in addresses])
            moments.append(lhs)
        assert any(moments[:size]) == (size > 6)
        A, B, C = [image([packed(i, x) for x in addresses]) for i in range(3)]
        kernel = {v for v in range(1 << size)
                  if all((v & z).bit_count() % 2 == 0 for z in C)}
        bias = Fraction(sum((x & y) in kernel for x in A for y in B), len(A) * len(B))
        print("size", size, "moments", moments, "image sizes",
              [len(A), len(B), len(C)], "uniform triple bias", bias)


if __name__ == "__main__":
    check_equations()
    check_shifts()
