"""Finite rectangle and shifted-cell checks on the same 2-by-2 instance."""
from fractions import Fraction
from itertools import product

from payments import SCALE, STATES

BITS = list(product(range(2), repeat=2))
COL = list(product(range(2), BITS, BITS))
ROWS = list(product(range(2), range(2), range(2), BITS))


def cell(row, col):
    a, b, e, mask = row
    j, x, y = col
    return int((x[a], y[b]) == (mask[j], mask[j] ^ e))


def visible(row, col):
    # Evaluate the four projected cell formulas, including the chosen mask.
    j, x, y = col
    a, b, e, u = row
    v = x[a]*y[b]
    if e:
        return x[a]-v if u[j] else y[b]-v
    return v if u[j] else 1-x[a]-y[b]+v


def rectangles(rows):
    # All nonempty intersections of positive column sets. Closing under
    # rows then includes every rectangle of largest area.
    supports = [{c for c in COL if cell(r,c)} for r in rows]
    intersections = {frozenset(COL)}
    for s in supports:
        intersections |= {v & s for v in intersections if v & s}
    positives = sum(map(len, supports))
    largest = max(len(v)*sum(v <= s for s in supports) for v in intersections)
    assert largest == 4*16//8
    assert positives == 4*(len(rows)//4)*largest
    return (positives, largest, positives//largest)


def site_value(row, h):
    # Coefficients on selector-bank coordinates in the visible cell slack.
    a, b, e, mask = row
    def component(j, k, side):
        return int(h[2*j+k]//2 == side)*(2*(h[2*j+k] % 2)-1)
    value = 0
    for j in range(2):
        x, y = component(j,a,0), component(j,b,1)
        value += (x if mask[j] else y) if e else (0 if mask[j] else -x-y)
    return SCALE*value


def priority(h):
    return SCALE*sum((2-s//2)*(2*(s % 2)-1) for s in h)


def check():
    assert all(cell(r,c) == visible(r,c) for r,c in product(ROWS,COL))
    # On the one-selector face use the bank priority with weight 8.
    # It is zero on the atom part. No reliance on a per-price choice of h.
    best = (1,)*4
    for r in ROWS:
        values = {h: 8*priority(h)-site_value(r,h) for h in STATES}
        assert {h for h in STATES if values[h] == max(values.values())} == {best}
    even = [r for r in ROWS if r[2] == 0]
    print("positive entries, largest area, ratio", rectangles(even), rectangles(ROWS))
    # Check all optimizer ties on both signs. The opposite corner loses 2.
    boxes = list(product((-1,1), repeat=4))
    tied = 0
    near = Fraction(1, 2*32**2)
    assert near*(1+near) < Fraction(1, 32**2)
    for r in ROWS:
        i = 2*r[0]+r[1]
        sign = 1-2*r[2]
        heights = {v: -sign*v[i] for v in boxes}
        tied += sum(score == 1 for score in heights.values())
        for col in COL:
            assert min(visible(r,col)-s+1 for s in heights.values()) == cell(r,col)
            shift = visible(r,col) + near
            assert (shift <= near) == (cell(r,col) == 0)
    assert tied == 256
    print(f"tie contacts={tied}, diamond comparisons={len(ROWS)*len(STATES)}")


if __name__ == "__main__":
    check()
