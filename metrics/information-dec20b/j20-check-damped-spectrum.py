"""Rational disk, repeated rate and tail-budget tests."""
from fractions import Fraction as F


def disk(u, dx, dy, rates):
    # z=dx+i(u+dy), center iu. Products stored in rational Cartesian form.
    radius = min(1, u*u)/4
    assert dx*dx+dy*dy <= radius**2
    x, y = dx, u+dy
    a, b = F(1), F(0)
    for s in rates:
        denom = (x+s)**2 + y*y
        p, q = (x*x+y*y-s*s)/denom, (2*y*s)/denom
        pc, qc = (u*u-s*s)/(u*u+s*s), (2*u*s)/(u*u+s*s)
        assert (p-pc)**2 + (q-qc)**2 <= (2*s/3)**2
        a, b = a*p-b*q, a*q+b*p
        assert a*a+b*b <= 4
    assert (1-a)**2 + b*b <= (F(16, 3)*sum(rates)/u)**2


def main():
    tests = 0
    for rates in [[F(1, 49)]*49, [F(1, 2**24)]*98,
                  [F(1, 100), F(1, 2**16), F(1, 100)]*49]:
        assert sum(rates) <= 1
        for u in [F(1, 2**25), F(1, 49), F(1), F(17)]:
            r = min(1, u*u)/4
            for dx, dy in [(r, 0), (-r, 0), (0, r), (0, -r), (-3*r/5, 4*r/5)]:
                disk(u, dx, dy, rates)
                tests += 1
    assert 49*4*sum(range(1, 41)) == 160720
    assert 1100-2*512 >= 76
    assert 1-49*(F(1, 3)-F(1, 32)) < -12
    assert 1-F(461, 32) < -12
    assert 2-F(41, 8) < -1 and 2-F(15*41, 32) < -1
    # ln(7/4 * .99) > .54 by the first two odd terms.
    z = F(693-400, 693+400)
    assert 2*(z+z**3/3) > F(54, 100)
    print(tests, "disk checks, rational exponents and test margin")


if __name__ == "__main__":
    main()
