"""Exact coefficient comparisons with small omissions. Standard library only."""
from functools import cache, reduce
from operator import xor
from math import comb
from fractions import Fraction as F


def presentations(size, start=(), least=0):
    """Appended vector either lies in the previous span or is a new unit."""
    if not size:
        yield start
        return
    for x in range(least, (1 << max(start, default=0).bit_length())+1):
        yield from presentations(size-1, start+(x,), x)


def rank(vs):
    basis = {}
    for v in vs:
        while v:
            j = v.bit_length()
            if j not in basis:
                basis[j] = v
                break
            v ^= basis[j]
    return len(basis)


@cache
def span(r, h):
    if h > r:
        return F(0)
    v = F(1)
    for j in range(h):
        v *= 1-F(2**j, 2**r)
    return v


@cache
def common(r, d, j, h, numerator):
    # j fixed positions omitted, h remaining dimensions.
    k = d-j
    if numerator:
        if not 0 <= k < r:
            return 0
        x = comb(r-1, k) * (1 << k) * span(r-1-k, h-1)
    else:
        if not 0 <= k <= r:
            return 0
        x = comb(r, k)*span(r-k, h)
    x *= 1 << (r*r)
    assert x.denominator == 1
    return int(x)


@cache
def subsets(n):
    return tuple(tuple(i for i in range(n) if mask >> i & 1) for mask in range(1 << n))


def coefficient(witness, rest, d, r):
    """Group after cross multiplication by union outside the witness."""
    w = len(witness)
    size = 1 << len(rest)
    a = [[0]*size for _ in range(2)]
    b = [[0]*size for _ in range(2)]
    for m, subset in enumerate(subsets(len(rest))):
        if len(subset) > d:
            continue
        vs = tuple(rest[i] for i in subset)
        if len(subset)+w <= d:
            j = len(vs)+w
            h = j-rank(vs+witness)
            for i in range(2):
                a[i][m] = common(r, d-1+i, j, h, True)
        for sub in subsets(w):
            j = len(vs)+len(sub)
            if j <= d:
                h = j-rank(vs+tuple(witness[i] for i in sub))
                for i in range(2):
                    b[i][m] += common(r, d-1+i, j, h, False)
    # Sum b over all supersets.
    for arr in b:
        bit = 1
        while bit < size:
            for m in range(size):
                if not m & bit:
                    arr[m] += arr[m | bit]
            bit *= 2
    return sum(a[1][m]*b[0][size-1-m]-a[0][m]*b[1][size-1-m]
               for m in range(size))



def check(d, w, witness):
    limit = d-2
    while w*(1 << (limit+2-d)) < d:
        limit += 1
    n = 0
    for j in range(2*d-w):
        for case in presentations(j, witness):
            rest = case[w:]
            for r in range(1, limit+1):
                if r == 1 and 0 in rest:
                    continue
                x = coefficient(witness, rest, d, r)
                assert x >= 0, (d, r, w, case, x)
                n += 1
    print('omissions', d, 'word', witness, 'groups', n, flush=True)
    return n


def failures():
    # Columns generating a check matrix for the shortened code, by its kernel.
    for d, n, rows, expect in [
            (5, 9, (3, 70, 138, 274, 32), -8),
            (6, 11, (3, 134, 266, 530, 1056, 1088), -24)]:
        sums = [0]
        for row in rows:
            sums.extend([x ^ row for x in sums])
        assert len(set(sums)) == 2**len(rows)
        checks = [x for x in range(1 << n)
                  if all((x & y).bit_count() % 2 == 0 for y in rows)]
        cols = tuple(sum(((x >> j) & 1) << i for i, x in enumerate(checks))
                     for j in range(n))
        assert n-rank(cols) == len(rows)
        assert cols[0] == cols[1] != 0
        group = coefficient(cols[:2], cols[2:], d, 1)
        assert group == expect
        print('raw group', d, 'unit words', cols.count(0), 'difference', group)


if __name__ == '__main__':
    failures()
    total = 0
    for d in (3, 4, 5):
        for w in range(2, d):
            for witness in presentations(w):
                if 0 not in witness and reduce(xor, witness) == 0:
                    total += check(d, w, witness)
    print('groups', total)
