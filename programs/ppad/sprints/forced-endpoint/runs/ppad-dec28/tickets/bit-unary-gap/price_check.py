"""Exact finite checks. No numerical optimizer or sampled cubes."""
from fractions import Fraction
from itertools import product


def cube_sums(column):
    # Fold the binary table into the sums on all ternary patterns.
    values = list(column)
    count = len(values)
    assert count > 0 and count & (count-1) == 0
    stride = 1
    while count > 1:
        new = []
        for start in range(0, len(values), 2*stride):
            low = values[start:start+stride]
            high = values[start+stride:start+2*stride]
            new.extend(low)
            new.extend(high)
            new.extend(a+b for a, b in zip(low, high))
        stride *= 3
        count //= 2
        values = new
    return values


def rank(rows, prime):
    basis = {}
    for row in rows:
        for i in range(len(row)):
            if row[i] == 0:
                continue
            if i not in basis:
                inv = pow(row[i], -1, prime)
                basis[i] = [(a * inv) % prime for a in row]
                break
            row = [(a - row[i]*b) % prime for a, b in zip(row, basis[i])]
    return len(basis)


def prefix(s):
    size = 1 << s
    M = (3**s-1)//2
    red, blue, rows = [], [], []
    for x in range(size):
        row = []
        for y in range(size):
            common = x & y
            f = common.bit_count() % 2
            row.append(f)
            # Direct integer expansion of prefix XOR.
            assert f == sum((-2)**(mask.bit_count()-1) for mask in range(1, size)
                            if mask & common == mask)
            live = (x | y) == size-1
            red.append(int(live and f))
            blue.append(int(live and not f and (x, y) not in
                            [(0, size-1), (size-1, 0)]))
        rows.append(row)
    assert rank(rows, 2) == s and rank(rows, 3) == size-1
    assert sum(red) == M and sum(blue) == M-1
    vals = set(zip(cube_sums(red), cube_sums(blue)))
    assert all(abs(u-v) <= 1 for u, v in vals)
    return vals


def suffix(r):
    d = 1 << r
    match, signed, rows = [], [], []
    for a in range(d):
        row = []
        for b in range(d):
            D = int(not (a & b))
            diag = int(a ^ b == d-1)
            y = (int((a | b) == d-1) * (-1)**((a & b).bit_count()))
            assert not D or diag == y
            assert not diag or D
            assert D == sum((-1)**(mask.bit_count()) for mask in range(d)
                            if mask & (a & b) == mask)
            match.append(diag)
            signed.append(y)
            row.append(D)
        rows.append(row)
    assert rank(rows, 2) == rank(rows, 3) == d
    assert sum(match) == d and sum(signed) == 1
    vals = set(zip(cube_sums(match), cube_sums(signed)))
    assert all(abs(p)+abs(q*d-p) <= d for p, q in vals)
    return vals


def verify(s, r, pre, suff):
    d = 1 << r
    M = (3**s-1)//2
    L = min(M, d)
    alpha = Fraction(L-1, M-1) if M > 1 else 1
    beta = Fraction(L, M)
    assert beta*M == L and alpha*(M-1) == L-1
    largest = 0
    for (u, v), (p, q) in product(pre, suff):
        R, B = u*beta, v*alpha
        assert abs(R-B) <= 1 and B <= d-1
        pair = R*Fraction(p, d) - B*Fraction(p-q, d-1)
        largest = max(largest, abs(pair))
    assert largest == 1
    print(s, r, min(s, d), min(2**s-1, d), L, 9**(s+r))


if __name__ == '__main__':
    assert __debug__
    ps = {s: prefix(s) for s in range(1, 5)}
    ds = {r: suffix(r) for r in range(1, 7)}
    print('s r F2-terms real-terms mass cube-pairs-via-distinct-sums')
    for s, r in product(ps, ds):
        verify(s, r, ps[s], ds[r])
    # Unmodified Y^2 on the prefix fails against both suffix bits
    # fixed to one on a single pair when r=2, since p=0 and q=-1.
    assert (0, -1) in ds[2]
    assert Fraction((3**2+1)//2, 2**2-1) == Fraction(5, 3)
