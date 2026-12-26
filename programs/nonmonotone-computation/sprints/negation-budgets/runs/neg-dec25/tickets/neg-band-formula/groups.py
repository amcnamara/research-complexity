"""Cross-check the cost of marked edges against partitions of active leaves."""

from functools import cache
from itertools import product


def variables_and_cuts(tree):
    """Record each leaf occurrence separately, even if subtrees are identical."""
    leaves, cuts = [], []

    def visit(node):
        if isinstance(node, tuple):
            left, right = map(visit, node)
            cuts.extend((left, right))
            return left | right
        if node is None:
            return 0
        leaves.append(node)
        return 1 << (len(leaves)-1)

    visit(tree)
    return leaves, cuts


def partitions(leaves, i=0, groups=()):
    if i == len(leaves):
        yield tuple(g for v, g in groups)
        return
    yield from partitions(leaves, i+1, groups + ((leaves[i], 1 << i),))
    for j, (v, mask) in enumerate(groups):
        if v == leaves[i]:
            merged = groups[:j] + ((v, mask | (1 << i)),) + groups[j+1:]
            yield from partitions(leaves, i+1, merged)


def direct(tree):
    leaves, cuts = variables_and_cuts(tree)
    best = [len(leaves)] * 4
    for groups in partitions(leaves):
        crossing = max(sum(1 for g in groups if g & c and g & ~c) for c in cuts)
        for b in range(crossing, 4):
            best[b] = min(best[b], len(groups))
    return best


@cache
def states(b):
    return [mask for mask in range(8) if mask.bit_count() <= b]


@cache
def table(tree, b):
    # One table per subtree and budget, independently referenced by its users.
    allowed = states(b)
    if not isinstance(tree, tuple):
        return {s: int(tree is not None and not s & (1 << tree)) for s in allowed}
    left, right = (table(child, b) for child in tree)
    return {s: min(i + j + ((u | v) & ~s).bit_count()
                   for u, i in left.items() for v, j in right.items()) for s in allowed}


def run():
    count = 0
    for a, b, c, d, e, f in product(range(3), repeat=6):
        for tree in ((((a, b), c), (d, (e, f))), (a, (b, (c, (d, (e, f))))),
                     (((a, None), (b, c)), ((d, e), f))):
            costs = direct(tree)
            assert costs == [table(tree, k)[0] for k in range(4)]
            assert costs[0] == 6 and costs[-1] == len({a, b, c, d, e, f})
            count += 1
    shared = ((0, 1), 2)
    assert direct((shared, shared)) == [6, 5, 4, 3]
    print(count, "proofs at four capacities. Doubled triple costs", direct((shared, shared)))


if __name__ == "__main__":
    run()
