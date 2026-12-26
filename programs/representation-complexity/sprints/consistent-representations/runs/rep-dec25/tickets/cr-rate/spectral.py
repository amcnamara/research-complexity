"""Rational checks for spectral.md. No external packages or floating tests."""
from fractions import Fraction as F
import sys

from single import Box, S, certificate, dot, sign


def check():
    w, _ = certificate()
    price = dot(sign, w)
    assert price.mag() < 6*S
    print("Parity contrast of w:", price)
    b = F(".002")
    gaussian = F("1.02")
    assert gaussian*(1-2*b*3) > 1
    atom = F(".052")
    assert (1+atom)*gaussian*2*b*12 < atom
    # Sum of four expected deficits is below 1/2.
    assert 4*atom < F(".25")

    mean_var = F(".013")
    mean_fourth = F(".19")
    assert gaussian*6*b < mean_var
    assert 3*(1+mean_var) < 4
    assert 3*mean_var+4*gaussian*6*b*3 < mean_fourth
    diameter = F("3.465")
    assert diameter**2 > 12
    assert atom*3*mean_var < F(".046")**2 and diameter+F(".046") < 4
    assert 3*mean_var < F(".198")**2 and mean_fourth < F(".436")**2
    assert diameter + 3*F(".198") + mean_var*F(".436") < 5

    length = F(".007")
    assert b*diameter < length
    assert Box(".028").exp().b < Box("1.03").a
    rem = F(".007")
    assert 5*length*F("1.03")/6 < rem
    assert 8*rem*3*length**2 < F(".002")
    assert Box(".002").exp().b < Box("1.003").a
    assert 2*rem*6*F("1.003") < F(".09")
    assert F(".25")-2*F(".09") == F(".07")
    print("Constants checked through the net 0.07 coefficient.")


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions required")
    check()
