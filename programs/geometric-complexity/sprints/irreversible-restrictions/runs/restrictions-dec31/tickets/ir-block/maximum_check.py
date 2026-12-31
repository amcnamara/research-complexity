"""Check the tree contrasts, budget equalities, and exact swap threshold.
Small integer identities only. No circuit minima are assumed in these checks.
"""
from itertools import product


def tree(leaves):
    assert leaves >= 3 and leaves % 6 == 3
    # A bottom layer of disjoint groups, then an unbalanced upper tree.
    layer = [(i,) for i in range(leaves)]
    nodes = [tuple(layer[i:i+3]) for i in range(0, leaves, 3)]
    layer = [sum(g, ()) for g in nodes]
    while len(layer) > 1:
        nodes.append(tuple(layer[:3]))
        layer = [sum(nodes[-1], ())]+layer[3:]
    assert len(nodes) == (leaves-1)//2
    return nodes


def contrast_test(leaves):
    nodes = tree(leaves)
    tests = [(v, child, child[0], group[0][0])
             for v, group in enumerate(nodes) for child in group[1:]]
    for i, (_, child, _, _) in enumerate(tests):
        for k, (_, _, head, tail) in enumerate(tests):
            assert int(head in child)-int(tail in child) == int(i == k)
    # Each node can make a tie involving two of its children, with all
    # other node maxima locally affine, including all its proper ancestors.
    for v, group in enumerate(nodes):
        support = sum(group, ())
        for _, _, a, b in (x for x in tests if x[0] == v):
            w = [(-i-1 if i in support else i+1) for i in range(leaves)]
            w[a] = w[b] = 0
            for k, g in enumerate(nodes):
                vals = [w[i] for i in sum(g, ())]
                assert (vals.count(max(vals)) == 2) == (v == k)
    return len(tests)


def budget_test():
    count = 0
    for u, r in product(range(11), range(2, 10)):
        for B in range(1, r):
            p = B*u//(u+r-B)
            T = u+r
            # e <= B follows from the ratio and i+d <= T.
            options = [(i+d+e, i, d, e) for i in range(u+1)
                       for e in range(B+1) for d in range(e+1)
                       if T*e <= B*(i+d)]
            cap = u+2*p
            assert max(options) == (cap, u, p, p)
            assert [(i, d, e) for n, i, d, e in options if n == cap] == [(u, p, p)]
            count += 1
    return count


def swaps_test():
    count = 0
    for c in range(9):
        # Represent a pair by its helper and desired output. The new space
        # includes the helpers for the first c nodes and omits c unused
        # output directions. An additional untouched triple needs one more.
        desired = {("out", i) for i in range(2*c+1)}
        proposed = {("out", i) for i in range(c+1)} | {("help", i) for i in range(c)}
        added = set(product(("help", "out"), range(c+1)))
        assert len(desired) == len(proposed)
        assert len(proposed-desired) == c
        assert len(added-desired) == c+1
        assert len(added-proposed) == 1
        assert len(added & proposed) == 2*c+1
        count += 1
    return count


if __name__ == "__main__":
    print("contrasts", sum(contrast_test(l) for l in (3, 9, 15, 33, 105)))
    print("budget triples", budget_test(), "swap counts", swaps_test())
