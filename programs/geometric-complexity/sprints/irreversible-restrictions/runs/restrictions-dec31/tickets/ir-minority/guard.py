"""Rational checks of the displacement on one protected row with three entries.

Only local row fields and the two feature blocks are tested.
"""
from fractions import Fraction as F
from itertools import product, combinations

D = ((1, -2, 1, 0), (0, 1, -2, 1), (-1, 1, 1, -1))
R = tuple(F(k, 3) for k in (-3, -1, 1, 3))
C = sum(abs(x) for row in D for x in row)
ZERO = (0, 0, 0)


def alter(mu, r, v, row, pos, offset, forced=None):
    forced = forced or {}

    def block(g, x, shift):
        signal = [(max(t, 0) if i+g not in forced else forced[i+g]*t)
                  for i, c in enumerate(R) for t in (mu+c*x+shift,)]
        return tuple(sum(a*b for a, b in zip(d, signal)) for d in D)

    delta = block(0, r, 0)
    z = tuple(a+b for a, b in zip(row, delta))
    # pos denotes the largest field contribution from other labels.
    guard = max(-pos-sum(max(a, 0) for a in z)-C*abs(r)-abs(offset), 0)
    rho = F(guard)/(C+1)
    theta = max(abs(mu)-2*abs(r), 0)/F(2)
    clipped = r + min(theta, max(-theta, v))
    correction = block(4, clipped, rho)
    last = tuple(a-b for a, b in zip(z, correction))
    if not forced:
        assert block(4, clipped, 0) == delta
        assert sum(abs(x) for x in delta) <= C*abs(r)
        assert sum(abs(x-y) for x, y in zip(last, row)) <= C*rho
        if rho == 0:
            assert row == last
        else:
            for mask in product((0, 1), repeat=3):
                for w in (row, last):
                    assert pos + sum(x*i for x, i in zip(w, mask)) < 0
    return last


def inputs():
    count = changed = 0
    for mu, r, v in product((-3, -1, 0, 1, 3), (-1, 0, 1), (-1, 0, 1)):
        for row in product((-1, 0, 2), repeat=3):
            for pos, offset in product((-32, -16, -5, 0, 2), (0, 1)):
                last = alter(mu, r, v, row, pos, offset)
                count += 1
                changed += (last != row)
    assert changed > 0
    return count, changed


def fixes():
    for j in range(4):
        for k in range(j):
            assert D[0][j]*D[1][k] != D[0][k]*D[1][j]
    for row in D:
        assert sum(row) == 0 and sum(c*x for c, x in zip(row, R)) == 0
    count = derivative = 0
    for size in (1, 2):
        for slots in combinations(range(8), size):
            for bits in product((0, 1), repeat=size):
                forced = dict(zip(slots, bits))

                def changed(r, v):
                    for mu in (-3, 3):
                        out = alter(mu, r, v, ZERO, 1, 1, forced)
                        assert sum(out) == 0
                        if max(out) > 0:
                            return True
                    return False

                if not changed(0, 0):
                    assert changed(F(1, 10), 0) or changed(0, F(1, 10))
                    derivative += 1
                count += 1
    return count, derivative


if __name__ == "__main__":
    print("guard, actual changes", inputs())
    print("slot specifications, requiring a direction", fixes())
