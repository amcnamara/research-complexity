"""Small exact tests for joint residual dimensions. Python 3.10+, no dependencies."""

from itertools import combinations, permutations, product
from math import gcd, isqrt
from fractions import Fraction


def rank(rows):
    """Integer elimination with primitive rows. All ranks are over the reals."""
    pivots = {}
    for row in rows:
        row = list(row)
        for i in range(len(row)):
            c = row[i]
            if not c:
                continue
            if i not in pivots:
                pivots[i] = row
                break
            u = pivots[i]
            row = [a*u[i] - b*c for a, b in zip(row, u, strict=True)]
            scale = gcd(*row)
            if scale > 1:
                row = [a // scale for a in row]
    return len(pivots)


def cube(n):
    return list(product((0, 1), repeat=n))


def rank_contraction():
    # Exhaust 2x2 affine pencils on two bits with coefficients -1,0,1.
    # A nonzero determinant can vanish at every binary choice.
    full = vanish = tight = 0
    affine = list(product((-1, 0, 1), repeat=3))
    for coeff in product(affine, repeat=4):
        def matrix(x, y):
            a, b, c, d = (i + j*x + k*y for i, j, k in coeff)
            return [(a, b), (c, d)]
        # Interpolation in each variable of degree <=2.
        if not any(rank(matrix(x, y)) == 2 for x, y in product(range(3), repeat=2)):
            continue
        ranks = [rank(matrix(x, y)) for x, y in cube(2)]
        assert sum(ranks) >= 4
        full += 1
        vanish += max(ranks) < 2
        tight += sum(ranks) == 4
    assert tight and vanish
    print("Affine pencils of full symbolic rank, Boolean vanishing, sharp:", full, vanish, tight)

    # Concrete (5) at m=3, R=2, after an invertible mixing of all nine entries.
    # Select the six coordinates of the first two rows at the unit witness.
    m = 3
    M = [[int(a == b) + (a+1)*(b+2) for b in range(m*m)] for a in range(m*m)]
    assert rank(M) == m*m

    def contracted(x, xp, y, yp):
        return [[sum(row[3*i+j]*(u[i]-v[i]) for i in range(m))
                 for u, v in ((x, xp), (y, yp)) for j in range(m)] for row in M[:6]]
    zero = (0, 0, 0)
    assert rank(contracted((1, 0, 0), zero, (0, 1, 0), zero)) == 6
    ranks = [rank(contracted(*words)) for words in product(cube(3), repeat=4)]
    assert sum(ranks) >= 3*len(ranks)
    print("Rank of selected contraction, mean over 4096 draws:", Fraction(sum(ranks), len(ranks)))


def differences():
    # In two bits on each side, use a section with a distinct unit slot per pair.
    bank = cube(2)
    n = len(bank)
    pairs = list(product(range(n), repeat=2))
    z = {(x, y): tuple(int((x, y) == w) for w in pairs) for x, y in pairs}

    def residual(x, y, flip):
        col = (lambda a, b: z[b, a]) if flip else (lambda a, b: z[a, b])
        return [a-b-bank[y][0]*(c-b)-bank[y][1]*(d-b)
                for a, b, c, d in zip(col(x, y), col(x, 0), col(x, 2), col(x, 1))]

    spaces = [[residual(x, y, flip) for x, y in pairs] for flip in range(2)]
    assert [rank(rows) for rows in spaces] == [4, 4]
    both = spaces[0] + spaces[1]
    assert rank(both) == 7
    # Residuals kill every mixed coordinate in all eight tests.
    for side, q in product(range(2), bank):
        for a, b in product(range(2), repeat=2):
            target = [(bank[x][a] - (0 if side else q[a])) *
                      (bank[y][b] - (q[b] if side else 0)) for x, y in pairs]
            assert all(sum(c*d for c, d in zip(r, target)) == 0 for r in both)

    def delta(x, xp, y, yp):
        return [a-b-c+d for a, b, c, d in zip(z[x, y], z[xp, y], z[x, yp], z[xp, yp])]
    # Shorten by removing the component at (0,0) via a linear right inverse.
    pivot = next(row for row in both if row[0] == 1)
    shorten = lambda row: [c-row[0]*d for c, d in zip(row, pivot)]
    short = [shorten(row) for row in both]
    assert rank(short) == 6
    units = [2, 1]
    mixed = [delta(a, 0, b, 0) for a, b in product(units, repeat=2)]
    bad = [0, 0]
    for x, xp, y, yp in product(range(n), repeat=4):
        coeff = [(bank[x][a]-bank[xp][a])*(bank[y][b]-bank[yp][b])
                 for a, b in product(range(2), repeat=2)]
        err = [t-sum(c*u for c, u in zip(coeff, row))
               for t, row in zip(delta(x, xp, y, yp), zip(*mixed))]
        assert rank(short + [shorten(err)]) == 6
        for i in range(2):
            bad[i] += rank(spaces[i] + [err]) > 4
    assert min(bad) > 0
    print("All 256 differences valid modulo both banks, failures separately:", bad)


def orders():
    # Three labels, one shared plane of dimension two. Split with distinct ratios.
    e = [(1, 0), (0, 1)]
    for order in permutations((1, 2, 3)):
        plain, split = [], []
        before, after = [], []
        for t in order:
            plain.extend(e)
            split.extend((a, b, t*a, t*b) for a, b in e)
            before.append(rank(plain))
            after.append(rank(split))
        assert before == [2, 2, 2] and after == [2, 4, 4]
    print("All six orders before and after splitting: 2,2,2 vs 2,4,4")


def lines():
    # An incidence count for the actual scale m=q^2, d=q^4.
    # Work with unique line names. Repeating rows h times gives d pivots.
    checked = 0
    for q in (3, 5, 7, 11):
        points = list(product(range(q), repeat=2))
        masks = [{(q, x)} | {(a, (y-a*x) % q) for a in range(q)} for x, y in points]
        assert len(set.union(*masks)) == q*(q+1)
        assert all(len(a & b) == 1 for a, b in combinations(masks, 2))
        assert all(sum(i in mask for mask in masks) == q for i in set.union(*masks))
        d = q**4
        assert (q+1 - (q//2 - 1)) * (2*d//q) >= d
        if q == 11:
            continue
        for size in range(1, q//2 + 1):
            for group in combinations(masks, size):
                # Covers every partition of this group into hit and unhit points.
                for i, mask in enumerate(group):
                    other = set().union(*(group[:i]+group[i+1:]))
                    assert len(mask - other) * (2*d//q) >= d
                checked += 1
    # Test the Vandermonde step with rational sites t=i/7, clearing row denominators.
    for rows in combinations(range(1, 7), 4):
        assert rank([[t**j * 7**(3-j) for j in range(4)] for t in rows]) == 4
    print("Line subsets with private incidences, plus 15 Vandermonde tests:", checked)


def cuts():
    # Rank under one-sided evaluation. A full strip forces a change of side.
    for transpose in (False, True):
        mats = [[int((a, b) == ((i, 0) if transpose else (0, i)))
                 for a, b in product(range(9), repeat=2)] for i in range(9)]
        left, right = [rank([[v[9*a+b] for a in range(9) for b in range(9)
                             if (b if side else a) < 3] for v in mats])
                       for side in (False, True)]
        assert sorted([left, right]) == [3, 9]

    # Check every nonempty subset of the 3-by-3 matrix units in two bases.
    tested = 0
    for mix in (0, 1):
        rows = [[int(i == j) + mix*(i+2)*(j+1) for j in range(9)] for i in range(9)]
        for k in range(1, 10):
            R = 1 + isqrt(k-1)
            for group in combinations(rows, k):
                best = max(rank([[v[i] for i in range(9)
                                  if (i//3 if side else i%3) in indices] for v in group])
                           for side in (0, 1) for indices in combinations(range(3), R))
                assert 2*best >= k
                tested += 1
    print("Two full strips need opposite orientations, subspace checks:", tested)

    # V has duplicated columns. K consists of two disjoint differences
    # and one linking relation. For every cut compare the two partial ranks
    # and compute the quotient dimension from the two projections.
    V = [[1, 1, 0, 0, 1, 0], [0, 0, 1, 1, 1, 0]]
    K = [[1, -1, 0, 0, 0, 0], [0, 0, 1, -1, 0, 0], [1, 0, 1, 0, -1, 0]]
    assert rank(K) == 3
    for mask in cube(6):
        def side(bit):
            proj = [[a for a, b in zip(row, mask) if b == bit] for row in K]
            partial = [[sum(a*v for a, v, b in zip(row, w, mask) if b == bit)
                        for w in V] for row in K]
            return rank(proj), partial
        l, A = side(0)
        r, B = side(1)
        assert A == [[-a for a in row] for row in B]
        assert rank(A) <= l + r - rank(K)
    print("64 cut quotient and partial cancellation checks")


def diagonal():
    # Exact moment test in (24), including the random-cut argument.
    tight = 0
    for entries in cube(9):
        total = Fraction(0)
        for bits in cube(3):
            mat = [[entries[3*i+j]+(bits[i] if i == j else 0)
                    for j in range(3)] for i in range(3)]
            total += Fraction(1, 2**rank(mat))
        moment = total / 8
        assert moment <= Fraction(3, 4)**3
        tight += moment == Fraction(3, 4)**3
    assert tight
    print("512 diagonal experiments, tight moment:", tight)


if __name__ == "__main__":
    rank_contraction()
    differences()
    orders()
    lines()
    cuts()
    diagonal()
