"""Exact adverse and heterogeneous controls. These do not certify a threshold."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement
from math import comb, prod

from moments import hist, s


@cache
def rank(n, k):
    if not n:
        return (F(1),) + (F(0),)*k
    out = [F(0)]*(k+1)
    for i, p in enumerate(rank(n-1, k)):
        stay = p*F(2**i, 2**k)
        out[i] += stay
        if i < k:
            out[i+1] += p-stay
    return tuple(out)


def table(n, k):
    scores = Counter()
    for (counts, _), mult in hist(n, k).items():
        scores[counts] += mult
    z = sum(scores.values())
    return [(s(n, k)*freq/z, counts) for counts, freq in scores.items()]


@cache
def overlaps(n, ms):
    if not ms:
        return (F(0),)*n + (F(1),)
    m = ms[-1]
    old = overlaps(n, ms[:-1])
    return tuple(sum(old[i]*comb(i, j)*comb(n-i, m-j)
                     for i in range(j, n+1)) / comb(n, m) for j in range(m+1)) + (F(0),)*(n-m)


@cache
def complete(n, k):
    return F(0) if n < k else s(n, k)


def fixed(n, k, ms, tab):
    total = sum(p*prod(counts[m-k] for m in ms) for p, counts in tab)
    t = total / prod(comb(n, m) for m in ms)
    w = overlaps(n, ms)
    assert sum(w) == 1
    r = sum(p*h*prod(complete(m-j, k-i) for m in ms)
            for j, p in enumerate(w) if p
            for i, h in enumerate(rank(j, k)) if h)
    return t, r


def independent(n, k, ps, tab):
    # Actual shared list, grouped by the image of a full column rank matrix.
    t = sum(p*prod(sum(c*q**m*(1-q)**(n-m) for m, c in enumerate(cnt, k))
                   for q in ps) for p, cnt in tab)
    # Inclusion-exclusion on additional common positions. Their values are
    # private in the summand indexed by a prospective common size u.
    r = F(0)
    for u in range(n+1):
        for v in range(n-u+1):
            w = (-1)**v * comb(n, u) * comb(n-u, v)
            for i, h in enumerate(rank(u, k)):
                if h:
                    r += w*h*prod(
                        q**(u+v) * sum(comb(n-u-v, b)*q**b*(1-q)**(n-u-v-b)
                                      * complete(b+v, k-i) for b in range(n-u-v+1))
                        for q in ps)
    return t, r


def adverse(n, k=4):
    # One probability 1/n. All other probabilities are different and near 1.
    mass = F(comb(n, k)*(n-1)**(n-k), n**n)*s(k, k)
    lower = mass**2 * F((2**k-1)*k*k, n*2**(2*k))
    fail = F((2**k-1)*2, 2**n)
    upper = (1-fail)**(1-n)-1
    assert upper < lower
    return upper/lower


if __name__ == '__main__':
    n, k = 8, 4
    tab = table(n, k)
    for ell in [6, 9, 13]:
        count = distinct = 0
        for ms in combinations_with_replacement(range(k, n), ell):
            t, r = fixed(n, k, ms, tab)
            assert t >= r, (ms, t, r)
            count += 1
            distinct += (len(set(ms)) == 4)
        print('fixed', ell, count, 'four distinct sizes', distinct, flush=True)
        for ps in (tuple(F(j, ell+1) for j in range(1, ell+1)),
                   (F(1, n),) + tuple(1-F(1, j*n) for j in range(2, ell+1))):
            assert len(set(ps)) == ell
            t, r = independent(n, k, ps, tab)
            assert 1 > t > r > 0
            print('different probabilities', ell, 'T/R floor in millionths', 10**6*t//r)
    for n in (64, 128, 256):
        x = adverse(n)
        print('singleton upper/lower', n, 'strictly below 2^', x.numerator.bit_length()
              - x.denominator.bit_length() + 1)
