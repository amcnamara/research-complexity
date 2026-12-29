"""Check integer pins, the decoder, and pricing constants on small instances."""

from itertools import product
from fractions import Fraction as Q


def decode(p, bound):
    q = (2*bound).bit_length()
    length = q*len(p)
    x = sum((a+bound) << (i*q) for i, a in enumerate(p))
    y = [-bound]*len(p)
    for i in reversed(range(length)):
        a = x - (1 << i)
        bit = max(0, a+1)-max(0, a)
        assert bit in (0, 1)
        y[i//q] += (1 << (i % q))*bit
        x -= (1 << i)*bit
    assert x == 0 and p == tuple(y)


def score(prices, scale, x):
    return sum(max((2*scale*x, *row)) for row in prices) - x*scale


def check_word(m, k, word, D):
    s = sum(bool(a) for a in word)
    q, extra = divmod(D, s)
    rows = []
    for j in word:
        row = [-D]*(m-1)
        if j:
            share = q + int(extra > 0)
            extra -= int(extra > 0)
            row[j-1] = 2*D - share
        else:
            row[0] = 3*D
        rows.append(row)
    base = score(rows, D, 0)
    assert base == score(rows, D, 1)
    step = D//(4*k) - 1
    for shifts in product((-step, step), repeat=k):
        moved = [row.copy() for row in rows]
        for i, j in enumerate(word):
            moved[i][max(j-1, 0)] += shifts[i]
        a = score(moved, D, 0)
        b = score(moved, D, 1)
        assert b-a == -sum(v for j, v in zip(word, shifts, strict=True) if j)
    decode(tuple(a for row in rows for a in row), 4*D)


def check_threshold():
    for m, k, g in ((4, 2, 2), (4, 4, 1), (8, 4, 2), (64, 8, 8), (256, 16, 16)):
        u = k*g*(m-1)
        delta = Q(1, 512*64*g**4*u)
        assert 16*delta*g*(g+1)*(u+1) < Q(1, 8)
    # A single remaining coefficient can ruin at most one pivot choice.
    for t in range(1, 7):
        for b in range(-32, 33):
            assert sum(abs(Q(b, 5)+i) < Q(1, 2) for i in range(1, t+2)) <= 1


if __name__ == "__main__":
    check_threshold()
    count = 0
    for n, b in ((1, 12), (2, 10), (3, 5), (4, 4)):
        for p in product(range(-b, b+1), repeat=n):
            decode(p, b)
            count += 1
    print("signed integer grid words", count)
    count = 0
    for m, k in ((4, 2), (4, 3), (4, 4), (8, 3)):
        for word in product(range(m), repeat=k):
            if any(word):
                check_word(m, k, word, 101)
                count += 1
    print("integer menu anchors with off-center perturbations", count)
