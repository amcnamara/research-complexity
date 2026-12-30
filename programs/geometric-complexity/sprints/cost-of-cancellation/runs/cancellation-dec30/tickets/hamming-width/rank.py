"""Exact rank tests of (18) and of the closest coordinate split in (19).

For repeated labels the nearest block-split subspace can mix coordinates.
We test (18) there directly and use singleton blocks for the checks of
(19). The computations below use integer row operations only.
"""

from itertools import combinations, product
from math import gcd
from random import Random


def rank(rows):
    """Fraction-free elimination. Empty row and column lists are allowed."""
    pivots = {}
    for row in rows:
        w = list(row)
        while any(w):
            i = next(j for j, x in enumerate(w) if x)
            if i not in pivots:
                pivots[i] = w
                break
            v = pivots[i]
            w = [v[i]*a-w[i]*b for a, b in zip(w, v)]
            div = gcd(*w)
            if div > 1:
                w = [a//div for a in w]
    return len(pivots)


def bits(n):
    return list(product((0, 1), repeat=n))


def code_distance(code):
    return min(sum(a[i] != b[i] for i in range(len(a))) for a, b in combinations(code, 2))


def tuples(p):
    return bits(2*p)


def cut_ranks(W, A, B, code):
    """Lists A and B contain indices of labels, not necessarily distinct."""
    out = []
    for j in range(len(code[0])):
        for side in (0, 1):
            out.append(rank([[W[i][k] for k, y in enumerate(B) if code[y][j] != side]
                             for i, x in enumerate(A) if code[x][j] == side]))
    return out


def block_test(W, A, B, code, labels, p, d):
    L = [[W[i][k]*(labels[x][u*p+a]-labels[y][u*p+a])
          for k, y in enumerate(B) for u in range(2)]
         for i, x in enumerate(A) for a in range(p)]
    lhs, rhs = d*rank(L), max(p, 2)*sum(cut_ranks(W, A, B, code))
    assert lhs <= rhs
    return 0 < lhs == rhs


def signed_subspace(E, code, j):
    return [[(-x if code[i][j] else x) for i, x in enumerate(row)] for row in E]


def subspace_test(E, code, d):
    cols = len(code)
    k = rank(E)
    # For a coordinate subspace Z, project onto the coordinates outside
    # Z to obtain dim(E)-dim(E intersect Z).
    dist = min(sum(z)-k+2*rank([[x for x, inside in zip(row, z) if not inside]
                                for row in E]) for z in bits(cols))
    move = sum(2*(rank(E+signed_subspace(E, code, j))-k)
               for j in range(len(code[0])))
    assert 2*d*dist <= move
    return 0 < 2*d*dist == move


def main():
    words = tuples(2)
    # Four systematic bits and three parities. The list of linear
    # functions contains neither the zero function nor all products.
    code = [(a, b, c, d, a ^ b ^ d, a ^ c ^ d, b ^ c ^ d) for a, b, c, d in words]
    sep = code_distance(code)
    assert sep == 3
    A, B = [0, 9, 9], [9, 0, 0, 9]
    tight = 0
    for w in product((0, 1), repeat=12):
        W = [w[i:i+4] for i in range(0, 12, 4)]
        tight += block_test(W, A, B, code, words, 2, sep)
    # The two tuple labels here differ by a full rank matrix, and the
    # codewords differ in precisely sep places.
    assert tight > 0
    rng = Random(20261230)
    for _ in range(400):
        p = rng.choice((1, 2, 3))
        words = tuples(p)
        k = len(words[0])
        c = [a + (sum(a) % 2,) for a in words]
        a, b = (rng.choices(range(2**k), k=rng.randrange(2, 10)) for _ in range(2))
        w = [[rng.randint(-2, 2) for _ in b] for _ in a]
        block_test(w, a, b, c, words, p, 2)
    print(f"4096 binary graph tests with repeated labels, {tight} positive equalities, "
          "400 further rectangular tests")

    codes = [
        [(a, b, a ^ b) for a, b in bits(2)],
        [(a, b, b, b, a ^ b) for a, b in bits(2)],
    ]
    sharp = 0
    for c in codes:
        for e in product((0, 1), repeat=8):
            sharp += subspace_test([e[:4], e[4:]], c, code_distance(c))
    assert sharp > 0
    for _ in range(100):
        # Nonlinear labels and nonsymmetric integer examples.
        c = rng.sample(bits(6), 7)
        e = [[rng.randint(-2, 2) for _ in c] for _ in range(rng.randrange(1, 7))]
        subspace_test(e, c, code_distance(c))
    print(f"512 coordinate split tests, {sharp} positive equalities, "
          "100 further tests with arbitrary seven-block codes")


if __name__ == "__main__":
    main()
