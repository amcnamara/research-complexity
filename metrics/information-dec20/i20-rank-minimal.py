"""Exact controls at sizes two and three. All instrument maps scaled by 1024."""

from itertools import combinations, product
from random import Random

I = range(3)
BITS = tuple(product(range(2), repeat=2))


def mat(f):
    return tuple(tuple(f(i, j) for j in I) for i in I)


def tr(x):
    return sum(x[i][i] for i in I)


def mm(x, y):
    return mat(lambda i, j: sum(x[i][k]*y[k][j] for k in I))


def flip(x):
    return tuple(zip(*x, strict=True))


def congruence(d):
    return lambda x: mm(mm(d, x), flip(d))


def put(q):
    return mat(lambda i, j: q if i == j == 2 else 0)


def center(x):
    return mat(lambda i, j: x[i][i]+x[(i-1)%3][(i-1)%3] if i == j else -x[i][j])


ops = {"r": lambda x: put(tr(x)), "c": center, "t": lambda x: put(x[2][2]),
       "id": lambda x: x}
for p, q in BITS:
    for label, d in (("a", ((2, 0, p), (0, 2, q), (0, 0, 1))),
                     ("b", ((1, 0, -p), (0, 1, -q), (0, 0, 2)))):
        assert sum(e*e for row in d for e in row) <= 11
        ops[label, p, q] = congruence(d)
        ops[label.upper(), p, q] = congruence(flip(d))


def psd(x):
    assert flip(x) == x and min(x[i][i] for i in I) >= 0
    assert all(x[i][i]*x[j][j] >= x[i][j]**2 for i, j in combinations(I, 2))
    a, b, c = x[0]
    _, d, e = x[1]
    f = x[2][2]
    assert a*d*f + 2*b*c*e >= a*e*e + d*c*c + f*b*b


def completion():
    assert len(ops) == 20 and 3*(16*11+5) < 1024
    for v in product(range(-2, 3), repeat=3):
        x = mat(lambda i, j: v[i]*v[j])
        images = [op(x) for op in ops.values()]
        for y in images:
            psd(y)
        # Three times the residual so that all entries remain integers.
        residual = mat(lambda i, j: 1024*tr(x)*int(i == j)
                       - 3*sum(y[i][j] for y in images))
        psd(residual)
        assert tr(residual) + 3*sum(map(tr, images)) == 3*1024*tr(x)
    print("125 inputs, 2625 PSD images incl. trace completion")


def half(x, a, m, k):
    symbols = [("a", (x[0] >> j) & 1, (x[1] >> j) & 1) for j in reversed(range(m))]
    symbols += [("b", (a[0] >> j) & 1, (a[1] >> j) & 1) for j in range(m)]
    return symbols + [("a", 0, 0)]*k + ["id"]*(m-k)


def adj(sym):
    return sym if sym == "id" else (sym[0].upper(), *sym[1:])


def witness(x, a, b, z, m, k):
    left = half(x, a, m, k)
    right = [adj(s) for s in reversed(half(z, b, m, k))]
    word = ["r", *left, "c", *right, "t"]
    assert len(word) == 6*m + 3
    state = mat(lambda i, j: (1+i)*(1+j))
    weight = tr(state)
    for s in word:
        state = ops[s](state)
    # Clear 2^(4(m+k)) in the rescaled kernel on dyadic points.
    u = [(x[i]-a[i]) << k for i in range(2)] + [1 << m]
    v = [(z[i]-b[i]) << k for i in range(2)] + [1 << m]
    target = sum((u[i]**2 + u[i-1]**2)*v[i]**2 for i in I)
    target -= 2*sum(u[i]*u[j]*v[i]*v[j] for i, j in combinations(I, 2))
    assert tr(state) == weight*target
    if x == a and z == b:
        assert target == 1 << (4*m)


def null_pairs():
    # For normalized determinant signs, the two complementary directions
    # have opposite determinant and sum of quadratic values unchanged up to scale.
    def det(x):
        a, b, c, d = x
        return a*d-b*c

    def quad(x):
        a, b, c, d = x
        return (a+2*b-d)**2 + (3*c+b)**2 - 11*det(x)

    grids = list(product(range(-1, 2), repeat=4))
    count = 0
    for x in (v for v in grids if det(v) == 1):
        for y in (v for v in grids if det(v) == -1):
            assert -quad(y) <= quad(x)
            for t in range(-2, 3):
                u = tuple(a+t*b for a, b in zip(x, y, strict=True))
                v = tuple(b-t*a for a, b in zip(x, y, strict=True))
                assert det(u)+det(v) == 0
                assert quad(u)+quad(v) == (1+t*t)*(quad(x)+quad(y))
                count += 1
    print(count, "determinant pair tests")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    null_pairs()
    completion()
    for args in product(BITS, repeat=4):
        for k in range(2):
            witness(*args, 1, k)
    rng = Random(20261220)
    for m in range(2, 8):
        for _ in range(32):
            data = [tuple(rng.randrange(2**m) for _ in range(2)) for _ in range(4)]
            for k in range(m+1):
                witness(*data, m, k)
    print("512 one-digit and 1056 longer scaled words")
