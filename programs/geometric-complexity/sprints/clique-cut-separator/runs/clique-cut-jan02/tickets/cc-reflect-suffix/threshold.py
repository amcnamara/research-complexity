"""Finite certificate checks for the inverse square root tolerance."""
from fractions import Fraction as Q
from itertools import product


def check_coefficients():
    # Four selected rows, with one copy of each antipodal direction.
    rows = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    # Their sum of outer products is 2I.
    tests = 0
    for a, b in product(range(-8, 9), repeat=2):
        x, y = Q(a, 8), Q(b, 8)
        if x*x+y*y > 1:
            continue
        coeff = [(x*p+y*q)/2 for p, q in rows]
        assert sum(c*p for c, (p, _) in zip(coeff, rows)) == x
        assert sum(c*q for c, (_, q) in zip(coeff, rows)) == y
        L = (x*x+y*y)/2
        assert sum(v*v for v in coeff) == L
        assert sum(map(abs, coeff))**2 <= 4*L <= Q(8, 3)
        for v, (p, q) in zip(coeff, rows):
            det = (2-p*p+x*x)*(2-q*q+y*y)-(x*y-p*q)**2
            assert det == 4*((1-Q(1, 2))*(1+L)+v*v) <= 4
            tests += 1
    # Exact endpoint identity at a range of much bigger ranks.
    for h in (1, 2, 3, 4, 7, 12, 37, 1024, 2**93):
        m = h*h
        assert Q(m*h, m-h+1) == h+1-Q(1, m-h+1) < h+1
    return tests


def check_repair():
    count = 0
    for e in (Q(1), Q(1, 2**211)):
        # h=3 gives rational endpoint e/2. Use signed basis coefficients.
        eta = e/2
        rho = Q(39, 40)*e
        for coeff in product((Q(-3, 5), Q(1, 3), Q(0), Q(3, 5)), repeat=3):
            row = rho-eta*sum(map(abs, coeff))
            assert row > 0
            for signs in product((-1, 0, 1), repeat=3):
                extra = row
                error = 0
                for c, s in zip(coeff, signs):
                    v = s*eta
                    error += c*v
                    for b in (-1, 1):
                        term = (abs(c)+b*c)/2*(eta-b*v)
                        assert term >= 0
                        extra += term
                assert 9-e+error+extra == 9-(e-rho)
                count += 1
    return count


def test_masks():
    count = 0
    for n in range(1, 9):
        total = (1 << n)-1
        for x in range(1, total+1):
            hist = [0, 0, 0]
            dist = x.bit_count()
            for mask in range(total+1):
                fee = 0
                adjusted = 0
                for group in (mask, total ^ mask):
                    p = 0
                    for i in range(n):
                        if (group >> i) & 1:
                            bit = (x >> i) & 1
                            step = bit+p-(bit ^ p)
                            assert step == 2*bit*p >= 0
                            adjusted += step
                            p ^= bit
                    fee += p
                assert adjusted == dist-fee
                hist[fee] += 1
                count += 1
            assert hist == ([0, total+1, 0] if dist % 2 else [1 << (n-1), 0, 1 << (n-1)])
            for e in (Q(1), Q(1, 2**129)):
                assert sum(a*(dist-j*e) for j, a in enumerate(hist)) == (total+1)*(dist-e)
    return count


if __name__ == "__main__":
    print("Gram substitutions", check_coefficients())
    print("Signed coefficient payments", check_repair())
    print("Pair partitions", test_masks())
