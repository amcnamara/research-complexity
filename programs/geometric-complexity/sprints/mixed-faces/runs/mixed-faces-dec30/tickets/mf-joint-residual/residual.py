"""Finite exact controls for residual.md. No optimization oracle is used."""
from fractions import Fraction as Q
from itertools import product


def words(n):
    return list(product(range(2), repeat=n))


def cycle(u, b, v, d):
    return u*v + (1-u)*d + b*(1-v) - b*d


def correction(u, b, v, d):
    return cycle(u, b, v, d) - u*v + b


def scores(t, e, w):
    """The two anchor pairs are (b,d) and (c,h), indexed by orientation."""
    x, b, c, y, d, h = w
    u, v = int(x == t), int(y == (t ^ e))
    B, D = (b, d) if t == 0 else (c, h)
    C, H = (c, h) if t == 0 else (b, d)
    f = cycle(u, B, v, D)
    g = f + 1-u-v+B+D
    joint = f + correction(1-u, C, 1-v, H)
    return f, g, joint


def local():
    count = 0
    for t, e in words(2):
        zeros = [set() for _ in range(2)]
        for w in words(6):
            x, b, c, y, d, h = w
            f, g, joint = scores(t, e, w)
            assert f in (0, 1) and min(g, joint) >= 0
            assert joint - scores(1-t, e, w)[2] == (
                (x == t) + (y == (t ^ e)) - 1 + (c-b if t == 0 else b-c))
            if b == c == d == h == 0:
                assert f == joint == int(x == t and y == (t ^ e))
                assert g == int(x != t and y != (t ^ e))
            for i, z in enumerate((f, joint)):
                if z == 0:
                    zeros[i].update((a, r, w[a], w[r])
                                    for a, r in product(range(3), range(3, 6)))
        for a, r, val, bit in product(range(3), range(3, 6), range(2), range(2)):
            key = (a, r, val, bit)
            assert key in zeros[0]
            if (a == 0 or val == 0) and (r == 3 or bit == 0):
                assert key in zeros[1]
                count += 1
    return count


def rectangles(p, l, r):
    cols = list(product(range(p), words(l), words(r)))
    rows, full = [], (1 << len(cols)) - 1
    for i, a, e, mask in product(range(l), range(r), range(2), words(p)):
        expected = 0
        marked = [0, 0]
        for n, (j, x, y) in enumerate(cols):
            w = (x[i], 0, 0, y[a], 0, 0)
            q = int(x[i] == mask[j] and y[a] == (mask[j] ^ e))
            expected |= q << n
            for t in range(2):
                f, g, _ = scores(t, e, w)
                assert (f if mask[j] == t else g) == q
                marked[t] |= int(mask[j] == t and f) << n
        assert marked[0] | marked[1] == expected
        rows.append(expected)
    # Close positive rectangles under adding all compatible columns and rows.
    intersections = {full}
    for row in rows:
        intersections.update([z & row for z in intersections])
    area = max(z.bit_count() * sum((z & row) == z for row in rows)
               for z in intersections)
    assert area * 8 == 2**(l+r+p)
    assert sum(row.bit_count() for row in rows) == 4*p*l*r*area
    return len(intersections - {0, full}), area


def fractional():
    # Two blocks per side, k=3. Their free bits follow an odd cycle of flips.
    count = 0
    for flips in words(4):
        if sum(flips) % 2 == 0:
            continue
        for i, a, t, e in words(4):
            X = Y = Q(1, 2)
            Z = Q(1-flips[2*i+a], 2)
            target = {(1, 1): Z, (1, 0): X-Z, (0, 1): Y-Z,
                      (0, 0): 1-X-Y+Z}[t, t ^ e]
            # Use the right anchor block 0 for either right free position.
            # Glue the two tables on the left block by its fair conditional.
            joint = Q(0)
            for x in range(2):
                y = x ^ flips[2*i+a]
                right_zero = (x ^ flips[2*i], 0, 0)
                w = (x, 0, 0, y, *right_zero[1:])
                joint += Q(scores(t, e, w)[2], 2)
            assert joint == target in (0, Q(1, 2))
            count += 1
    # Gluing matters also away from a frozen face. Allow both right bits
    # to be arbitrary deterministic functions of the same left pair.
    tests = 0
    for vs, ds in product(words(4), repeat=2):
        score = sum(Q(cycle(u, b, vs[i], ds[i]), 4)
                    for i, (u, b) in enumerate(words(2)))
        assert 0 <= score <= 1
        tests += 1
    return count, tests


if __name__ == "__main__":
    print("joint zero witnesses", local())
    print("closed rectangles and capacity", [rectangles(*size)
          for size in ((2, 1, 3), (3, 2, 2), (4, 2, 3))])
    print("fractional vertex readings and off-face tests", fractional())
