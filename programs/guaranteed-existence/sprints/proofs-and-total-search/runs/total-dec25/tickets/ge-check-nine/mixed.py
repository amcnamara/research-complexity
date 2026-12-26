"""Test the defect when two extra literals come from *different* links.

Use the first two shrinking links and the terminal link in a toy chain with
n=2 and depth parameter 2. The number of *distinct* activity variables used
on the opposite layer is at most two in each test.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, lcm

from rank import lagrange, rank_weights


def counts(left, right):
    # Each internal bit is a sum of the edges strictly after its cut.
    return [x*sum(b[k:]) for a, b in ((left, right), (right, left))
            for x in a for k in range(1, len(b))]


def slices(z):
    for mask in product(range(2), repeat=4):
        k = sum(mask)
        yield mask, lagrange(4, k, z)/comb(4, k)


def trials():
    first, second = F(5, 2), F(9, 4)
    for (x, wx), (y, wy) in product(slices(first), slices(second)):
        # Actual lists plus the formal total on each side.
        yield wx*wy, (
            ((1,)*5, x+x, F(5), F(5)),
            (x+(1, 1), y+y, first+2, 2*second),
            (y, (1, 1), second, F(2)),
        )


def residual(a, b, h, opposite):
    # Conditional on one specified active edge, the marked unused
    # port has probability (a-t)/(a-1) to remain unmatched at rank t.
    if a < 2 or b == 0:
        return F(0)
    w = rank_weights(a, b, h, 2)
    return sum(wt*F(t, a*b)*(F(a-t, a-1) - (h-opposite)/(h-1))
               for t, wt in enumerate(w))


def mixed():
    tests = states = 0
    for index in range(3):
        for side in range(2):
            rows = []
            for w, links in trials():
                l, r, h, k = links[index]
                a, b = (sum(l), sum(r)) if not side else (sum(r), sum(l))
                d = residual(a, b, h, k if not side else h)
                if not d:
                    continue
                foreign = []
                for j, (left, right, scale, _) in enumerate(links):
                    if j != index:
                        # The common multiplier 1/scale is constant within
                        # each foreign link and can be dropped in a zero test.
                        weights = rank_weights(sum(left), sum(right), scale, 2)
                        assert sum(t*wt for t, wt in enumerate(weights))*scale == sum(left)*sum(right)
                        foreign.extend(counts(left, right))
                own = []
                for p in range(len((l, r)[side])):
                    lists = [list(l), list(r)]
                    active = lists[side][p]
                    lists[side][p] = 0
                    own.extend(active*v for v in counts(*lists))
                rows.append((d*w, own, foreign))
            # Zero residuals for a constant opposite size need no averaging.
            if not rows:
                continue
            den = lcm(*(w.denominator for w, _, _ in rows))
            totals = [[0]*len(rows[0][2]) for _ in rows[0][1]]
            for w, own, foreign in rows:
                states += 1
                v = int(w * den)
                nonzero = [(j, x*v) for j, x in enumerate(foreign) if x]
                for z, out in zip(own, totals):
                    if z:
                        for j, y in nonzero:
                            out[j] += z*y
            assert all(not any(row) for row in totals)
            tests += len(totals)*len(totals[0])
    return tests, states


def adverse():
    # Take the two last-slot edge indicators reading the same x[3].
    u = v = joint = 0
    for w, links in trials():
        s = F(links[0][1][-1], links[0][2])
        t = F(links[1][0][3]*links[1][1][-1], links[1][2])
        u += w*s
        v += w*t
        joint += w*s*t
    covariance = joint-u*v
    assert covariance == F(3, 512)
    # Removing the second, still available copy of the active port
    # after the first edge would change the predicted defect by this much.
    error = u / 4
    assert error == F(1, 32)
    return covariance, error


if __name__ == "__main__":
    print("mixed residual entries, nonzero weighted rows", *mixed())
    print("independence error, discounting both copies", *adverse())
