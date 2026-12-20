"""Exact checks for shifting the reveal density and repairing signed letters."""

from fractions import Fraction as F
from itertools import product
from math import log2, log
from pathlib import Path
from runpy import run_path

r = F(1, 3)
b = r + F(1, 10000)


def moments():
    # Reuse the reviewed rational enclosure routines, with the extra
    # loss from moving the lower integration limit to b.
    check = run_path(str(Path(__file__).with_name("i20-check-private.py")))
    integrate = check["integrate"]
    scale = check["D"]
    rhs = integrate(r, F(1), F(1), F(1), False)
    rhs.append(1 - r - F(1, 200))
    lhs = [F(0)] * len(rhs)
    for k, m, a, l, e, g in check["load_rows"]():
        assert F(k, 200) > b
        upper = integrate(F(k, 200), F(k+1, 200), F(a, scale), F(e, scale), True)
        upper.append(upper[0])
        lhs = [x+y for x,y in zip(lhs, upper, strict=True)]
    gap = min(2*check["lambda_lo"]*(y-9*(b-r))-x for x,y in zip(lhs,rhs,strict=True))
    assert gap > 0
    print("Buffered moment slack, billionths:", (gap*10**9)//1)


def repair():
    laws = [tuple(F(x, 6) for x in row)
            for row in product(range(7), repeat=3) if sum(row) == 6]
    trials = neg = 0
    for v, w in product(laws, repeat=2):
        ell = [(b*y-(b-r)*x)/r for x,y in zip(v,w,strict=True)]
        e = -sum(min(x,0) for x in ell)
        assert sum(ell) == 1 and e >= 0
        neg += e > 0
        for t in (b, F(2,5), F(9,10), F(1)):
            for x,y,z in zip(v,w,ell,strict=True):
                old = (1-b/t)*x+b/t*y
                assert old == (1-r/t)*x+r/t*z
                assert old/(1+e) <= (1-r/t)*x+r/t*max(z,0)/(1+e)
            trials += 1
    print("Mixtures checked:", trials, "law pairs with negative entries:", neg)


if __name__ == "__main__":
    moments()
    repair()
    print("Limiting upper coefficient (numerical):",
          1/(2*log(2)*float(r*(1-r))*(2+log2(4/3))**2))
