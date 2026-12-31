"""Exact finite checks of the translated-direction proof. Standard library."""
from fractions import Fraction
from itertools import product
from math import comb


def signs(n):
    return product((-1, 1), repeat=n)


def hadamard(n):
    # Every word of the n-1 bit instance. Use the full set of characters.
    chars = [tuple((-1) ** ((i & j).bit_count()) for i in range(n)) for j in range(n)]
    corners = set()
    fields = set()
    h = n // 2
    for tail in signs(n - 1):
        word = (1,) + tail
        squares = [sum(a * b for a, b in zip(row, word)) ** 2 for row in chars]
        assert sum(squares) == n * n
        if max(squares) == n * n:
            corners.add(squares.index(n * n))
        if all(s == -1 for s in word[1:h]):
            corr = [sum(word[i] * word[i ^ j] for i in range(n)) for j in range(n)]
            assert all(t == sum(a * b for a, b in zip(row, corr))
                       for row, t in zip(chars, squares))
            total = sum(word[h:])
            assert all(corr[j] == 2 * (2 * word[j] - total) for j in range(h, n))
            # Recover each free field by a linear form in the coordinates of W.
            assert sum(corr[h:]) == 2 * (2 - h) * total
            assert tuple(c + 2 * total for c in corr[h:]) == tuple(4 * s for s in word[h:])
            fields.add(word[h:])
    assert len(corners) == n and len(fields) == 2 ** h
    print(f"{n-1} bits: {2**(n-1)} words, {len(corners)} corners, {len(fields)} fields")


def penalty():
    # Each of 16 indicators has the same affine noise on another 16 bits.
    # Its second moment is exactly 1/1024. At the all-positive word
    # the sum of individual absolute errors alone exceeds 5s/64.
    s = 16
    noises = [(Fraction(2 * i - s, 128), comb(s, i)) for i in range(s + 1)]
    assert sum(z * z * p for z, p in noises) / 2 ** s == Fraction(1, 1024)
    assert max(z for z, _ in noises) > Fraction(5, 64)
    assert sum((abs(z) + 8 * z * z) * p for z, p in noises) / 2 ** s <= Fraction(5, 128)
    # A request with r ones sees b missed ones and c false positives.
    cases = 0
    for r in range(s + 1):
        for b in range(r + 1):
            for c in range(s - r + 1):
                for z, _ in noises:
                    score = (r - b - c) * (1 + z) - 8 * s * z * z
                    assert score <= r - (b + c) + Fraction(s, 32)
                    if score >= r - Fraction(5 * s, 64):
                        assert b + c <= Fraction(7 * s, 64)
                    cases += 1
    print(f"{cases} exact penalty and distance inequalities")


def packing():
    for s in range(1, 513):
        volume = sum(comb(s, j) for j in range(s // 4 + 1))
        assert volume ** 4 * 3 ** (3 * s) <= 4 ** (4 * s)
    assert Fraction(4, 3) ** 4 * 3 < 2 ** 4
    print("Hamming ball estimates through dimension 512")


if __name__ == "__main__":
    for n in (8, 16):
        hadamard(n)
    penalty()
    packing()
