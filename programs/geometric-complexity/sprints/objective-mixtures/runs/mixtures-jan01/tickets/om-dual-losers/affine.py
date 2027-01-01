"""Comparison controls on the r=4 direct mixture square and on tied branches."""
from itertools import product
from fractions import Fraction as F


def compare():
    # Frequencies x=w01 and y=w23, via four four-label masks and
    # independent inclusion of the indicated pairs.
    masks = {(0, 0): {4, 5, 6, 7}, (1, 0): {0, 1, 4, 5},
             (0, 1): {2, 3, 4, 5}, (1, 1): {0, 1, 2, 3}}
    fake = exact = flow_count = 0
    for a, b in product(range(11), repeat=2):
        x, y = F(a, 10), F(b, 10)
        weights = {(p, q): (x if p else 1-x)*(y if q else 1-y) for p, q in masks}
        assert sum(weights.values()) == 1
        assert x == sum(weights[t] for t in masks if {0, 1} <= masks[t])
        assert y == sum(weights[t] for t in masks if {2, 3} <= masks[t])
        # u=max(0,x), v=max(u,x), w=max(v,y). The pattern of x>y>0
        # fixes u=x and w=v, and has a tied comparison for v.
        for v10 in range(max(a, b), 13):
            u, v, w = x, F(v10, 10), F(v10, 10)
            assert min(u, u-x, v-u, v-x, w-v, w-y) >= 0
            # At gate 2 the difference evaluated on a witness is
            # bounded by u-x by the selected earlier slack.
            permitted = (v-u)+(v-x) <= u-x
            assert permitted == (u == v and v >= y)
            if permitted:
                assert u+v+w == 2*x+max(x, y)
                exact += 1
            elif y > x:
                assert u+v+w > 2*x+max(x, y)
                fake += 1
        # Full flows at the two choices of the tied gate and fractional
        # allocations there, keeping the outer branch and u branch fixed.
        for j in range(13):
            w_left = F(j, 12)
            for l in range(9):
                v_left = (1+w_left)*F(l, 8)
                v_right = 1+w_left-v_left
                u_right = 1+v_left
                vertex_reading = (u_right+v_right)*x+(1-w_left)*y
                assert vertex_reading == (2+w_left)*x+(1-w_left)*y
                gap = (1+w_left)*(x-x)+w_left*max(0, y-x)+(1-w_left)*max(0, x-y)
                assert gap == 2*x+max(x, y)-vertex_reading
                flow_count += 1
    print("genuine", exact, "false contacts over y>x", fake, "flow tests", flow_count)


def square():
    cnt = 0
    for i, j in product(range(17), repeat=2):
        p, q = F(i, 16), F(j, 16)
        lo, hi = max(0, p+q-1), min(p, q)
        assert lo <= p*q <= hi
        if p in (0, 1) and q in (0, 1):
            assert lo == hi == p*q
        cnt += 1
    print("square points", cnt)


if __name__ == "__main__":
    compare()
    square()
