"""The three completions from limits.md on fixed dyadic moment data."""
from fractions import Fraction as F
from itertools import combinations


# Four formal bits at weight 3/2. These are 128 times the monomial
# moments, indexed by degree. All are dyadic even before clearing.
nums = [128, 48, 8, -2, 3]
bits = range(4)


def verify_squares():
    # Exact rank-one subtraction on one specified 11 by 11 matrix.
    sets = [set(c) for j in range(3) for c in combinations(bits, j)]
    block = [[F(nums[len(a | b)]) for a in sets] for b in sets]
    pivots = []
    for i in range(11):
        pivot = block[i][i]
        assert pivot >= 0
        if pivot == 0:
            assert not any(block[i])
            continue
        pivots.append(pivot)
        row = block[i]
        block = [[w - x*y/pivot for w, x in zip(line, row)]
                 for line, y in zip(block, row)]
    assert not any(map(any, block))
    assert nums[0] - 4*nums[1] + 6*nums[2] == -16
    return pivots


def projection(u, extra, cap):
    # Entries are integers in units of 1/M. Constant indicators are
    # True and False, variable indicators are (bit, negated) pairs.
    r, k = 16, 48
    mandatory = set(range(k-u, k))
    optional = set(range(38))
    # For u<=1 choose b=r-4-extra so e=extra.
    if u <= 1:
        optional = set(range(k-u-(r-4-extra)))
    assert not optional & mandatory
    assert 4+extra <= cap
    test = [(i, neg) for i in bits for neg in [False, True]] + [True]*extra
    test += [False]*(k-len(test))
    completed = test.copy()
    compensation = set()
    if u <= 1:
        fillers = set(range(k)) - (mandatory | optional)
        assert len(fillers) == r-4-extra
    else:
        assert extra == 0
        fillers = set(range(8, 8+r-4))
        compensation = fillers | set(sorted(mandatory)[:2]) | {21, 22}
        assert len(compensation) == r
    for i in fillers:
        completed[i] = True

    def single(a):
        return (128 if a else 0) if isinstance(a, bool) else (80 if a[1] else 48)

    def pair(a, b):
        if isinstance(a, bool):
            return single(b) if a else 0
        if isinstance(b, bool):
            return single(a) if b else 0
        if a[0] == b[0]:
            return single(a) if a[1] == b[1] else 0
        return [8, 48-8, 128-2*48+8][int(a[1])+int(b[1])]

    y = [[0 if i == j else pair(a, b) + 128*(i in compensation and j in compensation)
          for j, b in enumerate(completed)] for i, a in enumerate(completed)]
    assert all(0 <= w <= 256 for row in y for w in row)
    p = [F(sum(row), r-1) for row in y]
    mass = sum(p) / r
    assert mass == 128*(1 + bool(compensation))

    def loss(w):
        return mass - sum(p[i] for i in w) + sum(y[i][j] for i, j in combinations(w, 2))

    assert loss(mandatory) == 128
    assert sum(map(single, test)) == (4+extra)*128
    for i in optional:
        assert single(test[i]) >= p[i] - sum(y[i][j] for j in mandatory)
    for i, j in combinations(optional, 2):
        assert pair(test[i], test[j]) <= y[i][j]
    value = loss(mandatory | {0, 2, 4, 6})
    assert value == -16
    return int(value)


if __name__ == "__main__":
    print("positive pivots", verify_squares())
    print("forbidden losses", [projection(*case) for case in
          [(0, 0, 4), (1, 0, 4), (0, 2, 6), (1, 2, 6), (2, 0, 4), (3, 0, 4)]])
