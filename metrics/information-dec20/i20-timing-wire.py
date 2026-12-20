"""Finite checks for the two-gap marginal entropy comparison."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("i20-timing-ends.py")))
mul, bell = base["mul"], base["bell"]
bits = range(2)


def games():
    for x, y, s, t in product(bits, repeat=4):
        # GHZ equatorial correlation multiplied by sqrt(2).
        weight = x + y + s
        assert (1, 1, -1, -1)[weight] == (-1)**(x*y + (x+y)*s)
        # Center holds the second half of a prior Bell pair with the left end.
        # Apply H^t Z^s to the second half only. Compare unnormalized amplitudes.
        gate = [[(base["B"][0][i][j] if t else int(i == j)) * (-1)**(s*j)
                 for j in bits] for i in bits]
        assert gate[y][x] == bell(s, t)[x][y]
    for s, t in product(bits, repeat=2):
        # With both ends always answering zero, the center answers s*t.
        assert sum((-1)**(x*y + s*x + t*y + s*t) for x, y in product(bits, repeat=2)) == 2
    for a, b, c, d in product(range(-2, 3), repeat=4):
        assert sum((a + (-1)**t*b + (-1)**s*c - (-1)**(s+t)*d)**2
                   for s, t in product(bits, repeat=2)) == 4*(a*a+b*b+c*c+d*d)


def masks(h, modulus):
    size = 1 << h
    end = size >> 1
    cube = [mul(mul(x, x, modulus), x, modulus) for x in range(size)]
    wire = [0, 0, 0]
    info = [0, 0, 0]
    gain = 0
    for a in range(size):
        def polar(x, y):
            return (a & (cube[x] ^ cube[y] ^ cube[x ^ y])).bit_count() % 2

        def form(x):
            return tuple(polar(x, 1 << i) for i in range(1, h-1))

        c, f, q = polar(1, end), form(1), form(end)
        k = int(any(f)) + int(any(q))
        info[1 if c else k] += 1
        wire[(1 if f == q else 2) if c else k] += 1
        gain += c and f != q
    assert gain == size//2 - 2
    assert [a-b for a, b in zip(info, wire, strict=True)] == [0, gain, -gain]
    print(h, 'no-message counts', wire, 'receiver counts', info, 'improving masks', gain)


def projection_stress():
    # Fixed true vector (1,0) with two alternating noncommuting projections.
    # No renormalization. This exercises the vector recurrence alone.
    x, y, budget = F(1), F(0), F(0)
    for j in range(1024):
        t = F((-1)**j, 64)
        d = 1 + t*t
        err = (1-x)**2 + y*y
        x = (x + t*y)/d
        y = t*x
        budget += t*t/d
        assert (1-x)**2 + y*y <= err + t*t/d
    assert (1-x)**2 + y*y <= budget
    assert 1-x*x-y*y <= 4*budget
    print('1024 projections, error squared %.6f, budget %.6f' %
          (float((1-x)**2+y*y), float(budget)))


if __name__ == '__main__':
    games()
    for pair in [(3, 0b1011), (4, 0b10011), (5, 0b100101), (6, 0b1000011),
                 (7, 0b10000011), (8, 0x11b)]:
        masks(*pair)
    projection_stress()
