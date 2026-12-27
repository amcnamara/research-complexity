"""Check the marked-vertex count for small layered trees with binary branching."""

from functools import cache
from itertools import product
from math import comb


@cache
def options(marks, starts, continuing):
    """Return (new marks, child budgets) for a live path."""
    # A terminal mark dominates dropping this path with no further marks.
    choices = [(1, ())]
    if starts:
        choices.append((0, ((marks, starts, False),)))  # one unmarked layer
    if marks > 1:
        child = (marks - 1, starts - int(not continuing), True)
        choices.extend([(1, (child,)), (1, (child, child))])
    return choices


def maximum(width, depth, blocks):
    @cache
    def visit(layer):
        # A layer is a multiset of live budgets. Subtrees need no shared
        # history, but all children together must fit on the next layer.
        best = 0
        for moves in product(*(options(*path) for path in layer)):
            children = tuple(sorted(c for _, group in moves for c in group))
            if len(children) > width or children == layer:
                continue
            # With a mark the multiset of remaining mark budgets decreases.
            # A pure wait can only clear flags. Ignore unchanged waits.
            best = max(best, sum(gain for gain, _ in moves) + visit(children))
        return best

    return visit(((depth, blocks, False),))


def main():
    cases = 0
    for width in range(1, 5):
        for blocks in range(1, 4):
            cap = comb(width + blocks - 1, blocks)
            overhead = blocks * (1 + (width - 1).bit_length())
            counts = []
            for depth in range(1, 8):
                count = maximum(width, depth, blocks)
                upper = sum(min(1 << j, cap) for j in range(depth))
                assert (depth - overhead) * cap <= count <= upper
                if blocks == 1 or width == 1:
                    assert count == upper
                counts.append(count)
                cases += 1
            print(width, blocks, counts)
    print(cases, "exact maxima checked")


if __name__ == "__main__":
    main()
