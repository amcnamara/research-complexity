"""Rational lift and explicit nonnegative weights. No floating point or optimization."""

from fractions import Fraction as Q
from math import factorial, isqrt


def dot(x, y):
    assert len(x) == len(y)
    return sum(a * b for a, b in zip(x, y))


def bits(x):
    return max(abs(x.numerator).bit_length(), x.denominator.bit_length())


def rotations(tol):
    # nu = 1 + ceil(log2(1 / tol))
    v, upper = Q(1, 2), Q(1)
    while True:
        c = (1 - v * v) / (1 + v * v)
        b = 2 * v / (1 + v * v)
        assert c * c + b * b == 1
        yield c, b
        if upper <= tol:
            assert 1 <= 1 / c <= 1 + tol
            return
        v *= Q(2, 3)
        upper /= 2


def factors(vector, h, e, row):
    """Evaluate just one side of the factorization at one word."""
    vals = vector + [Q(0)] * ((1 << (len(vector) - 1).bit_length()) - len(vector))
    out = []

    def charge(x):
        # Against a dual value y these two terms give |x||y| - xy.
        out.extend((max(x, 0), max(-x, 0)) if row else (2 * max(-x, 0), 2 * max(x, 0)))
        return abs(x)

    level = 1
    while len(vals) > 1:
        new = []
        tol = (e / 8) / 2**(level + 1)
        for x, y in zip(vals[::2], vals[1::2]):
            r, s = charge(x), charge(y)
            for c, b in rotations(tol):
                r, s = c * r + b * s, charge(-b * r + c * s)
            if row:
                out.append((b / c) * r - s)
                new.append(r)
                assert r * r <= x * x + y * y
            else:
                out.append(s)
                new.append(r + (b / c) * s)
                assert new[-1] ** 2 <= (1 + tol) ** 2 * (x * x + y * y)
        vals = new
        level += 1
    root = vals[0]
    out.extend((h - root, 1) if row else (root, 1 - e / 2 - h * root))
    assert min(out) >= 0
    return out


def check(n, mask, conservative=False):
    words = range(1 << n)
    code = {x: [Q(int(((x >> i) & 1) == j)) for i in range(n) for j in range(2)]
            for x in words}
    yes = {x for x in words if (x & mask).bit_count() % 2}
    no = set(words) - yes

    # W has operator norm one. On the active coordinates it is either
    # diagonal or exchanges the two normalized sign vectors with a minus.
    def apply(v):
        if mask == 1:
            return [-v[0], v[1]] + [Q(0)] * (2 * n - 2)
        assert mask == 3
        a, b = (v[0] - v[1]) / 2, (v[2] - v[3]) / 2
        return [-b, b, -a, a] + [Q(0)] * (2 * n - 4)

    k = 1 + n + n * (n - 1) // 2
    mu = Q(1, n * k * factorial(k)) if conservative else Q(1, n)
    shift = mu / 8
    e = mu**2 / 8
    scale = 1 << (16 / e).numerator.bit_length()
    square = n * (1 - e)
    h = Q(1 + isqrt(int(square * scale**2)), scale)
    assert square <= h * h <= (1 + e / 8) ** 2 * square

    rows, cols = {}, {}
    for x, z in code.items():
        w = apply(z)
        assert dot(w, z) == (1 if x in yes else -1)
        if x in yes:
            a = [u - shift * v for u, v in zip(z, w)]
            assert dot(a, a) <= square
            rows[x] = factors(a, h, e, True)
        else:
            b = [(u + (shift * v + shift**2 * t) / (1 - shift**2)) / n
                 for u, v, t in zip(z, w, apply(w))]
            assert [n * (u - shift * v) for u, v in zip(b, apply(b))] == z
            assert n * dot(b, b) <= 1 - e
            cols[x] = factors(b, h, e, False)

    for x in yes:
        for y in no:
            collision = dot(code[x], code[y]) / n
            assert dot(rows[x], cols[y]) == 1 - e / 2 - collision
    size = max(bits(v) for vec in [*rows.values(), *cols.values()] for v in vec)
    print(f"n={n}, mask={mask}, pairs={len(yes)*len(no)}, ratio={e/2},"
          f" width={len(cols[0])}, max bits={size}")


if __name__ == "__main__":
    check(2, 3, True)
    check(3, 1)
    check(3, 3)
    check(4, 3)
