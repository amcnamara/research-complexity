"""Exact controls for the derivative bound and the color split. Standard library only."""

from fractions import Fraction
from itertools import product


def words(n):
    return list(product((-1, 1), repeat=n))


def moves(cube, value, layers):
    """Verify that the chosen moves are permutations covering the boundary."""
    n = len(cube[0])
    active = {i for i, v in enumerate(value) if v}
    def flip(i, j):
        return i ^ (1 << (n-1-j))
    boundary = {flip(i, j) for i in active for j in range(n)} - active
    covered = {i: 0 for i in boundary}
    for layer, weight in layers:
        def move(i):
            return next((flip(i, j) for j in layer if value[i] != value[flip(i, j)]), i)
        permutation = [move(i) for i in range(len(cube))]
        assert all(permutation[j] == i for i, j in enumerate(permutation))
        for i in boundary:
            if permutation[i] in active:
                covered[i] += weight
    assert all(c >= 1 for c in covered.values())
    assert len(boundary) <= sum(w for _, w in layers)*len(active)
    return Fraction(len(active)+len(boundary), len(active)) if active else 0


def layer_check():
    cube = words(4)
    features = [(1, a, b, c, d, a*c, a*d, b*c, b*d) for a, b, c, d in cube]
    best = 0
    for coeff in product((-1, 0, 1), repeat=9):
        v = [sum(a*b for a, b in zip(row, coeff)) for row in features]
        best = max(best, moves(cube, v, [((0, 1), 1), ((2, 3), 1)]))
    assert best == 3
    # A 5-cycle of pair interactions has five independent two-sets,
    # each given weight 1/2. The function is vector valued.
    cube = words(5)
    values = []
    for x in cube:
        a = sum(x[i]*x[(i+1) % 5] for i in range(5))-1
        b = x[0]-x[1]
        values.append((a, b) if a or b else None)
    ratio = moves(cube, values, [((i, (i+2) % 5), Fraction(1, 2)) for i in range(5)])
    print("two layers", 3**9, "maximum ratio", best, "cycle ratio", ratio)


def split_check():
    # Two disjoint blocks, each with two antipodal pairs and three
    # colors. Each atom in the enlarged space has probability 1/6.
    # Word per block is (signed orientation, pair label, color).
    rows = list(product((1, -1), range(6)))
    patterns = list(product(rows, repeat=2))
    def masks(index):
        out = []
        for coeff in product((-1, 0, 1), repeat=6):
            v = [s*coeff[i] for s, i in (pair[index] for pair in patterns)]
            pos = sum(1 << j for j, e in enumerate(v) if e > 0)
            neg = sum(1 << j for j, e in enumerate(v) if e < 0)
            out.append((pos, neg, sum(c != 0 for c in coeff)))
        return out
    left, right = masks(0), masks(1)
    counts = [0, 0, 0]
    smallest = len(patterns)
    for a, b, c in left:
        for d, e, f in right:
            nonzero = ((a | b | d | e) & ~((a & e) | (b & d))).bit_count()
            counts[min(2, c+f)] += 1
            if c+f <= 1:
                assert nonzero*6 == (c+f)*len(patterns)
            else:
                smallest = min(smallest, nonzero)
    assert 4*smallest >= len(patterns)
    # Freeze one color for each block and average. A constant per pair
    # stays constant, even if the coefficients are nonzero on both blocks.
    for c in ((0,1,0,1,-1,0), (1,1,1,-1,-1,-1), (1,0,0,0,0,0)):
        for f in ((1,-1,0,0,0,0), (0,0,0,1,1,1)):
            def values_for_seed(a, b, seed=None):
                def entry(pair, row, i):
                    sign, j = pair
                    return sign*row[j if seed is None else (j//3)*3+seed[i]]
                return [entry(x, a, 0)+entry(y, b, 1) for x, y in patterns]
            original = values_for_seed(c, f)
            total = 0
            for seed in product(range(3), repeat=2):
                values = values_for_seed(c, f, seed)
                total += sum(v != 0 for v in values)
                if c == (1,1,1,-1,-1,-1) and f == (0,0,0,1,1,1):
                    assert values == original
            assert total == 9*sum(v != 0 for v in original)
    print("zero, single and mixed", counts, "least mixed fraction", Fraction(smallest, len(patterns)))


def parameters():
    # The occupancy union bound, in bits, including the choices of T
    # and the choice of at least half the blocks. Arithmetic only.
    for d in (2, 4, 8, 16, 32, 64):
        u, q, r, n = 2**(10*d), 2**(9*d), 2**(6*d), 2**(d-1)
        blocks = u//d
        assert blocks*d == u and blocks*u*n*q <= u**3
        exponent = u*u + blocks + (blocks//2)*(9*d*r-3*d*u)
        assert 4*exponent < -u*u
    print("six occupancy and size checks")


if __name__ == "__main__":
    layer_check()
    split_check()
    parameters()
