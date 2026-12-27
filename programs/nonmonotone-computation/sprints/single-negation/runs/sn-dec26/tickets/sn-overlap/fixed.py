"""Small structural checks for fixed.md. No large-alphabet data needed."""
from collections import Counter
from itertools import combinations, product
from math import comb


def check_law():
    # Enumerate the entire Toeplitz law in small dimensions. Check both
    # orientations, and the indexing of the binary polynomial product.
    checked = products = 0
    for d in range(1, 6):
        for bits in product((0, 1), repeat=d):
            if not any(bits):
                continue
            outputs = [Counter(), Counter()]
            for diag in product((0, 1), repeat=2*d-1):
                for k, a in enumerate((diag, diag[::-1])):
                    y = tuple(sum(x * a[i-j+d-1] for j, x in enumerate(bits)) % 2
                              for i in range(d))
                    outputs[k][y] += 1
                    coeff = [0] * (3*d-2)
                    for i, u in enumerate(a):
                        for j, v in enumerate(bits):
                            coeff[i+j] ^= u & v
                    assert y == tuple(coeff[d-1:2*d-1])
                    products += 1
            for counts in outputs:
                assert len(counts) == 2**d
                assert all(m == 2**(d-1) for m in counts.values())
                checked += 1
    print("uniform laws, matrix products", checked, products)


def merge(bits):
    if len(bits) == 1:
        return bits
    h = len(bits)//2
    pairs = list(zip(bits[:h], bits[h:], strict=True))
    return merge([a & b for a, b in pairs]) + merge([a | b for a, b in pairs])


def network(bits):
    if len(bits) == 1:
        return bits
    h = len(bits)//2
    return merge(network(bits[:h]) + network(bits[h:])[::-1])


def check_color():
    # Each position has one of four availability masks, including both.
    tested = 0
    for n in range(1, 8):
        for flags in product(range(4), repeat=n):
            e = sum(u & 1 for u in flags)
            o = sum(u >> 1 for u in flags)
            available = sum(bool(u) for u in flags)
            # Generate choices directly by iterating over distinct
            # positions and their allowed colors, independently of counts.
            states = {(0, 0)}
            for u in flags:
                extra = {(a+1, parity ^ bit) for a, parity in states
                         for bit in (0, 1) if u & (1 << bit)}
                states |= extra
            for t in range(1, n+1):
                counts = available >= t and any(o >= j and e >= t-j for j in range(1, t+1, 2))
                assert counts == ((t, 1) in states)
                tested += 1
    sorted_count = 0
    for n in (1, 2, 4, 8, 16):
        for word in product((0, 1), repeat=n):
            assert network(list(word)) == sorted(word)
            sorted_count += 1
    print("availability tests, sorted words", tested, sorted_count)


def check_cosets():
    # Tiny field with z^4 = z+1. Verify the additive vanishing
    # polynomials at every point and each two-coset interpolation step
    # on all input monomials (a basis for the linear map).
    def mul(a, b):
        c = 0
        for _ in range(4):
            if b & 1:
                c ^= a
            a <<= 1
            if a & 16:
                a ^= 19
            b >>= 1
        return c

    def value(p, x):
        v = 0
        for a in reversed(p):
            v = mul(v, x) ^ a
        return v

    def rem(p, divisor):
        r = list(p)
        while len(r) >= len(divisor):
            a = r[-1]
            for i, c in enumerate(divisor):
                r[i-len(divisor)] ^= mul(a, c)
            assert r.pop() == 0
        return r

    p = [0, 1]
    checks = 0
    for j in range(4):
        h = 1 << j
        assert len(p) == h+1 and p[-1] == 1 and sum(a != 0 for a in p) <= j+1
        for x in range(16):
            prod = 1
            for u in range(h):
                prod = mul(prod, x ^ u)
            assert prod == value(p, x)
        for base in range(0, 16, 2*h):
            a, b = value(p, base), value(p, base+h)
            assert a != b
            inv = next(z for z in range(16) if mul(z, a ^ b) == 1)
            for k in range(2*h):
                mon = [int(i == k) for i in range(2*h)]
                left = rem(mon, [a]+p[1:])
                right = rem(mon, [b]+p[1:])
                result = left + [0]*h
                for i in range(h):
                    diff = mul(inv, right[i] ^ left[i])
                    for r, c in enumerate([a]+p[1:]):
                        result[i+r] ^= mul(diff, c)
                assert result == mon
                checks += 1
        scale = value(p, h)
        nxt = [0]*(2*h+1)
        for i, c in enumerate(p):
            nxt[i] ^= mul(c, scale)
            nxt[2*i] ^= mul(c, c)
        p = nxt
    assert all(value(p, x) == 0 for x in range(16))
    print("coset interpolation basis tests", checks)


def check_cost():
    # Finite margins with the actual constant alphabet, including the
    # largest allowed gate count. Use every integer, even nonprime values,
    # to check arithmetic only. Primality enters the distance argument.
    q = 2**256
    for t in range(2, 129):
        n, k, m = 16*t, 8*t, 2*t-1
        assert 2**(1+n)*q**(6*t) < q**k
        g = 2**t
        mult = 3**(n+1) * g
        assert mult <= 2**(33*t+2)
        assert mult * 2**(m+1) <= q**t
        assert q**(3*t) >= mult * q**m
        ind = sum(comb(m, j)*q**j for j in range(t))
        assert 2*mult*ind <= q**m
        assert q**(2*t) >= 2**(442*t-3) * 2**(2*m+1) * mult**2
        error = q**t * (1+2**128)**t
        assert error <= 2**(385*t)
        minimum = 2**(442*t-3) - error
        assert minimum >= 2**(442*t-4)
        assert minimum >= 2 * q**t * 2**(186*t-5)
        assert minimum - 2*q**t*g >= 2**(t+1) * 2**(441*t-6)
    print("finite parameter margins", 127)


if __name__ == "__main__":
    check_law()
    check_color()
    check_cosets()
    check_cost()
