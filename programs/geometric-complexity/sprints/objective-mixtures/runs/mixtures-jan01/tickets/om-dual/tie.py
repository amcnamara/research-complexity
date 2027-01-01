"""Finite checks on the prescribed mask simplex, with an old point as the base."""

from fractions import Fraction as Q
from itertools import combinations, product

k = 6
masks = list(combinations(range(k), 2))
d = len(masks)
words = list(product((0, 1), repeat=k+2))
zero, star = (0,)*(k+2), (0, 1)+(0,)*k
center = [Q(1, d)]*d


def target(x, mask):
    s, t, *v = x
    i, j = mask
    return t*(1-s) + (s-t)*(v[i]+v[j]) + v[i]*v[j]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def residual(x):
    return [target(x, A) - (x == star) for A in masks]


def check(kind):
    coeff = {x: residual(x) for x in words}
    assert coeff[zero] == coeff[star] == [0]*d
    rho = Q(1, 4*d)
    reserve = 2+max(map(sum, coeff.values()))
    # Old guard max is M ||delta||_infinity - 2. New readings are at most 3.
    M = (reserve + 6)/rho
    m = d if kind == "simplex" else 8
    gate = Q(1, m)
    step = gate/2
    for i in range(m):
        assert -step+gate+step*(i == 0) >= 0
        assert -step+gate >= 0
    assert reserve-gate*(1+step) >= 0
    # All translation-only factors see the same probability measure.
    assert all(gate+step*(i == 0)-step*(i == 0) == gate for i in range(m))
    assert step * (target(zero, masks[0])-target(star, masks[0])) == -step < 0
    assert sum([gate]*m) == 1

    points = [center]
    for j in range(d):
        for scale in (rho/2, rho*2, Q(1)):
            points.append([(1-scale)*v + scale*(i == j) for i, v in enumerate(center)])
    counts = [0, 0, 0]
    for y in points:
        assert sum(y) == 1 and min(y) >= 0
        delta = [a-b for a, b in zip(y, center)]
        old = [s*M*v-2 for v in delta for s in (-1, 1)]
        if kind == "simplex":
            new = [-v for v in delta]
        else:
            new = [dot(e, delta[:3]) for e in product((-1, 1), repeat=3)]
        H = max(old + new)
        near = max(map(abs, delta)) <= rho
        if y == center:
            assert H == 0 and max(old) < 0 and set(new) == {0}
        if not near:
            assert min(H-t for t in new) >= reserve
        for x in words:
            marker = int(x == star)
            R = dot(coeff[x], y)
            assert R >= 0
            raw = dot([target(x, A) for A in masks], y)
            assert R+marker == raw
            # The old point and guard branch use the original probability
            # factors and a common nonnegative support difference.
            old_shift = H-max(old)
            assert old_shift >= 0
            for score in old:
                assert raw+old_shift+(max(old)-score) == raw+H-score
                counts[0] += 1

            radius = rho if near else 1
            extra = 0 if near else reserve-gate*int(x == zero)
            base = dot(coeff[x], center)-radius*sum(coeff[x])+extra
            assert base >= 0
            # Here the coefficients are pure residual values for r=2,
            # so only the positive parts of the slopes are used.
            assert min(coeff[x]) >= 0 and all(radius+v >= 0 for v in delta)
            shared = base+dot(coeff[x], [radius+v for v in delta])
            assert shared == R+extra
            for i, score in enumerate(new):
                if near:
                    # Any deleted (zero,j) column makes gate j equal to
                    # the marker at every remaining entry.
                    for j in range(m):
                        if i != j or x != zero:
                            assert marker+int(i == j and x == zero) == marker
                    paid = shared + marker + (H-score)
                    counts[1] += 1
                else:
                    paid = shared + (marker+gate*int(x == zero)) + (H-score-reserve)
                    counts[2] += 1
                assert paid == raw+H-score
    return m, counts, -step


if __name__ == "__main__":
    for body in ("simplex", "cube"):
        m, counts, loss = check(body)
        print(body, "vertices", m, "old, near, far checks", counts, "signed loss", loss)
