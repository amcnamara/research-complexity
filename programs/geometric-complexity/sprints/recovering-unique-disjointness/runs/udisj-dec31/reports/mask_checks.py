"""Finite arithmetic checks for the orientation and selection argument."""
from fractions import Fraction
from itertools import combinations, product
from random import Random


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def matvec(A, v):
    return [dot(row, v) for row in A]


def identity(d):
    return [[Fraction(i == j) for i in range(d)] for j in range(d)]


def inverse(A):
    rows = [a + b for a, b in zip(A, identity(len(A)), strict=True)]
    for j, row in enumerate(rows):
        assert row[j] > 0
        row[:] = [x / row[j] for x in row]
        for i, other in enumerate(rows):
            if i != j:
                other[:] = [x - other[j] * y for x, y in zip(other, row, strict=True)]
    return [row[len(A):] for row in rows]


def trace(A):
    return sum(row[i] for i, row in enumerate(A))


def add(X, Y, c):
    return [[x + c * y for x, y in zip(row, line, strict=True)]
            for row, line in zip(X, Y, strict=True)]


def frame(d, m, rng):
    # Start with d standard axes among 16m columns and apply rational rotations.
    count = 16 * m
    rows = [row + [Fraction(0)] * (count - d) for row in identity(d)]
    for _ in range(3 * count):
        a, b = rng.sample(range(count), 2)
        for row in rows:
            x, y = row[a], row[b]
            row[a], row[b] = (3*x+4*y)/5, (3*y-4*x)/5
    assert [[dot(x, y) for x in rows] for y in rows] == identity(d)
    return list(zip(*rows))


def barrier(d, m, rng):
    unused = frame(d, m, rng)
    A = [[Fraction(0)] * d for _ in range(d)]
    eye = identity(d)
    t = Fraction(1, 4)
    for step in range(m):
        before = trace(inverse(add(A, eye, t)))
        t += Fraction(1, 4*m)
        W = inverse(add(A, eye, t))
        delta = before - trace(W)
        assert delta > 0
        u = [dot(b, matvec(W, b)) for b in unused]
        v = [dot(matvec(W, b), matvec(W, b)) for b in unused]
        assert sum(u) <= 4*m and sum(v) <= delta*4*m
        good = [j for j in range(len(u)) if u[j] + v[j] / delta < 1]
        j = max(good, key=lambda i: u[i])
        b = unused.pop(j)
        A = add(A, [[x*y for y in b] for x in b], -1)
        after = trace(inverse(add(A, eye, t)))
        assert after == trace(W) + v[j] / (1 - u[j]) <= before <= 4*m
        # A is minus the selected sum. Positive pivots certify the barrier.
        assert step + len(unused) == 16*m - 1


def aggregate(k, rng):
    primary = list(combinations(range(k), 2))
    m = k + len(primary)
    edges = list(combinations(range(m), 2))
    p = []
    for word in product((0, 1), repeat=k):
        full = word + tuple(word[i] * word[j] for i, j in primary)
        p.append(tuple(1 - 2*x for x in full))
    C = [[rng.randrange(-5, 6) for _ in edges] for _ in range(m)]
    # Tabulate all evaluations, then combine with the shared sign changes.
    table = {}
    for spins in product((-1, 1), repeat=m):
        table[spins] = matvec(C, [spins[i]*spins[j] for i, j in edges])
    h = 2 * (k+1)
    total = [0]*m
    for eta in table:
        outputs = [table[tuple(x*y for x, y in zip(eta, word, strict=True))] for word in p]
        for i, vals in enumerate(zip(*outputs)):
            total[i] += max(x*x for x in vals)
        # Check the sign convention and the incidence correction.
        q = [x*y for x, y in zip(eta, p[-1], strict=True)]
        d = [a-b for a, b in zip(q, eta, strict=True)]
        dif = [q[i]*q[j] - eta[i]*eta[j] - d[i]-d[j] for i, j in edges]
        adjustment = matvec(C, dif)
        for i, row in enumerate(C):
            assert adjustment[i] == outputs[-1][i] - outputs[0][i] - sum(
                a*(d[j]+d[l]) for a, (j, l) in zip(row, edges, strict=True))
    for i, row in enumerate(C):
        B1 = sum(a*a for a, e in zip(row, edges, strict=True) if i in e)
        B2 = dot(row, row)-B1
        assert total[i] <= len(table)*4*(h*B1 + h*h*B2)
    return len(table)*len(p)


if __name__ == "__main__":
    rng = Random(231)
    steps = 0
    for m in range(1, 8):
        for d in range(1, m+1):
            barrier(d, m, rng)
            steps += m
    cases = sum(aggregate(k, rng) for k in (2, 3, 4))
    print(steps, "inverse updates,", cases, "orientation and word cases")
