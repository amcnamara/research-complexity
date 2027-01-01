"""Exact scalar and simultaneous checks for translated parabola grids."""
from fractions import Fraction as F


def target(f, levels):
    # Dual row for max 2 f x - x^2 on the consecutive grid.
    coeffs = []
    for h in reversed(range(1, levels+1)):
        n = 2**h-1
        a, b = max(0, 2*f-n), max(0, n-2*f)
        coeffs += [a, b]
        f -= a
    return coeffs


def point(j, levels):
    slacks = []
    for h in reversed(range(1, levels+1)):
        n = 2**h-1
        y = min(j, n-j)
        slacks += [n-y-j, j-y]
        j = y
    return slacks


def check(levels):
    h = F(1, 2**(levels-1))
    t = h/7
    grid = [t+h*j for j in range(2**levels)]
    cols = [point(j, levels) for j in range(len(grid))]
    count = 0
    for u in [F(-5), F(0), F(1), F(1, 4), F(5, 3), F(10**40), t+h/2, t]:
        row = target((u-t)/h, levels)
        gap = min((x-u)**2 for x in grid)
        if u != t:
            assert gap > 0
        assert len(row) == 2*levels and min(row) >= 0
        for x, col in zip(grid, cols):
            assert min(col) >= 0
            assert h*h*sum(a*b for a, b in zip(row, col))+gap == (x-u)**2
            step = h/13
            assert (x+step-u)**2+(x-step-u)**2-2*(x-u)**2 == 2*step**2
            count += 1
    return count


if __name__ == "__main__":
    print("shifted entries and second differences", sum(check(i) for i in range(1, 11)))
