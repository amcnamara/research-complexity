"""Exact controls on the first-record price and on simultaneous menu savings."""
from fractions import Fraction as F


def lower_log(x):
    # Lower bound log_2 x by two integer powers.
    return F((x.numerator**1024).bit_length()-1
             - (x.denominator**1024).bit_length(), 1024)


def reverse():
    b = 65536
    prev = F(1)
    total = F(0)
    for j in range(1, 9):
        d = 1-F(j, 16)
        g = F(1, 2)/d
        a = g/b**2
        w = d+F(1, b)+6/(b**3*g)
        y = 1-g
        assert F(1, 2) <= w < prev
        # Discard the entire short derivative. Use right endpoints on
        # eight equal parts for the nonnegative decreasing long term.
        if y:
            width = (prev-w)/8
            for step in range(1, 9):
                u = w+width*step
                total += width*y/2 * lower_log(1+(1-a)/(u*y))
        prev = w
    assert total > F(152, 1000)
    print("eight-test lower", total, float(total))


def mesh():
    for k in range(3, 512):
        length = F(1, 2*(2*k+1))
        # Mesh choice for the proof. Every selected equal piece has
        # the same number of cells and the same triangular sum.
        cells = 48 * length.denominator
        step = length/cells
        saving = (step**2*cells*(cells+1)/2)/12
        assert saving >= length**2/24 > step
    print("interval menus checked", 512-3)


if __name__ == "__main__":
    reverse()
    mesh()
