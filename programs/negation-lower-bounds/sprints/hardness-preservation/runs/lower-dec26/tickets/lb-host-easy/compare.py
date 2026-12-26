"""Exact prices for the two constant roots, with independent integer checks."""
from itertools import product
from math import isqrt


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def layout(loglog):
    L = 2**loglog
    n = 2**L
    m = L**2 * loglog**3
    while not prime(m):
        m += 1
    w = isqrt(n // 8)
    Q = w * (w - 1) // 2
    j = (Q // m).bit_length() - 1
    t = 2 * (2**j - 1)
    assert m * 2**j <= Q < m * 2**(j + 1)
    assert t*m + Q <= n and Q <= n // 16 and n <= 32*Q
    D = 0
    while m**(D+1) <= n:
        D += 1
    assert m**D <= n < m**(D+1)
    u = m // D
    K = t*u
    q = K.bit_length()
    a = L - loglog
    lost = (loglog + 1).bit_length()
    witness = a - lost
    room = (2**witness - 1) // t
    assert 2**(q - 1) < K + 1 <= 2**q
    assert t*room < 2**witness <= t*(room + 1)
    assert j < witness < q
    return L, m, j, D, u, q, a, witness, room


def upsets():
    # A product of two two-bit cubes.
    successors = [(i, i | b) for i in range(16) for b in [1, 2, 4, 8] if not i & b]
    return [f for f in range(1 << 16) if all((f >> i & 1) <= (f >> j & 1)
                                             for i, j in successors)]


def restrictions():
    maps = upsets()
    assert len(maps) == 168
    # Enumerate every increasing rank in 0,1,2 via its nested high sets.
    ranks = 0
    tests = 0
    for first in maps:
        for second in maps:
            if second & ~first:
                continue
            ranks += 1
            r = [(first >> i & 1) + (second >> i & 1) for i in range(16)]
            for fx, fy in product((lambda x: x == 3, lambda x: x != 0), repeat=2):
                for root in [0, 1]:
                    def answer(x, y):
                        return (int(fx(x)) + int(fy(y)) + root) >= 2
                    extreme = 0 if root else 3
                    targets = [x for x in range(4) if fx(x) != root]
                    pivot = (max if root else min)(targets, key=lambda x: r[4*x + extreme])
                    c = r[4*pivot + extreme]
                    bounds = ((0, c), (c, 2)) if root else ((c, 2), (0, c))
                    assert sum(h - l for l, h in bounds) == 2
                    for j, (low, high) in enumerate(bounds):
                        for p in range(4):
                            x, y = (p, extreme) if j == 0 else (pivot, p)
                            a = answer(x, y)
                            assert a == (fx(p) if j == 0 else fy(p))
                            raw = r[4*x + y]
                            assert (raw >= low or not a) and (raw <= high or a)
                            clip = min(high, max(low, raw)) - low
                            for request in range(7):
                                actual = (request == 0 or
                                          (request <= 2*(high-low)+1 and
                                           2*raw+a >= 2*low+request))
                                assert actual == (2*clip+a >= request)
                                tests += 1
    return ranks, tests


if __name__ == "__main__":
    print("L m j D u q B witness allowed_width")
    for exponent in range(5, 12):
        print(*layout(exponent))
    print("nested rank maps and translated cuts", restrictions())
