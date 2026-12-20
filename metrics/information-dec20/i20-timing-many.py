"""Exact checks for a full-support three-party XOR counterexample."""
from fractions import Fraction as F
from itertools import product

I = ((1, 0), (0, 1))
Z = ((1, 0), (0, -1))
X = ((0, 1), (1, 0))
tilts = (((1, 1), (1, -1)), ((1, -1), (-1, -1)))  # divide by sqrt(2)
left = (((1, 0), (0, 0)), ((0, 0), (0, 1)), Z, X, *tilts)
right = (I, Z, X, *tilts)
bits = range(2)
tags = range(64)


def sparse():
    coeff = {}

    def add(t, v=1):
        assert t not in coeff
        coeff[t] = v

    for i, j, k in product(bits, repeat=3):
        add((i, j, k), (-1)**(i*(j+k)))
    for t in [(2, 1, 0), (2, 0, 1), (3, 2, 2)]:
        add(t)
    for i in bits:
        sign = (-1)**i
        add((4+i, 1, 0))
        add((4+i, 2, 2), sign)
        add((2, 3+i, 0))
        add((3, 3+i, 2), sign)
        add((2, 0, 3+i))
        add((3, 2, 3+i), sign)
    assert len(coeff) == 23
    return coeff


def chi(i, j):
    return (-1)**((i & j).bit_count())


def fill(a, j, k, d, e):
    b = 1 + 2*(5*a+k)
    c = 1 + 2*(5*a+j)
    x, y = chi(b, d), chi(b+1, d)
    u, v = chi(c, e), chi(c+1, e)
    return (x*(u+v) + y*(u-v))//2


def ghz(a, b, c):
    return F(sum(a[i][j]*b[i][j]*c[i][j] for i, j in product(bits, repeat=2)), 2)


def table():
    coeff = sparse()
    used_b, used_c = set(), set()
    for k, l in product(tags, repeat=2):
        assert sum(chi(k, t)*chi(l, t) for t in tags) == 64*(k == l)
    total = [0, 0]  # second coordinate in units of 1/sqrt(2)
    partial = [0, 0]
    counts = [0, 0]
    for a, j, k in product(range(6), range(5), range(5)):
        term = coeff.get((a, j, k))
        if term is None:
            for i in bits:
                b, c = 1+2*(5*a+k)+i, 1+2*(5*a+j)+i
                assert 1 <= b <= 60 and 1 <= c <= 60
                assert (j, b) not in used_b and (k, c) not in used_c
                used_b.add((j, b))
                used_c.add((k, c))
        rows = [0]*64
        cols = [0]*64
        for d, e in product(tags, repeat=2):
            sign = fill(a, j, k, d, e) if term is None else term
            assert sign in (-1, 1)
            counts[sign == 1] += 1
            rows[d] += sign
            cols[e] += sign
        assert all(x == 64*(term or 0) for x in rows+cols)
        scaled = (a >= 4) + (j >= 3) + (k >= 3)
        if term is not None:
            assert scaled <= 1
            total[scaled] += term*ghz(left[a], right[j], right[k])
        if a < 2:
            # Flip the free sector of that Alice setting to either sign.
            for outcome in bits:
                response = list(map(list, left[a]))
                response[1-a][1-a] = (-1)**outcome
                partial[outcome] += (term or 0)*ghz(response, right[j], right[k])
    assert total == [7, 12] and partial == [4, 4]
    assert sum(counts) == 6*320*320
    print('full sign counts (-,+)', counts, 'GHZ numerator 7+6sqrt(2)')
    print('used frequencies per side', len(used_b), len(used_c), 'flat outcomes', partial)


def bounds():
    # For deficit < 1/1024, use sqrt(2)<3/2 and fourth root of 2 <6/5.
    assert F(3, 2)**2 > 2 and F(6, 5)**4 > 2
    assert (F(3, 2)+1)*2*F(6, 5)/32 + F(4, 16) < F(1, 2)
    assert 3*F(1, 2)+2*F(3, 16) < 2
    assert F(1, 2)*(1-F(63, 64)**2) > F(1, 1024)
    for k in [4, 8, 16, 32]:
        r = F(1, 2**k)
        t = r*r/(1+r*r)
        for target in (-1, 1):
            for answers in product((-1, 1), repeat=2):
                sign = target*answers[0]*answers[1]
                mean = 2*r*sign/(1+r*r)
                gain = mean*sign/12
                assert gain > 0 and gain**2 == 4*t*(1-t)/144
    print('strict deletion constants and coherent conditional gains passed')


if __name__ == '__main__':
    table()
    bounds()
