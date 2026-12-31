"""Small exact relay graph with actual register orientations and two decoders."""

from fractions import Fraction as Q
from itertools import combinations, product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def apply(matrix, x):
    return tuple(dot(row, x) for row in matrix)


def plus(x, y):
    return tuple(a+b for a, b in zip(x, y))


def minus(x, y):
    return tuple(a-b for a, b in zip(x, y))


def signed_pair(x):
    positive = tuple(max(v, 0) for v in x)
    negative = tuple(max(-v, 0) for v in x)
    return minus(positive, negative)


def inverse(matrix):
    n = len(matrix)
    rows = [list(map(Q, row)) + [Q(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for i in range(n):
        k = next(k for k in range(i, n) if rows[k][i])
        rows[i], rows[k] = rows[k], rows[i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for k in range(n):
            if k != i:
                rows[k] = [x-rows[k][i]*y for x, y in zip(rows[k], rows[i])]
    return [row[n:] for row in rows]


def banks():
    # Two noise planes, one in each row of the mixed block.
    for b in (0, 1):
        eps = Q(1, 2**16)
        matrix = [[eps*(i == j) + (i == 2*b) + (i == 2*b+1)*(j+1)
                   for j in range(4)] for i in range(4)]
        yield matrix, inverse(matrix)


def relay(W, header, data):
    # Split W by the first x_i U_0 reading, restore through all signed
    # pairs, and count each strict maximum in the actual computation.
    zero = (0,)*4
    reconstructed = total = alternative = zero
    strict, active = 0, []
    for i, (v, inv) in enumerate(data):
        t = max((1-2*i)*header, 0)
        strict += header != 0
        hi, lo = tuple(x+t for x in W), tuple(x-t for x in W)
        strict += sum(x != 0 for x in hi+lo)
        if i == 0:
            alternative = tuple(Q(x+y)/2 for x, y in zip(hi, lo))
        part = tuple(max(x, 0)-max(y, 0)-t for x, y in zip(hi, lo))
        total = plus(total, part)
        coords = apply(inv, part)
        active.append(sum(x != 0 for x in coords))
        strict += 2*active[-1]
        reconstructed = plus(reconstructed, apply(v, signed_pair(coords)))
    rest = minus(W, total)
    strict += 2*sum(x != 0 for x in rest)
    assert alternative == W == plus(reconstructed, signed_pair(rest))
    return strict, active


def trace_on_other_row(vectors, b):
    # Trace of the group projector on the orthogonal complement of the
    # leading noise plane. The inverse Gram calculation is rational.
    gram = [[dot(x, y) for x in vectors] for y in vectors]
    inv = inverse(gram)
    tails = [v[2*(1-b):2*(1-b)+2] for v in vectors]
    return sum(inv[i][j]*dot(x, y) for i, x in enumerate(tails) for j, y in enumerate(tails))


def run():
    data = list(banks())
    tests = 0
    for w in product((-3, -1, 0, 1, 3), repeat=4):
        for header in (-2, 0, 2):
            relay(w, header, data)
            tests += 1
    patches = 0
    for a in product((-1, 1), repeat=2):
        for z in product((Q(-1, 8), Q(1, 4)), (Q(-1, 32), Q(1, 16))):
            w = tuple(x*y for x in a for y in z)
            strict, active = relay(w, 2*a[0], data)
            assert strict == 26 and active == ([4, 0] if a[0] > 0 else [0, 4])
            patches += 1
    worst = Q(0)
    for b, (v, _) in enumerate(data):
        for k in (1, 2):
            for group in combinations(list(zip(*v)), k):
                worst = max(worst, trace_on_other_row(group, b))
    # At most four groups with nonzero decoded columns at the first
    # decoder. The second decoder supplies two copies of each axis.
    assert 4*worst < Q(1, 2**16)
    print(tests, "price tests", patches, "strict patches", "26 of 42 gates strict",
          "compression trace below 2^-16")


if __name__ == "__main__":
    run()
