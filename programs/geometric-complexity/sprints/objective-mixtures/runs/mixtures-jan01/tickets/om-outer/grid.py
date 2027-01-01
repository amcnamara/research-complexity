"""Exact tests of grid isolation, optional guards and uniform marginals in grid.md."""
from collections import Counter
from itertools import product
from math import comb


def loss(h):
    return (h - 1)*(h - 2)//2


def fixture(primes, d):
    assert all(p > d and all(p % i for i in range(2, p)) for p in primes)
    strings = list(product(*map(range, primes)))
    N = len(strings)
    blocks = list(product(strings, repeat=2))
    s = len(primes)
    P = ("pin",)

    def addr(a, b, j):
        return tuple((b[i] + j*a[i]) % p for i, p in enumerate(primes))

    def label(a, b, j, use):
        return ("data", j, addr(a, b, j), use)

    def guard_mask(a, b):
        return {("slope", a)} | {("prefix", b[:i+1], a[i]) for i in range(s)}

    def guard_word(a, b):
        return {("slope", z) for z in strings if z != a} | {
            ("prefix", b[:i] + (t,), a[i]) for i, p in enumerate(primes)
            for t in range(p) if t != b[i]}

    def payload(a, b):
        return {label(a, b, j, True) for j in range(1, d+1)}

    profiles = Counter()
    for c, e in blocks:
        W, Y = guard_word(c, e), payload(c, e)
        for a, b in blocks:
            h = len(W & guard_mask(a, b))
            z = len(Y & payload(a, b))
            if (a, b) == (c, e):
                assert (h, z) == (0, d)
            else:
                assert 1 <= h <= h + z <= 2
            profiles[h, z] += 1
    print("digit sizes", primes, "positions", d, "block profiles", sorted(profiles.items()))

    # Explicit r and padding for every mask. Smaller than the asymptotic
    # allocation suffices for these fixtures.
    nonfill = 1 + N + sum(p*len(set(b[:i+1] for b in strings))
                          for i, p in enumerate(primes)) + 2*d*N
    r = max(1 + d + s, N + 1, (nonfill+1)//2)
    assert nonfill + r <= 3*r

    def pad(A):
        assert len(A) <= r
        return A | {("pad", i) for i in range(r-len(A))}

    def bit(S, j):
        return bool(S & (1 << (j-1)))

    def masks(menu):
        for (a, b), S in menu.items():
            yield pad(guard_mask(a, b) |
                      {label(a, b, j, bit(S, j)) for j in range(1, d+1)})
        for a, j in product(strings, range(1, d+1)):
            yield pad({P} | {label(a, b, j, not bit(menu[a, b], j)) for b in strings})

    def word(a, b, X):
        return {P} | guard_word(a, b) | {
            label(a, b, j, True) for j in range(1, d+1) if bit(X, j)}

    # Use integer bitsets to compute the complete selected word table.
    names = {}

    def bits(A):
        return sum(1 << names.setdefault(i, len(names)) for i in A)

    columns = {(a, b, X): bits(word(a, b, X))
               for (a, b), X in product(blocks, range(1 << d))}
    ref = None
    checks = zeros = auxiliary = 0
    for turn in range(2 + (1 << d)):
        menu = {block: (turn if turn < (1 << d) else
                        ((i + 1)*(turn-1) + i//N) % (1 << d))
                for i, block in enumerate(blocks)}
        rows = list(masks(menu))
        assert len(rows) == N*N + N*d and all(len(A) == r for A in rows)
        frequencies = Counter(i for A in rows for i in A)
        if ref is None:
            ref = frequencies
        assert frequencies == ref
        encoded = list(map(bits, rows))
        for (a, b, X), V in columns.items():
            h = sum(loss((A & V).bit_count()) for A in encoded)
            assert h == loss((menu[a, b] & X).bit_count())
            checks += 1
            zeros += h == 0
        auxiliary += N*d
    assert len(names) <= 3*r
    print("r", r, "entries", checks, "zeros", zeros, "balancing masks", auxiliary)


def adverse():
    # A plain second mismatch overpays on a shared payload at position 1.
    assert (0 + 1*1) % 3 == (1 + 1*0) % 3
    assert loss(1 + 1 + 1) == 1
    # Distinct abscissae in each digit matter. Slopes 2 and 0 over
    # integers modulo 4 agree at 1 and 3 after intercepts 0 and 2.
    assert all((2*j) % 4 == 2 for j in (1, 3))
    assert loss(1 + 2) == 1
    for d in range(8, 513, 8):
        # Raising to the 8th power avoids floating point constants.
        assert sum(comb(d, i) for i in range(d//8 + 1)) ** 8 <= 2**(5*d)


if __name__ == "__main__":
    adverse()
    fixture((3,), 2)
    fixture((5,), 3)
    fixture((5, 3), 2)
    fixture((5, 5), 4)
