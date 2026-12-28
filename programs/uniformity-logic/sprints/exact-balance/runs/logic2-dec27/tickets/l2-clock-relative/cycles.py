"""Verify many untriggered multiplier words without allocating a square."""
from decimal import Decimal, localcontext
from itertools import product
from math import gcd

from cuts import PAIR


def template(h, r, w, a, b, Q):
    # The real formula is used only to propose integer numerators.
    with localcontext() as ctx:
        ctx.prec = 48
        def candidate(i):
            z = (i*r*w + (h-i)*a + i*b) % (w*h)
            return int(Q*Decimal(6)**(Decimal(z)/Decimal(w*h)))
        slopes = [candidate(i) for i in range(h+1)]
    tags = []
    for x, y in zip(slopes, slopes[1:]):
        assert Q <= x < 6*Q
        assert 6*w - (3*x*w+Q)//(3*Q) >= 4
        options = [t for t, (p, q) in PAIR.items() if 3*w*abs(p*x-q*y) <= Q]
        assert len(options) == 1
        tags.extend(options)
    assert tags[0] == ("N" if a < 0 else "D")
    assert tags[-1] == ("D" if b < 0 else "N")
    return slopes[0], slopes[-1]


def check():
    h, r = 1719, 665
    w, Q = 16*h, 10**12
    assert gcd(h, r) == 1
    assert 1024*w*abs(2**h-6**r) < h*min(2**h, 6**r)
    choices = (-2, 2)
    edges = {(a, b): template(h, r, w, a, b, Q) for a, b in product(choices, repeat=2)}
    for a, b, c in product(choices, repeat=3):
        assert edges[a, b][1] == edges[b, c][0]
    # Take the w rows beginning at a knot, omitting the final transition
    # of the last template. Reading each template's first letter decodes it.
    print("side, number of words, bits per word at least",
          w, 2**(w//h), (w//3)*((w-1)//15))


if __name__ == "__main__":
    check()
