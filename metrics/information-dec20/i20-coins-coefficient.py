"""Checks for endpoint rigidity and the first-order reveal perturbation."""
from fractions import Fraction as F
from math import log2, log
from pathlib import Path
from runpy import run_path

r = F(1, 3)
b = r + F(1, 10000)


def check_endpoints():
    old = run_path(str(Path(__file__).with_name("i20-coins-private-sharp.py")))
    ilog, scale, upper_ln = (old[key] for key in ("ilog", "S", "NH"))
    count = 0
    for k,m,a,left,e,right in old["rows"]():
        for j,w in ((k,left), (k+1,right)):
            assert m > 0 and F(j,200) >= F(2,5)
            u = F(200,3*j)
            assert 3*w*upper_ln < m*scale
            assert 9*w*upper_ln < 4*m*u*scale
            assert 3*w*scale > m*(ilog(200)[1]-ilog(2*(3*j-200))[0])
            count += 1
    return count


def check_conditional_weights():
    total = 0
    # Include densities on both sides of b and changes of both signs.
    for p in (F(1,10), r, (r+b)/2, b, F(3,7), F(9,10)):
        for t in (F(2,5), F(1,2), F(9,10), F(1)):
            actual = reference = deviation = 0
            theta0 = (b-r)/(1-r)
            for bit in (0, 1):
                mass = p if bit else 1-p
                theta = min(b,p)/p if bit else max(b-p,0)/(1-p)
                w = (theta+(1-theta)*(t-b)/(1-b))/t
                u = (1-r/t)*(1-theta)/(1-b) + r/t*bit/p
                xi = (theta-theta0)/(1-theta0)-bit
                assert w-u == (xi+bit*(p-r)/p)/t
                assert u >= F(1,6)
                actual += mass*w
                reference += mass*u
                deviation += mass*xi
            assert actual == reference == 1 and deviation == r-p
            total += 1
    return total


if __name__ == "__main__":
    print("Strict endpoint checks:", check_endpoints())
    print("Conditional kernel pairs:", check_conditional_weights())
    print("Quadratic coefficient (numerical):", 1/(2*log(2)*float(r*(1-r))*(2+log2(4/3))**2))
