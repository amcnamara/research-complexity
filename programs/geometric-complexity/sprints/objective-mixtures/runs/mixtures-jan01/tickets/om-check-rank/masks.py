"""Exact row-space checks on all tied quadratic readings in small cubes."""
from fractions import Fraction
from itertools import combinations, product


def add(*terms):
    out = {}
    for factor, row in terms:
        for j, v in row.items():
            out[j] = out.get(j, 0) + factor*v
    return {j: v for j, v in out.items() if v}


def reduce_row(row, pivots):
    while row and (i := max(row)) in pivots:
        row = add((1, row), (-row[i], pivots[i]))
    return row


def insert(row, pivots):
    row = reduce_row(row, pivots)
    if row:
        i = max(row)
        pivots[i] = add((Fraction(1, row[i]), row))


# The coordinates are c, the singles, then the pair coefficients. Label
# zero is virtual and is never inserted in an actual mask.
C = {(0, 0): 1}


def single(i):
    return {(0, i): 1} if i else {}


def pair(i, j):
    if not i or not j:
        return {}
    return {tuple(sorted((i, j))): 1} if i != j else single(i)


def signed(i, j):
    return add((1, C), (-2, single(i)), (-2, single(j)), (4, pair(i, j)))


def mask(*a):
    assert 0 not in a and len(set(a)) == len(a)
    return add((1, C), *((-1, single(i)) for i in a),
               *((1, pair(i, j)) for i, j in combinations(a, 2)))


def test(t, anchor):
    words = tuple(product((0, 1), repeat=t))
    left = {0: (0,)*len(words), 1: (1,)*len(words), 2: (1,)*len(words)}
    opposite = {}
    logical = {}
    for order in [1, 2]:
        for key in combinations(range(t), order):
            i = len(left)
            logical[key] = i
            left[i] = tuple(int(all(w[j] for j in key)) for w in words)
            left[i+1] = tuple(1-v for v in left[i])
            opposite[i], opposite[i+1] = i+1, i
    m = len(left)-1
    assert m == 2+t*(t+1)
    left[m+1], left[m+2] = left[0], left[1]
    left[m+3] = left[m+4] = left[anchor]
    labels = list(left)[1:]
    active = range(1, m+1)
    pivots = {}
    tight = 0
    for size in [1, 2, 3]:
        for a in combinations(labels, size):
            if all(sum(bits) in (1, 2) for bits in zip(*(left[i] for i in a))):
                insert(mask(*a), pivots)
                tight += 1
        if size == 2:
            weak = pivots.copy()

    def equal(a, b, space=pivots):
        return not reduce_row(add((1, a), (-1, b)), space)

    for i, j in combinations(range(t), 2):
        a, b = logical[i,], logical[j,]
        z = logical[i, j]
        assert equal(pair(a, b), single(z))
        assert not equal(pair(a, b), single(z), weak)

    def collapse(i):
        return i if i <= m+2 else anchor

    copies = 0
    for i, j in combinations(left, 2):
        if j > m+2:
            assert equal(signed(i, j), signed(collapse(i), collapse(j)))
            copies += 1

    # For each possible orientation compare actual positive masks directly
    # with the pair extracted from the signed-coordinate expansion.
    def literal(i, sign):
        if i in (1, 2):
            return 1 if sign == 1 else 0
        return i if sign == 1 else opposite[i]

    def payments(u, v):
        if min(u, v) == 0 or opposite.get(u) == v:
            return mask(1), C
        if u == v == 1:
            return C, mask(1)
        if u == 1 or v == 1 or u == v:
            a = max(u, v)
            return mask(opposite[a]), mask(a)
        return mask(1, u, v), add((1, mask(u)), (1, mask(1, u, opposite[v])))

    flips = 0
    for i, j in combinations(active, 2):
        for a, b in product([-1, 1], repeat=2):
            u, v = literal(i, a), literal(j, b)
            yes, no = payments(u, v)
            expected = add((a*b, signed(i, j)), (-1, C), (2, single(u)), (2, single(v)))
            assert equal(add((4, yes)), expected)
            assert equal(add((1, yes), (1, no)), C)
            flips += 1

    # All pivot equations incident to one fixed label, including virtual zero.
    for center in [0, m+1]:
        star = pivots.copy()
        insert(C, star)
        for i in active:
            insert(signed(center, i), star)
        for w in words:
            assert equal(mask(*(logical[i,] for i in range(t) if w[i])), {}, star)
    return tight, copies, flips, 2*len(words)


if __name__ == "__main__":
    cases = [test(t, a) for t in [2, 3] for a in range(t*(t+1)+3)]
    print("layouts, tight tests, collapsed pairs, oriented pairs, star tests:",
          len(cases), *map(sum, zip(*cases)))
