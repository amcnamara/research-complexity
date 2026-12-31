"""Exact controls for the common bases, dense readings and two-scale queries."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
from runpy import run_path

# CONSTRUCT's five local factors, unchanged at the reviewed pin 52d3832ef.
src = Path(__file__).resolve().parents[1] / 'tickets/slq-address/test_address.py'
assert sha256(src.read_bytes()).hexdigest() == (
    '61078f396f1da6d0eec0fa19a50b7005aca340c21a53d13f4a0dea18e10ab9ad')
weight = run_path(str(src))['weight']


def det(a):
    if not a:
        return 1
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in a[1:]])
               for i, x in enumerate(a[0]) if x)


def bases(supports, H):
    """Construct prescribed square bases in a common rectangular array."""
    width = max(map(max, supports)) + 1
    n = len(supports[0])
    J = len(supports)
    assert all(list(s) == sorted(set(s)) and len(s) == n for s in supports)
    a = [[0]*width for _ in range(n)]

    def square(s, r):
        return [[a[i][j] for j in s[:r]] for i in range(r)]

    def score():
        return abs(prod(det(square(s, n)) for s in supports))

    for i, j in product(range(n), range(width)):
        for x in range(J+1):
            a[i][j] = x
            if all(det(square(s, i+1)) for s in supports if s[i] == j):
                break
        else:
            raise AssertionError
    assert score()
    cap = 32*H*J*J
    steps = 0
    while True:
        start = score()
        for i, j in product(range(n), range(width)):
            x = a[i][j]
            bad = False
            for s in supports:
                if j not in s:
                    continue
                f = det(square(s, n))
                a[i][j] += 1
                slope = det(square(s, n))-f
                a[i][j] = x
                bad |= H*abs(slope) >= abs(f)
            if bad:
                break
        else:
            return list(zip(*a)), steps
        sign = 1 if x <= cap//2 else -1
        for k in range(1, J+1):
            a[i][j] = x + sign*16*H*k*k
            assert 0 <= a[i][j] <= cap
            if score() > 2*start:
                break
        else:
            raise AssertionError('no improving square step')
        steps += 1
        assert steps <= score().bit_length()


def exchange_test():
    for n in range(1, 26):
        for i in range(1, n+1):
            lag = prod(Q(j*j, j*j-i*i) for j in range(1, n+1) if i != j)
            assert abs(lag) == 2*Q(comb(n, i), comb(n+i, i)) <= 2
    # The two factors change in opposite directions at the starting point.
    # Increasing either factor by one here makes the other vanish.
    assert (1+1)*(1-1) == (1-1)*(1+1) == 0
    assert abs((1+16)*(1-16)) > 2
    steps = []
    for n in range(1, 6):
        supports = list(combinations(range(n+2), n))
        cols, moves = bases(supports, 8)
        assert moves
        for s in supports:
            a = [cols[j] for j in s]
            for i, j in product(range(n), repeat=2):
                minor = [row[:j]+row[j+1:] for k, row in enumerate(a) if k != i]
                assert 8*abs(det(minor)) < abs(det(a))
        steps.append(moves)
    print('all square supports through 5 of 7 columns, moves', steps)


def coefficients(p, q, v):
    denom = p[0]*q[1]-p[1]*q[0]
    a, b = Q(q[1]*v[0]-q[0]*v[1], denom), Q(p[0]*v[1]-p[1]*v[0], denom)
    assert tuple(a*x+b*y for x, y in zip(p, q)) == v
    return a, b


def terms():
    # A small M=3 stage as in test_address.py, with different shared bases.
    H = 8
    eye = [tuple(1+int(i == k) for i in range(3)) for k in range(3)]
    zero = (1, 1, 1)
    ps, _ = bases([(0, i) for i in (1, 2, 3)]*2, H)
    qs, _ = bases(list(combinations(range(3), 2))*2, H)
    p, q = dict(zip([zero]+eye, ps)), dict(zip(eye, qs))
    cols = [j for j in product((1, 2, 3), repeat=3) if j.count(1) == 2]
    for path in product(range(5), repeat=3):
        if path == (4, 4, 4):
            continue
        D, v, h = {}, [], {}
        for j, word in enumerate(cols):
            rows = [i for i in p if all(x == 1 or y != 1 for x, y in zip(i, word))]
            bits = [k for k in q if all(x == 1 or y == 1 for x, y in zip(k, word))]
            for r in range(2):
                dual = coefficients(*(p[i] for i in rows), (1-r, r))
                D[r, j] = sum(c*weight(path, 0, i, word) for i, c in zip(rows, dual))
            dual = coefficients(*(q[k] for k in bits), (1, 2))
            v.append(sum(c*weight(path, 1, word, k) for k, c in zip(bits, dual)))
        for r, b in product(range(2), repeat=2):
            h[r, b] = sum(q[k][b]*p[i][r]*weight(path, 2, k, i) for k in q for i in p)
        assert max(map(abs, D.values())) <= 1 and max(map(abs, v)) <= 3
        if any(D.values()) and any(v) and any(h.values()):
            yield D, v, h


def walsh(i, j):
    return (-1)**((i & j).bit_count())


def decode():
    # One tile, two row slices and four transformed outputs padded to six.
    # Exercise the identities alone. The small schedule is not a cap test.
    active = list(terms())
    n = 4
    sigma = 4*6*(1 << max(sum(map(abs, h.values())) for _, _, h in active).bit_length())
    w = range(3)
    units = list(product(w, w))
    assert all(sum(walsh(i, k)*walsh(k, j) for k in range(n)) == n*(i == j)
               for i, j in product(w, repeat=2))

    @cache
    def dense(l, y):
        D = active[l][0]
        row = []
        for i, j in units:
            z = sum(y[b]*D[r, s]*walsh(2*b+r, i)*walsh(s, j)
                    for b, r, s in product(range(2), range(2), range(n)))
            row.append(Q(3, 2)+z/(2*sigma))
        assert all(1 <= x <= 2 for x in row)
        return row

    repeated = largest = bad_offset = bad_scale = 0
    for a in product(range(4), repeat=3):
        t = [sum(walsh(i, j)*a[j] for j in w) for i in range(n)]
        k = 1 + max(map(abs, t))//4
        hi = [(1 if z >= 0 else -1)*(abs(z)//k) for z in t]
        lo = [z-k*q for z, q in zip(t, hi)]
        dec = defaultdict(lambda: [Q(0) for _ in w])
        unscaled = defaultdict(lambda: [Q(0) for _ in w])
        for c, mult in ((lo, 1), (hi, k)):
            assert max(map(abs, c)) < 4
            for l, (_, v, h) in enumerate(active):
                y = tuple(sum(h[r, b]*((abs(z) >> b) & 1)*(-1 if z < 0 else 1)
                              for (r, b), z in (((r,b), c[2*i+r]) for r,b in h))
                          for i in range(2))
                key = l, y
                for j in w:
                    coef = 2*sigma*sum(v[s]*walsh(s, j) for s in range(n))/n**2
                    dec[key][j] += mult*coef
                    unscaled[key][j] += coef
        assert len(dec) <= 2*len(active)
        repeated += len(dec) < 2*len(active)
        largest = max(largest, len(dec)+1)
        for z in [(3, 0, 0), (0, 3, 0), (0, 0, 3), (2, 1, -2), (1, 2, 2)]:
            assert sum(a*a for a in z) == 9
            coefs = [sum(x*b for x, b in zip(vector, z))/3 for vector in dec.values()]
            coefs.append(-sum(coefs))
            # For this unit test the worst infinity-bounded error attains l1.
            worst = sum(c*(1 if c >= 0 else -1) for c in coefs)
            assert worst == sum(map(abs, coefs)) <= 4*sigma*len(active)*4*(2+2)
        for j in w:
            actual, miss = [Q(0)]*9, [Q(0)]*9
            offset = Q(0)
            for key, vector in dec.items():
                offset += vector[j]*Q(3, 2)
                for b, val in enumerate(dense(*key)):
                    actual[b] += vector[j]*(val-Q(3, 2))
                    miss[b] += unscaled[key][j]*(val-Q(3, 2))
            expected = [a[i]*(j == e) for i, e in units]
            assert actual == expected
            bad_offset += offset != 0
            bad_scale += miss != expected
    assert repeated and bad_offset and bad_scale
    print('64 requests on 9 units, 3 outputs, max common labels including shift', largest)
    print('lists with repetitions, failures omitting shift or high multiplier',
          repeated, bad_offset, bad_scale)


def schedule(loglog):
    # u=2^(2^loglog). Never allocate a vector of length u.
    L = 1 << loglog
    t = 4*L
    R = J = N = 1
    depth = 0
    while depth == 0 or t >= 65536:
        d = (2*t-1).bit_length()
        m = 32*d if depth == 0 else t//64
        M = m + 2*d
        nxt = 12*M if depth == 0 else t//2
        assert nxt <= t//2 and d + m + 11*M < nxt
        j = comb(M, m) << m
        assert 32*(1 << M)*j*j < 1 << (5*M)
        R <<= m
        J *= j
        N *= sum(comb(M, b) << (2*(M-b)) for b in range(2*d+1))
        t = nxt
        depth += 1
    g = L//(t+1)
    if g == 0:
        assert loglog == 12
        print('loglog', loglog, 'zero slice count forces fallback')
        return
    # For the sides that fit, ceil factors give s <= 4*u^2*N/(g*R*J).
    fits = max((g*R).bit_length(), J.bit_length()) <= L
    certified = fits and 4*N < g*R*J
    if loglog >= 18:
        assert certified and 2*4*N*L <= (1 << 24)*g*R*J
    print('loglog', loglog, 'depth', depth, 'cap from rounding bound', certified)


if __name__ == '__main__':
    assert __debug__
    exchange_test()
    decode()
    for exponent in (12, 18, 24, 157, 158, 324):
        schedule(exponent)
