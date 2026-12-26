"""Both axes at once. Average line tests explicitly, charge compatible terms."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial, lcm
from single import add, empty, mask, subsets, times


def excess(line):
    out = Counter()
    d = len(line)
    for pair in combinations(line, 2):
        p = frozenset(pair)
        for t in subsets(frozenset(line)-p):
            out[p, t] = Fraction(2, d*comb(d-1, len(t)))
    assert sum(out.values()) == comb(d, 2)
    return out


def compare(d):
    out = Counter()
    for v in permutations(range(d)):
        for i, j in combinations(range(d), 2):
            out[frozenset({v[i], v[j]}), frozenset(v[:i])] += 1
    assert out == {w: c*factorial(d) for w, c in excess(range(d)).items()}


def proof(m, n):
    r, h = range(m), range(n)
    f = Counter()
    for i in r:
        add(f, empty([i], h))
        add(f, excess([(i, j) for j in h]), -1)
    for j in h:
        add(f, excess([(i, j) for i in r]))
    d = m-n
    g = Counter()
    for s in subsets(h):
        add(g, empty(r, s), Fraction((-1)**len(s), d*comb(d+len(s), len(s))))
    return times(f, g)


def integral(d, q):
    return sum(Fraction(comb(q, k), d*comb(d+k, k)) for k in range(q+1))


def check(m, n):
    f = proof(m, n)
    den = lcm(*(c.denominator for c in f.values()))
    assert lcm(*range(1, m+1))**2 % den == 0
    d = m-n
    mass = sum(map(abs, f.values()))
    assert mass <= (m*integral(d, n) + n*comb(m, 2)*integral(d, n-1)
                    + m*comb(n, 2)*integral(d, n-2))
    a = [0]*(1 << (m*n))
    for (p, z), c in f.items():
        assert not p & z
        assert (len({j for _, j in p}) < len(p) or
                len({i for i, _ in p}) < len(p) or
                any(all((i, j) in z for j in range(n)) for i in range(m)))
        for ax, size in enumerate((m, n)):
            for k in range(size-1):
                def move(t):
                    return frozenset((i, j) if (i, j)[ax] not in (k, k+1)
                                     else ((i, 2*k+1-j) if ax else (2*k+1-i, j))
                                     for i, j in t)
                assert f[move(p), move(z)] == c
        pos, neg = mask(n, p), mask(n, z)
        w = int(den*c)
        u = neg
        while u:
            a[pos | u] += w*(-1)**u.bit_count()
            u = (u-1) & neg
        a[pos] += w
    assert a[0] == den and a.count(0) == len(a)-1
    print(m, n, 'support/mass/denominator/degree',
          len(f), mass, den, max(len(p)+len(z) for p, z in f))


if __name__ == "__main__":
    for d in range(1, 8):
        compare(d)
    for m in range(1, 201):
        a = lcm(*range(1, m+1))
        assert all(a % (m*comb(m-1, t)) == 0 for t in range(m))
        assert a.bit_length() <= 4*m
    for n in range(1, 5):
        for m in range(n+1, 2*n+1):
            if m*n <= 20:
                check(m, n)
