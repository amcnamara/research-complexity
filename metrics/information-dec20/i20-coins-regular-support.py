"""Exact finite checks of the refresh bound and the ternary support orbit."""
from fractions import Fraction as F
from itertools import product, permutations


def events():
    # T has masses 3/4 and 1/4. Y resamples a fair bit at rate 1/2.
    # All entries are multiples of 1/16 in one copy. The refresh mass
    # 1/4 permits p=1/8 since (7/8)^2 >= 1-1/4.
    assert F(7, 8)**2 >= F(3, 4)
    t = [F(3, 4), F(1, 4)]
    d = [[F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]]
    y = [sum(t[i]*d[i][j] for i in range(2)) for j in range(2)]
    k = [[(d[i][j]-y[j]/4)*F(4, 3) for j in range(2)] for i in range(2)]
    assert min(map(min, k)) >= 0 and all(sum(r) == 1 for r in k)
    for i, j in product(range(2), repeat=2):
        assert sum(((F(3, 4) if h == i else 0)+t[h]/4)*k[h][j]
                   for h in range(2)) == d[i][j]

    words = list(product(range(2), repeat=3))
    rows = []
    for a in words:
        row = []
        for b in words:
            weight = 1
            for i, j in zip(a, b):
                weight *= int(16*t[i]*d[i][j])
            row.append(weight)
        rows.append(row)
    subsets = [[i for i in range(8) if mask >> i & 1] for mask in range(256)]
    total = sum(map(sum, rows))
    assert total == 16**3
    for a in subsets:
        sums = [sum(rows[i][j] for i in a) for j in range(8)]
        for b in subsets:
            joint = sum(sums[j] for j in b)
            bm = sum(rows[i][j] for i in range(8) for j in b)
            assert joint*total**15 >= (sum(sums)*bm)**8
    return len(subsets)**2


def orbit():
    letters = range(3)
    rectangles = 0
    for l, r in product(range(1, 8), repeat=2):
        if l & r:
            continue
        left = [x for x in letters if l >> x & 1]
        right = [z for z in letters if r >> z & 1]
        size = len(left)*len(right)
        assert size <= 2
        weight = [[0]*3 for _ in letters]
        for g in permutations(letters):
            for x in left:
                for z in right:
                    weight[g[x]][g[z]] += F(1, 6*size)
        for x, z in product(letters, repeat=2):
            assert weight[x][z] == F(x != z, 6)
        rectangles += 1
    return rectangles


if __name__ == "__main__":
    print("Refresh event pairs:", events())
    print("Ternary rectangles:", orbit())
