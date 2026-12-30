"""Check the one-bit flag readings and substitution on a small fixed graph."""
from fractions import Fraction
from itertools import combinations, product

from modes import rank


def flags():
    # Four possibly overlapping choices in each disjoint bank.
    side = [{0, 1, 2}, {3, 4, 5}, {0, 3, 6}, {1, 4, 7}]
    opposite = [{i+8 for i in a} for a in side]
    data = list(combinations(range(16), 2))
    rows = [[int(i in a | b and j in a | b) for i, j in data]
            for a, b in product(side, opposite)]
    assert rank(rows) == 16
    # At each label the unique valid x is d*y.
    for d, y in product(range(2), repeat=2):
        penalties = [x-2*x*y+d*y+2*(1-d)*x for x in range(2)]
        assert min(penalties) == 0 and penalties.count(0) == 1
        assert penalties.index(0) == d*y
    return len(rows)


def eliminated():
    # Gaps d_i = e_i + sum_j B_ij sigma_j d_j. Two active opposite
    # routes cancel, one route goes through an earlier selected label.
    B = [[], [1], [1, 0], [0, 1, -1], [0, 1, 0, 1], [0, 0, 0, 1, 1]]
    selected = {4, 5}
    count = 0
    for signs in product(range(2), repeat=len(B)):
        D = []
        for i, row in enumerate(B):
            D.append([int(i == k) + sum(b * signs[j] * D[j][k]
                                         for j, b in enumerate(row))
                      for k in range(len(B))])
        for i in selected:
            v = [int(k == i) + (B[i][k]*signs[k] if k < i else 0)
                 for k in range(len(B))]
            for h in reversed(range(i)):
                if h not in selected:
                    for k, b in enumerate(B[h]):
                        v[k] += v[h]*b*signs[k]
            lhs = [D[i][k] - sum(v[h]*D[h][k] for h in selected if h < i)
                   for k in range(len(B))]
            rhs = [0 if k in selected and k < i else x for k, x in enumerate(v)]
            assert lhs == rhs
            if i == 5 and all(signs):
                assert rhs[0] == 0 and D[5][0] == 1
            count += 1
    return count


def cauchy(m):
    count = 0
    for p in range(1, m+1):
        subsets = list(combinations(range(1, m+1), p))
        for a, b in product(subsets, repeat=2):
            assert rank([[Fraction(1, i+j) for i in a] for j in b]) == p
            count += 1
    return count


if __name__ == "__main__":
    print("reading rank", flags())
    print("substitutions", eliminated())
    print("nonempty square minors", cauchy(6))
