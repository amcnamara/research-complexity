"""Verify the one-choice comparator against the original rational family."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

parent = run_path(str(Path(__file__).with_name("i20-value-noside.py")))

for m in [2, 3, 4, 8, 16, 32]:
    t, h, d, c = parent["construction"](m)
    # Recover the original target parameters for the cell check.
    lam = [F(1, 5*(m-1))]*(m-1)+[F(4, 5)]
    a = [t**(m-1-i) for i in range(m)]
    a = [x/sum(a) for x in a]
    D = sum(x/y for x, y in zip(lam, a))
    b = [x/(y*D) for x, y in zip(lam, a)]

    def test(u):
        p = u*(1-u)/D
        z = u*u+2*p-F(3, 5)
        return -1 if z <= 0 else 1 if z >= t*p/4 else 0

    u = parent["between"](test, F(7, 10), F(4, 5))
    supply = h*(1-h)
    assert supply < u*(1-u)*a[-1]*b[-2]
    assert (1-h)**2 > u*u
    assert u*u+2*supply > F(3, 5)
    lower = 1-h-20*t
    upper = (1-h)*d[-1]+h*c[-2]
    assert upper == 1+(1-h)/(4*m)
    assert 0 < lower < upper < lower*(1+F(1, 3*m))
    for idx in range(m-1):
        assert (1-h)*d[idx+1]+h*c[idx] == upper
    print("One-branch relative excess below 1/", 3*m)
