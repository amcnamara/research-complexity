"""Rational cap cancellation in a terminal matrix with two large modes."""
from fractions import Fraction as F
from itertools import combinations, product


def compress(block, sign):
    return (block[0]+sign*(block[1]+block[2])+block[3])/F(4)


def test(r, sign):
    t = F(1, 4*r*r)
    h = 1-t
    ell = F(1, 2**(128+r*r))
    # Two prototype vectors with norm squared h and inner product t.
    assert h > t > ell
    unit = (1, sign, sign, 1)
    groups = list(range(2*r))
    extra = [2*r]
    code = []
    total = F(0)
    zeros = 0
    for i in groups+extra:
        price = h if i in groups else F(0)
        w = sign*(price-1)
        W = (F(0), w, w, F(0))
        H = tuple(price*x for x in unit)
        left = tuple(x-y for x, y in zip(H, W))
        assert left == (price, sign, sign, price)
        d = compress(left, sign)
        bump = max(0, 1-d)
        assert bump == abs(w)/2
        shift = r*t if i in groups else F(0)
        residual = shift+bump-compress(W, sign)
        assert residual == shift+abs(w)
        assert residual >= (r*t if i in groups else 0)
        assert price+residual == 1+shift
        code.append(1+shift)
        total += residual/(1+shift)
    assert total < 2
    for i, j in combinations(groups+extra, 2):
        coeff = F(0) if j in extra else h if i//r == j//r else t
        H = tuple(coeff*x for x in unit)
        if j in extra or i//r == j//r:
            left = H
        elif (i, j) == (0, r):
            left = (ell, sign*ell, F(0), ell)  # asymmetric edge
        elif (i, j) == (1, r+1):
            left = tuple(ell*x for x in unit)
        else:
            left = (F(0),)*4
        W = tuple(x-y for x, y in zip(H, left))
        cap = max(map(abs, left))
        recovered = compress(H, sign)-compress(W, sign)
        assert recovered == compress(left, sign)
        assert recovered**2 <= cap**2*code[i]*code[j]
        if i//r != j//r and j not in extra:
            assert abs(compress(W, sign)) <= t
            if not cap:
                zeros += 1
            # Keeping the low rank part alone breaks even the positive cap.
            assert compress(H, sign)**2 > cap**2*code[i]*code[j]
        if (i, j) == (1, r+1):
            assert recovered == cap and recovered/(1-t/2) > cap
        if (i, j) == (0, r):
            assert recovered == 3*cap/4
    assert zeros == r*r-2
    return zeros


if __name__ == "__main__":
    runs = [test(r, sign) for r, sign in product((3, 8, 17, 32, 48), (-1, 1))]
    print(len(runs), "signed settings, forbidden cancellations", sum(runs))
    print("smallest positive bridge exponent", -(128+48**2))
