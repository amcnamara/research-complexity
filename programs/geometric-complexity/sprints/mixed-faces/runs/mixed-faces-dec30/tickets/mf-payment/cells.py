"""Exact finite checks for the projected two-bank cell constraints."""
from fractions import Fraction as Q
from itertools import product


def words(n):
    return list(product((0, 1), repeat=n))


def closed_rectangles(rows, ncols):
    # For any nonempty selection of rows extend first to all compatible
    # columns and then to all rows compatible with the new columns.
    full = (1 << ncols) - 1
    intersections = {full}
    for support in set(rows):
        intersections.update({mask & support for mask in intersections})
    for mask in intersections - {0}:
        containing = [i for i, support in enumerate(rows) if mask & support == mask]
        if containing:
            yield containing, mask


def cells(p, m):
    cols = list(product(range(p), words(m), words(m)))
    keys = list(product(range(m), range(m), (0, 1), words(p)))
    rows = []
    for a, b, parity, z in keys:
        mask = 0
        for i, (j, x, y) in enumerate(cols):
            u, v = z[j], z[j] ^ parity
            # Coefficient on the displayed product is independent of j.
            value = ((1-u) * (1-v) + (2*u-1) * (1-v) * x[a]
                     + (2*v-1) * (1-u) * y[b] + (1-2*parity) * x[a]*y[b])
            assert value == int((x[a], y[b]) == (u, v))
            mask |= value << i
        rows.append(mask)
    total = sum(row.bit_count() for row in rows)
    assert 2*total == p*m*m*2**p*4**m
    count = largest = 0
    for selected, mask in closed_rectangles(rows, len(cols)):
        r = len({keys[i][0] for i in selected})
        s = len({keys[i][1] for i in selected})
        t = len({j for i, (j, _, _) in enumerate(cols) if (mask >> i) & 1})
        assert len(selected)*2**t <= r*s*2**p
        assert mask.bit_count()*2**(r+s) <= t*4**m
        largest = max(largest, len(selected)*mask.bit_count())
        count += 1
    assert 8*largest == 2**p*4**m
    assert largest * (4*p*m*m) == total
    return count, largest, total


def small_face():
    def display(a, b, x, y):
        return (a, b, x, y, a*b, a*x, a*y, b*x, b*y, x*y)

    def loss(c):
        return 1-c[0]-c[1]+2*c[4]+c[5]+c[1]-c[8]

    winners = [display(*w) for w in words(4) if loss(display(*w)) == 0]
    assert sorted(c[-1] for c in winners) == [0, 0, 0, 1]
    fake = display(1, 0, 0, 1)[:-1] + (1,)
    assert loss(fake) == 0 and fake[-1] != fake[7]
    count = 0
    for nums in product(range(9), repeat=4):
        if sum(nums) == 8:
            c = [Q(sum(a*b for a, b in zip(nums, vs)), 8) for vs in zip(*winners)]
            assert loss(c) == 0 and c[-1] == c[7]
            count += 1
    return count


def fractional():
    # Independent one-bit tables with an odd parity cycle, plus a guard.
    # Conditional bit means are all 1/2 at both labels.
    p = m = 2
    lam = Q(1, 5)
    weights = (Q(1, 3), 1-lam-Q(1, 3))
    guard_s = (lam/2, lam/3)
    guard_pair = lam/2
    excess = 2*guard_pair - sum(guard_s)
    assert excess > 0
    guard_x = [[s/2, s] for s in guard_s]
    guard_y = [[s, s/3] for s in guard_s]
    guard_xy = [[lam/5, lam], [0, lam/7]]
    N = m*m*(p+1)
    step = Q(1, 2*N)
    count = 0
    pairs = list(product(range(m), repeat=2))
    for test in product(list(product((0, 1), words(m))), repeat=p):
        for signs in words(m*m):
            primal = lam+excess
            dual = excess
            for j, (side, q) in enumerate(test):
                g = (guard_x, guard_y)[side][j]
                primal += m*weights[j]/2
                for i in range(m):
                    mismatch = guard_s[j]-g[i] if q[i] else g[i]
                    assert mismatch >= 0
                    primal += mismatch
                    dual += mismatch
            for (a, b), sign in zip(pairs, signs):
                theta = (2*sign-1)*step
                raw = [(1, guard_xy[a][b])]
                reading = guard_xy[a][b]
                for j, (side, q) in enumerate(test):
                    z = q[b if side else a]
                    w = weights[j]
                    y = (guard_x if side else guard_y)[j][a if side else b]
                    raw.append((-z, y))
                    parity = (a*b) ^ j
                    reading += (1-parity)*w/2 - z*(y+w/2)
                    for xbit, ybit in words(2):
                        fixed, other = (ybit, xbit) if side else (xbit, ybit)
                        coeff = (fixed != z)*(Q(1, m) + theta*(1-2*z)*other)
                        assert (coeff > 0) == (fixed != z)
                        if xbit ^ ybit == parity:
                            dual += coeff*w/2
                primal += theta*reading
                for c, entry in raw:
                    assert 0 <= entry <= lam and Q(1, N)+c*theta > 0
                    dual += (Q(1, N)+c*theta)*entry+(lam-entry)/N
            assert primal == dual and dual >= lam/2
            count += 1
    return count


if __name__ == "__main__":
    for size in [(1, 1), (2, 1), (2, 2), (3, 2), (2, 3)]:
        print("p, m, closed rectangles, max area, positives", *size, *cells(*size))
    print("winning mixtures", small_face())
    print("fractional primal and dual identities", fractional())
