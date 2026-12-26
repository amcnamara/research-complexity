"""Verify the actual signed repairs on two holes and the global polynomial."""

from fractions import Fraction as F
from functools import cache
from itertools import product


def local(h, a, v):
    """f and its x-derivative with x=1-v."""
    if h == 1:
        return (1-v, 1) if a == 0 else (1, 0)
    avoid = F(1, 2**a)
    return (1+v-4*v*avoid+v*(1+v)*(a == 0),
            -1+4*avoid-(1+2*v)*(a == 0))


def defect(h, a, v):
    f, deriv = local(h, a, v)
    return (1-v)*deriv-(h-a)*f


@cache
def moments(m, A, B):
    count, signed = 0, 0
    for mask in range(1 << m):
        if not (mask & A or mask & B):
            count += 1
            signed += m-2*mask.bit_count()
    return F(count, 1 << m), F(signed, 1 << m)


@cache
def delta(m, A, B, v):
    u, w = moments(m, A, B)
    r = (A | B).bit_count()
    assert r >= 1 and w == r*u and u == F(1, 2**r)
    return 1+v-(2+4*v)*u+2*v*w


def repair(m, A, B, v):
    def later(column, other):
        # Pin the first and each later mark. Require the other hole absent there.
        first = column & -column
        return sum(delta(m, column & (bit-1), other, v)
                   for bit in bits if bit > first and bit & column and not bit & other)

    bits = [1 << i for i in range(m)]
    out = later(A, B) + later(B, 0)
    for i in bits:
        if not (B & i):
            continue
        for j in bits:
            if i == j or not (B & j):
                continue
            # The first two marks of B in order.
            if i < j and B & (j-1) == i:
                out += int(bool(A))*delta(m, B, 0, v)
            # The first mark of A and first other mark of B.
            if A & -A == i and (B ^ i) & -(B ^ i) == j:
                out -= delta(m, B, 0, v)
    return out


def check_pairs(m):
    nonzero = count = 0
    for A, B in product(range(1 << m), repeat=2):
        a = (A | B).bit_count()
        for v in (F(0), F(1, 3), F(1)):
            if a <= 2:
                assert local(2, a, v)[0] == (1-v)**(2-a)
            assert repair(m, A, B, v) == defect(2, a, v)
        count += 1
        nonzero += a >= 3
    print(f"m={m} ordered pairs of masks={count} above capacity={nonzero}")


def multiply(poly, f):
    out = [0]*(len(poly)+len(f)-1)
    for i, c in enumerate(poly):
        for j, d in enumerate(f):
            out[i+j] += c*d
    return out


def add(left, right):
    out = [0]*max(len(left), len(right))
    for i, c in enumerate(left):
        out[i] += c
    for j, c in enumerate(right):
        out[j] += c
    return out


@cache
def check_counts(n, signature, B):
    # Coefficients in x. Form B product(f) + sum D product(other f).
    fs = []
    ds = []
    for h, a in signature:
        f0, df0 = local(h, a, F(1))
        f = [f0, df0, local(h, a, F(0))[0]-f0-df0]
        fs.append(f)
        ds.append([(j-h+a)*c for j, c in enumerate(f)])
    full, local_terms = [B], [0]
    for i, d in enumerate(ds):
        full = multiply(full, fs[i])
        row = [1]
        for j, f in enumerate(fs):
            row = multiply(row, f if j != i else d)
        local_terms = add(local_terms, row)
    return sum(F(c, n+i) for i, c in enumerate(add(full, local_terms))) == 1


def check_boards(n, b):
    from itertools import combinations_with_replacement
    from math import factorial
    m = 2*n
    groups = [3 << (2*i) for i in range(b)] + [1 << i for i in range(2*b, n)]
    classes = boards = 0
    for rows in combinations_with_replacement(range(1 << n), m):
        # The first active group and each later one use distinct groups.
        B = sum(not r for r in rows)
        for r in rows:
            pins = []
            for group in groups:
                hit = r & group
                if hit:
                    pins.append(hit & -hit)
            if pins:
                for pos in pins[1:]:
                    assert (pins[0] | pos) not in groups
                    B -= 1
        signature = tuple((g.bit_count(), sum(bool(r & g) for r in rows)) for g in groups)
        assert check_counts(n, signature, B)
        classes += 1
        copies = factorial(m)
        for r in set(rows):
            copies //= factorial(rows.count(r))
        boards += copies
    assert boards == 2**(m*n)
    print(f"n={n} b={b} row multisets={classes} boards={boards}")


if __name__ == "__main__":
    for m in (2, 4, 6, 8):
        check_pairs(m)
    for n in (2, 4):
        for b in range(n//2+1):
            check_boards(n, b)
