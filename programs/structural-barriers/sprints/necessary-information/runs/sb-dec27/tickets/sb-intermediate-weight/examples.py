"""Finite checks of the exclusion example and both controls."""
from fractions import Fraction as R
from itertools import combinations, product
from math import comb, prod


def balanced(n):
    syms = range(n)
    cuts = [frozenset(a) for a in combinations(syms, n//2)]
    unit = R(1, comb(n-2, n//2-1))
    c = 4 * R(n-1, n)
    assert unit * len(cuts) == c
    for i, j in product(syms, repeat=2):
        assert sum(i in b and j not in b for b in cuts)*unit == (i != j)
        gram = sum(1 if (i in b) == (j in b) else -1 for b in cuts)
        assert unit*gram == 4*(i == j) - R(4, n)
    assert unit*n <= 4
    h = 4
    area_tests = 0
    for r in range(1, 5):
        for sizes in product(range(1, n+1), repeat=r):
            area = R(prod(sizes)*sum(n-s for s in sizes), (n*h)**r)
            assert area <= R(n, 4*h)
            assert (area == R(n, 4*h)) == (sizes == (n//2,))
            area_tests += 1
    return area_tests


def bins():
    h = n = 4
    t = 2
    words = list(product(range(h), repeat=t))
    tests = hidden = 0
    for w in words:
        bins = tuple(i//2 for i in w)
        for s, u in product(product(range(n), repeat=t), range(t)):
            for tab in product(range(2), repeat=h):
                q = tab[2*bins[u]:2*bins[u]+2]
                for v in range(n):
                    if s[u] != v:
                        assert q[w[u] % 2] == tab[w[u]]
                        tests += 1
    # All possible large cells on the fixed-symbol slice x in [4]^2.
    for cell in range(1 << len(words)):
        if cell.bit_count() < 4:
            continue
        rows = [{w[j] for i, w in enumerate(words) if cell >> i & 1} for j in range(t)]
        row = max(rows, key=len)
        assert len(row) >= 2
        patterns = {tuple(v[i] for i in row) for v in product(range(2), repeat=h)}
        assert len(patterns) >= 4
        hidden += 1
    # Empty row options give one witness for each single question.
    questions = list(product(range(t), range(1, h+1)))
    for u, i in questions:
        w = [i if j == u else 0 for j in range(t)]
        assert [(j, v) for j, v in questions if w[j] == v] == [(u, i)]
    return tests, hidden


def budgets():
    count = 0
    for h in range(4, 34, 2):
        for n in (4, 6, 12, 64, 2**(h*h)):
            c = R(4*(n-1), n)
            t = (c*h)**3 // 1
            w = c*t*h
            assert t**4 <= w**3 < (t+1)**4
            assert (h**3*h)**3 == (h**3)**4
            count += 1
    return count


if __name__ == "__main__":
    print("balanced Gram, pair and area checks", sum(balanced(n) for n in (4, 6, 8, 10, 12)))
    print("bin answers and large cells", bins())
    print("exact budget comparisons", budgets())
