"""Finite identities in feedback.md over the binary field, with rows as integers."""
from itertools import permutations, product
from random import Random


def bits(n):
    while n:
        bit = n & -n
        yield bit.bit_length()-1
        n -= bit


def row_sum(a, mask):
    v = 0
    for i in bits(mask):
        v ^= a[i]
    return v


def dot(a, b):
    return [row_sum(b, r) for r in a]


def add(a, b):
    assert len(a) == len(b)
    return [x ^ y for x, y in zip(a, b)]


def tensor(a, b):
    return [sum(r << (j*len(b)) for j in bits(x)) for x in a for r in b]


def unit(n):
    return [1 << i for i in range(n)]


def transpose(a):
    return [sum(((r >> j) & 1) << i for i, r in enumerate(a)) for j in range(len(a))]


def inverse(a):
    n = len(a)
    rows = [v | (1 << (n+i)) for i, v in enumerate(a)]
    for i in range(n):
        loc = next((j for j in range(i, n) if rows[j] >> i & 1), None)
        if loc is None:
            return None
        rows[i], rows[loc] = rows[loc], rows[i]
        for j in range(n):
            if i != j and rows[j] >> i & 1:
                rows[j] ^= rows[i]
    b = [r >> n for r in rows]
    assert dot(a, b) == unit(n) == dot(b, a)
    return b


def chart(a, order):
    piv = {}
    left = {}
    for i in order:
        x, coeff = a[i], 1 << i
        while x:
            k = x.bit_length()-1
            if k not in piv:
                piv[k] = (x, coeff)
                break
            r, y = piv[k]
            x ^= r
            coeff ^= y
        if not x:
            assert row_sum(a, coeff) == 0
            left[i] = coeff
    return left


def powers(a, r):
    b = unit(len(a))
    for _ in range(r):
        b = dot(b, a)
    return b


def shifts(b):
    j = [1] + [3 << i for i in range(b-1)]
    change = transpose([transpose(powers(j, i))[0] for i in range(b)])
    nil = [0] + [1 << i for i in range(b-1)]
    j0 = dot(dot(change, nil), inverse(change))
    assert powers(j0, b) == [0]*b
    assert b-len(chart(add(j, j0), range(b))) == 1
    return j, j0


def scalar(a, u, v):
    return (row_sum(a, u) & v).bit_count() % 2


def verify_elimination(target, left, right, b, perm):
    k = len(perm)
    n = k*b
    r = chart(left, range(n))
    order = [i*k+j for i in reversed(range(b)) for j in range(k)]
    s = chart(transpose(right), order)
    poly = add(target, add(left, right))
    pivots = [sum(int(i not in r)+int(i not in s)
                  for i in range(a*k, (a+1)*k)) for a in range(b)]
    a = pivots.index(min(pivots))
    assert b*pivots[a] <= 2*n-len(r)-len(s)
    mask = (1 << k)-1
    positions = range(k*a, k*(a+1))
    checked = 0
    for i, h in product(positions, repeat=2):
        if i not in r or h not in s:
            continue
        x, y = r[i], s[h]
        assert x >> ((a+1)*k) == 0 and y % (1 << (k*a)) == 0
        u, v = (x >> (a*k)) & mask, (y >> (a*k)) & mask
        known = 0
        for ii, jj in product(bits(u), bits(v)):
            if (ii, jj) != (i % k, h % k):
                assert a*k+ii not in r or a*k+jj not in s
                known ^= perm[ii] >> jj & 1
        assert scalar(poly, x, y) ^ known == perm[i % k] >> (h % k) & 1
        checked += 1
    return checked


def systems():
    k = 3
    count = entries = mixed = 0
    for b in (2, 3, 4):
        j, j0 = shifts(b)
        n = b*k
        for g in product(range(1 << k), repeat=k):
            if inverse(g) is None:
                continue
            c = add(unit(k), g)

            def lift(a):
                return dot(inverse(add(unit(n), tensor(a, c))), tensor(a, unit(k)))
            exact, short = lift(j), lift(j0)
            geometric = [0]*n
            for h in range(b):
                geometric = add(geometric, tensor(powers(j0, h+1), powers(c, h)))
            assert short == geometric
            for p in permutations(unit(k)):
                # E is the identity. R is chosen so R G^(-1) is p.
                readout = tensor(unit(b), dot(p, g))
                target = dot(readout, exact)
                correction = add(target, dot(readout, short))
                assert n-len(chart(correction, range(n))) <= k
                for i, r in enumerate(target):
                    assert r >> (i//k*k) == p[i % k]
                for left, right in ((correction, [0]*n), ([0]*n, correction)):
                    entries += verify_elimination(target, left, right, b, p)
                count += 1
    print("settings and copy counts, recovered entries:", count, entries)
    rng = Random(299)
    for p in permutations(unit(k)):
        for _ in range(80):
            b, n = 4, 4*k
            target = [rng.randrange(1 << (i//k*k)) | (p[i % k] << (i//k*k))
                      for i in range(n)]
            def perturb():
                x, y = rng.randrange(1 << n), rng.randrange(1 << n)
                return [x if y >> i & 1 else 0 for i in range(n)]
            mixed += verify_elimination(target, perturb(), perturb(), b, p)
    print("entries recovered under independent two-sided errors:", mixed)
    forced = 0
    for p in permutations(unit(k)):
        for _ in range(80):
            b, n = 4, 4*k
            target = [rng.randrange(1 << (i//k*k)) | (p[i % k] << (i//k*k))
                      for i in range(n)]
            # Exactly one pivot on each side at each time, including
            # same-time dependencies in both directions.
            a = [1 << (i//k) for i in range(n)]
            d = [1 << (b+i//k) for i in range(n)]
            got = verify_elimination(target, a, transpose(d), b, p)
            assert got == (k-1)**2
            forced += got
    print("entries recovered with pivots on both sides at each time:", forced)


if __name__ == "__main__":
    systems()
