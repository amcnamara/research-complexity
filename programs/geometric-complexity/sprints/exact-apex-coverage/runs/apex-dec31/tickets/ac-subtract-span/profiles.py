"""Exact finite checks of marked-set laws and the two bit prices."""

from collections import Counter
from fractions import Fraction
from itertools import combinations


def gap(mean, word, r):
    q = len(mean & word)
    return Fraction(q * (2*r - q), 2 * (2*r - 1))


def check_rows(r):
    n = 4 * r
    words = [frozenset(s) for s in combinations(range(n), 2*r)]
    whole = frozenset(range(n))
    # Positions start at zero. Renaming preserves the conditional law.
    x = frozenset(range(1, 2*r + 1))
    y = whole - x
    z = (x - {1}) | {0}
    z2 = (x - {1}) | {n - 1}
    marks = [b for b in words if len(b & x) == r]
    law = Counter()
    for b in marks:
        i, j, h = (int(p in b) for p in (1, 0, n-1))
        diff = (len(b & z)-r)**2 - (len(b & z2)-r)**2
        assert diff == (j-h)*(1-2*i)
        law[diff] += 1
    assert law[1] == law[-1] and 4*law[1] >= len(marks)

    A = 1 << (128*n*n).bit_length()
    for w in words:
        moment = Fraction(sum((len(b & w)-r)**2 for b in marks), len(marks))
        assert moment == gap(x, w, r)
        transverse = A*(gap(w, z, r) - gap(w, z2, r)) + gap(w, x, r)
        assert (transverse == 0) == (w == x or w == y)
    for complement in (False, True):
        def bit(s):
            return int((0 in s) != complement)
        t = A*(bit(z)-bit(z2)) + bit(x)
        assert t == (1-A if complement else A)
    return len(marks)*len(words), len(words), len(marks)


if __name__ == "__main__":
    totals = [sum(group) for group in zip(*(check_rows(r) for r in (1, 2, 3)))]
    print("row pairs, balanced means, exchange signs:", *totals)
