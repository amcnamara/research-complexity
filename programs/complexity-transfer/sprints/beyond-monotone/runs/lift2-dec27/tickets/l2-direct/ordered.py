"""Lexicographic minimization of a single labelled link cell."""
from fractions import Fraction
from itertools import permutations, product


def cells(n):
    # Positive labels for leaves, negative for trivalent interiors.
    # Remove the last leaf and suppress its neighbor for the inverse.
    if n == 3:
        yield ((1, -1), (2, -1), (3, -1))
        return
    for tree in cells(n-1):
        for j, (u, v) in enumerate(tree):
            t = 2-n
            yield tree[:j]+tree[j+1:]+((u, t), (t, v), (n, t))


def minimum(p):
    # All left leaf labels precede all interior labels. For a fixed
    # unlabelled shape, minimize the left adjacency prefix by first use.
    # Enumerate EVERY remaining permutation. No pairing assumption.
    winner = None
    count = checked = 0
    for tree in cells(2*p):
        count += 1
        first = [next(u+v-i for u, v in tree if i in (u, v)) for i in range(1, p+1)]
        initial = list(dict.fromkeys(first))
        interior = set(range(2-2*p, 0))
        for rest in permutations(interior - set(initial)):
            checked += 1
            order = list(range(1, p+1))+initial+list(rest)+list(range(p+1, 2*p+1))
            ids = {u: j for j, u in enumerate(order)}
            neighbors = [[] for u in order]
            for u, v in tree:
                a, b = ids[u], ids[v]
                neighbors[a].append(b)
                neighbors[b].append(a)
            key = tuple(tuple(sorted(l)) for l in neighbors)
            if winner is None or key < winner:
                winner = key
    assert count == {2: 3, 4: 10395}[p]
    assert [winner[j][0] for j in range(p)] == [p+j//2 for j in range(p)]
    blocks = range(2*p-1)
    assert sum(v not in blocks for u in blocks for v in winner[u]) == 1
    # Interleaving the two leaf sets would make even the first pair
    # siblings on opposite sides. No edge can separate the two sets.
    left = set(range(0, p, 2)) | set(range(3*p-2, 4*p-2, 2))
    right = set(range(1, p, 2)) | set(range(3*p-1, 4*p-2, 2))
    assert len(left) == len(right) == p and 0 in left and 1 in right
    assert winner[0] == winner[1]
    print("leaves per side", p, "shapes", count, "labellings after prefix", checked)


def runs():
    tests = 0
    for labels in product(range(2), repeat=7):
        runs0 = 1 + sum(a != b for a, b in zip(labels, labels[1:]))
        for i in range(7):
            for j in range(i+1, 8):
                after = labels[:i]+(2,)*(j-i)+labels[j:]
                assert 1 + sum(a != b for a, b in zip(after, after[1:])) <= runs0 + 2
                tests += 1
    d, q = 2**40, 2**32784
    j = 1000*d
    assert d*q+2*(j+3)*(1+d*q) <= 101*d*40*d*q
    beta = Fraction(801, 10**6)
    assert 101*Fraction(d, q*q) + Fraction(4*(d+6), 5*(j+1)) + Fraction(40, 10**9) < beta
    assert 2**16 * beta < 64 and 2**17 * beta < 112
    assert Fraction(3, 4) * 2**17 * beta < 80
    print("interval changes", tests, "incidence bound and three rounding checks passed")


if __name__ == "__main__":
    minimum(2)
    minimum(4)
    runs()
