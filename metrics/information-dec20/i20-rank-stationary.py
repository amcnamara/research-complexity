"""Integer checks of the stationary 36-letter instrument, scaled by 4096."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod
from random import Random

I = range(4)
D = range(3)
BITS = tuple(product((0, 1), repeat=3))
SCALE = 4096


def mat(f):
    return [[f(i, j) for j in I] for i in I]


def tr(x):
    return sum(x[i][i] for i in I)


def transpose(x):
    return mat(lambda i, j: x[j][i])


def mul(x, y):
    return mat(lambda i, j: sum(x[i][k]*y[k][j] for k in I))


def prepare(q):
    return mat(lambda i, j: q if i == j == 3 else 0)


def digit(b, a):
    return mat(lambda i, j: (2 if (i < 3) == a else 1) if i == j
               else (b[i] if a else -b[i]) if j == 3 else 0)


def middle(x):
    def entry(i, j):
        if max(i, j) == 3:
            return 0
        k = (i-1) % 3
        return x[i][i]+x[k][k] if i == j else -x[i][j]
    return mat(entry)


def congruence(m):
    return lambda x: mul(mul(m, x), transpose(m))


ops = {"reset": lambda x: prepare(tr(x)), "center": middle,
       "test": lambda x: prepare(x[3][3])}
for b, a in product(BITS, (True, False)):
    matrix = digit(b, a)
    assert sum(v*v for row in matrix for v in row) <= 16
    ops[a, b, False] = congruence(matrix)
    ops[a, b, True] = congruence(transpose(matrix))


def total(x):
    return mat(lambda i, j: (SCALE//4)*tr(x) if i == j else 0)


def residual(x):
    images = [op(x) for op in ops.values()]
    target = total(x)
    return mat(lambda i, j: target[i][j] - sum(y[i][j] for y in images))


letters = {**ops, "rest": residual}


def run(x, word):
    for symbol in word:
        x = letters[symbol](x)
    return x


def psd(x):
    assert transpose(x) == x
    for k in I:
        for s in combinations(I, k+1):
            det = 0
            for p in permutations(s):
                sign = (-1)**sum(i > j for i, j in combinations(p, 2))
                det += sign*prod(x[i][j] for i, j in zip(s, p, strict=True))
            assert det >= 0


def instrument():
    assert len(letters) == 36 and 32*16 + 4 < SCALE//4
    for v in product((-1, 0, 1), repeat=4):
        state = mat(lambda i, j: v[i]*v[j])
        images = [op(state) for op in letters.values()]
        for y in images:
            psd(y)
        assert mat(lambda i, j: sum(y[i][j] for y in images)) == total(state)
    print("2916 positive images, 81 normalizations")


def digits(v, m, a):
    order = reversed(range(m)) if a else range(m)
    return [(a, tuple((i >> k) & 1 for i in v), False) for k in order]


def witness(state, x, a, b, z, m):
    left = digits(x, m, True) + digits(a, m, False)
    right = digits(z, m, True) + digits(b, m, False)
    word = ["reset", *left, "center", *((p, q, True) for p, q, _ in reversed(right)), "test"]
    assert len(word) == 4*m+3
    u = [x[i]-a[i] for i in D]
    v = [z[i]-b[i] for i in D]
    f = (sum((u[i]**2+u[i-1]**2)*v[i]**2 for i in D)
         - 2*sum(u[i]*u[j]*v[i]*v[j] for i, j in combinations(D, 2)))
    assert tr(run(state, word)) == tr(state)*f


def hankel():
    points = [v for v in product(range(3), repeat=3) if sum(v) <= 2]
    rows = []
    for v in points:
        left = run(prepare(1), digits(v, 2, True))
        row = []
        for w in points:
            right = [(p, q, True) for p, q, _ in reversed(digits(w, 2, True))]
            val = tr(run(left, [*right, "test"]))
            assert val == (1+sum(v[i]*w[i] for i in D))**2
            row.append(Fraction(val))
        rows.append(row)
    assert len(rows) == 10
    for k, row in enumerate(rows):
        assert row[k] > 0
        for j in range(k+1, 10):
            q = rows[j][k] / row[k]
            rows[j] = [x-q*y for x, y in zip(rows[j], row, strict=True)]
    print("Hankel principal Gram test, rank 10")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    instrument()
    hankel()
    initial = mat(lambda i, j: int(i == j))
    assert total(initial) == mat(lambda i, j: SCALE*initial[i][j])
    for args in product(BITS, repeat=4):
        witness(initial, *args, 1)
    rng = Random(20261220)
    for _ in range(256):
        m = rng.randrange(2, 10)
        state = run(initial, rng.choices(list(letters), k=4))
        points = [tuple(rng.randrange(2**m) for _ in D) for _ in I]
        witness(state, *points, m)
    print("4096 one-digit words and 256 longer words after arbitrary histories")
