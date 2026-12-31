"""A finite exact check of whole consumer sets under one common choice."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod


def det(a):
    """Expansion by the first row, used only up to size seven."""
    if not a:
        return Q(1)
    return sum((-1) ** j * v * det([r[:j] + r[j + 1:] for r in a[1:]])
               for j, v in enumerate(a[0]) if v)


def check(rows, users):
    # Mutually orthogonal rows describe the functions modulo the retained core.
    n = len(rows[0])
    labels = frozenset(range(n))
    assert all(sum(a*b for a, b in zip(x, y)) == 0 for x, y in combinations(rows, 2))
    gram = [sum(v*v for v in x) for x in rows]
    kernel = [[(i == j) - sum(Q(x[i] * x[j], g) for x, g in zip(rows, gram))
               for j in range(n)] for i in range(n)]

    def minor(s):
        return det([[kernel[i][j] for j in sorted(s)] for i in sorted(s)])

    law = {}
    for keep in combinations(range(n), len(rows)):
        volume = det([[x[i] for i in keep] for x in rows])
        drop = labels.difference(keep)
        probability = Q(volume ** 2, prod(gram))
        assert probability == minor(drop)
        if probability:
            law[drop] = probability
    assert sum(law.values()) == 1
    for size in range(n + 1):
        for group in combinations(labels, size):
            assert minor(group) == sum(p for drop, p in law.items() if set(group) <= drop)
    saves = {drop: sum(s <= drop for s in users) for drop in law}
    mean = sum(law[d] * saves[d] for d in law)
    assert mean == sum(minor(s) for s in users)
    print("subsets, supported choices, mean saved, best saved:",
          2 ** n, len(law), mean, max(saves.values()))
    return mean


if __name__ == "__main__":
    # Of five paid gates, a,c,e compute the first hinge and b,d the second.
    # The seven exports are a,b,a+b,c-d,2c,d,e.
    assert check([[1, 0, 1, 1, 2, 0, 1], [0, 1, 1, -1, 0, 1, 0]],
                 [{0, 2}, {1, 2}, {3, 4}, {3, 5}, {6}]) > 0
    # One shared hinge with seven freely rescaled copies, none removable in cost.
    assert check([list(range(1, 8))], [set(range(7))]) == 0
    # Four disjoint copies of one scalar, all but one can be dropped.
    assert check([[1] * 4], [{i} for i in range(4)]) == 3
