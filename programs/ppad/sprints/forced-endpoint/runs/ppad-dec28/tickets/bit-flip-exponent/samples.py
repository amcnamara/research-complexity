"""Deterministic affine samples. All tests of the inequality use integers."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from random import Random


def remainder(a, modulus):
    while a.bit_length() >= modulus.bit_length():
        a ^= modulus << (a.bit_length()-modulus.bit_length())
    return a


@cache
def modulus(d):
    assert d >= 2 and d & (d-1) == 0
    degree = d.bit_length()-1
    for candidate in range(d, 2*d):
        if all(remainder(candidate, b) for b in range(2, 2 << (degree//2))):
            return candidate
    raise AssertionError(d)


def times(x, y, poly):
    a = 0
    while y:
        if y & 1:
            a ^= x
        x <<= 1
        y >>= 1
    return remainder(a, poly)


def buckets(h, t, c):
    """Bucket indices for one integer channel."""
    d = h//t
    assert 0 <= c < h and 1 <= t <= d and t & (t-1) == 0 and d*t == h
    a, b = divmod(c, t)
    for x in range(d):
        j = (times(a, x, modulus(d)) & (t-1)) ^ b
        yield x*t+j


def trunc_div(z, d):
    return z//d if z >= 0 else -((-z)//d)


def sample(h, t, c, u, entry):
    value = sum(entry(i*u+j) for i in buckets(h, t, c) for j in range(u))
    return trunc_div(value, h//t)


def audit(h, t, rng):
    d = h//t
    table = [tuple(buckets(h, t, c)) for c in range(h)]
    assert all(len(set(row)) == d for row in table)
    counts = Counter(i for row in table for i in row)
    assert all(counts[i] == d for i in range(h))
    for x, y in combinations(range(d), 2):
        both = Counter((row[x] % t, row[y] % t) for row in table)
        assert len(both) == t*t and set(both.values()) == {d//t}

    def check(z, u):
        # h times the real error and h times the rounded error.
        q = sum(z)
        sums = [sum(z[i] for i in row) for row in table]
        err = sum(abs(t*s-q) for s in sums)
        rounded = sum(abs(h*trunc_div(s, d)-q) for s in sums)
        assert err**2 <= (2*h*u)**2*h*t
        assert rounded <= err+h*h

    tests = 0
    if h <= 8:
        for z in product((-1, 0, 1), repeat=h):
            check(z, 1)
            tests += 1
    for u in (1, 5, 17):
        for _ in range(12):
            check([rng.randint(-u, u) for _ in range(h)], u)
            tests += 1
        for row in table[:12]:
            selected = set(row)
            check([u if i in selected else -u for i in range(h)], u)
            tests += 1
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng = Random(71113)
    cases = [(2**m, 2**j) for m in range(1, 9) for j in range(1, m//2+1)]
    cases += [(2**m, 1) for m in range(1, 6)]
    print(len(cases), "designs,", sum(audit(*p, rng) for p in cases), "error checks")
