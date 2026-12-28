"""Exact finite controls for thinning, the redraw and a single weak receiver."""
from fractions import Fraction as F
from math import comb, factorial, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'sb-many-receivers'))
from controls import fixed, s, table  # noqa: E402


def boxes(n, k, counts):
    # Multiplicities in decreasing order, the first is the pivot.
    h = len(counts)
    q = 2**(n-k+4)*h*n
    m = max(counts)
    assert counts[0] == m and min(counts) > 0 and m > 2*q**(h-1)
    seen = {}
    for i in range(q**(h-1)+1):
        box = tuple((i*v % m)*q//m for v in counts[1:])
        if box not in seen:
            seen[box] = i
            continue
        j = seen[box]
        a = F(i-j, m)
        keep = tuple(i*v//m - j*v//m for v in counts)
        assert 0 < a < F(1, 2) and 0 < keep[0] < m
        assert all(0 <= b <= v and abs(b-a*v) <= F(1, q)
                   for b, v in zip(keep, counts, strict=True))
        assert all(b == 0 for b, v in zip(keep, counts, strict=True) if v == 1)
        return i-j, keep
    raise AssertionError('no collision')


def step():
    c = F(127, 100)
    assert sum(c**i / factorial(i) for i in range(7)) > F(32, 9)
    assert c*(F(1, 4)+F(1, 9)) < F(46, 100)
    checked = 0
    for n in range(13, 21):
        for k in range(4, n-3):
            for m in range(k, n):
                d = n-m
                assert 2**(m-k)*d >= n-k
                maxima = [1/s(m, min(k, v)) for v in range(m+1)]
                for j in range(1, n+1):
                    z = sum(F(comb(j, u)*comb(n-j, d-u), 2**u*comb(n, d))*maxima[j-u]
                            for u in range(max(0, j-m), min(d, j-1)+1))
                    assert z <= 1-F(1, 25*n)  # Stronger than exp(-1/(25*n)).
                    checked += 1
    print('exact contraction checks', checked)


def singleton(n, k, ls):
    tab = table(n, k)
    nu = s(n, k)
    count = 0
    for a in range(k, n-1):
        for b in range(a+1, n):
            pair, pair_redraw = fixed(n, k, (a, b), tab)
            assert pair == pair_redraw
            ratio = pair/(s(a, k)*s(b, k))
            assert ratio >= 1/nu
            for m in ls:
                true, redraw = fixed(n, k, (a,)+(b,)*m, tab)
                marginals = s(a, k)*s(b, k)**m
                assert true >= marginals * ratio**m
                assert true > redraw >= marginals
                count += 1
    print('one weak count', n, k, 'profiles', count)
    return count


if __name__ == '__main__':
    step()
    for counts in [(10**18+19, 10**12+1, 1),
                   (10**21+313, 10**21//3+1, 10**21//7+5, 1),
                   (10**16+1, 6172361251994231)]:
        print('box collision', boxes(13, 6, counts))
    assert singleton(7, 3, (2, 5, 11, 31)) == 24
    assert singleton(8, 4, (3, 6, 12, 32)) == 24
