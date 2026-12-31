"""Exact check of the local rank formula on overlapping lists, outside asymptotic regime."""

from itertools import combinations
from random import Random


def rank(rows):
    # Integer elimination with no division.
    basis = {}
    for row in rows:
        for j in range(len(row)):
            a = row[j]
            if not a:
                continue
            if j not in basis:
                basis[j] = row
                break
            pivot = basis[j]
            row = [pivot[j]*x - a*y for x, y in zip(row, pivot)]
    return len(basis)


def subsets(n):
    return [frozenset(s) for k in range(n+1) for s in combinations(range(n), k)]


def output(a, b):
    return [(a, 0, b, 0), (0, a, 0, b)]


def test():
    rng = Random(42)
    lists = [{0, 1, 2}, {2, 3, 4}]
    targets = [output(1, 0), output(0, 1)]

    def vector():
        return [rng.randrange(-10000, 10001) for _ in range(4)]

    shared = vector()

    def mixed(pair):
        a, b, c, _ = vector()
        return [a*x+b*y+c*z for x, y, z in zip(*pair, shared)]

    cells = [mixed(targets[0]), mixed(targets[0]), shared,
             mixed(targets[1]), mixed(targets[1]), vector(), vector(), vector()]
    spaces = [[], *targets, output(1, 1), output(1, 2), targets[0]+targets[1]]
    checks = 0
    for space in spaces:
        for sample in subsets(8):
            predicted = min([4] + [
                len(sample.union(*(lists[i] for i in group))) - 2*len(group) +
                rank(space + [w for i in group for w in targets[i]])
                for group in subsets(2)])
            actual = rank(space + [cells[i] for i in sample])
            assert predicted == actual, (space, sample, actual, predicted)
            checks += 1
    print("ranks verified:", checks)


if __name__ == "__main__":
    test()
