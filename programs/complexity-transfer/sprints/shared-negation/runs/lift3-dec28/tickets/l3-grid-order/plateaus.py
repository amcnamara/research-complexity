"""Finite tests of the padding argument. No hardness premise is tested."""
from itertools import product
from random import Random


def replay(t, costs, visible, top, low, width=7):
    # Block i starts at top, drops costs[i] ranks on the chosen negative.
    # A positive freeze loses between zero and that block's capacity.
    h = len(costs)
    base = sum(top)
    u = t + 1
    answer = []
    lengths = []
    for i in range(h):
        goal = visible(i, u-1)
        length = 0
        # The smaller positive in this model has the same observation as
        # the negative. The test checks actual equality at the chosen padding.
        while u > length and visible(i+1, u-1-length) == goal:
            length += 1
        left = u-length
        lengths.append(length)
        delta = costs[i]
        for r in reversed(range(left, u-delta)):
            positive = base + r
            negative = base - delta + (r+delta)
            assert positive == negative
            a = visible(i, r)
            assert a == goal == visible(i+1, r+delta)
            answer.append((positive, a))
        if not left:
            break
        a = visible(i+1, left-1)
        assert a != goal and all(x <= y for x, y in zip(a, goal))
        base -= top[i] - low[i]
        u = left
    assert sum(lengths) == t+1
    assert all(a[0] > b[0] and all(x >= y for x, y in zip(a[1], b[1]))
               for a, b in zip(answer, answer[1:]))
    count = len({r//width for r, _ in answer})
    assert width * count >= len(answer) >= t+1 - sum(costs[:len(lengths)])
    return lengths, len(answer), count


def abstract():
    # Enumerate placements of two monotone drops. Each threshold can depend
    # on which blocks are frozen and the current amount of free padding.
    number = empty = clipped = 0
    for t in range(1, 7):
        for a, b, c, d in product(range(t+2), repeat=4):
            if a > b or c > d:
                continue

            def visible(i, r):
                return (r >= (a if i == 0 else b), r >= (c if i <= 1 else d))

            for drops in product(range(4), repeat=3):
                for low in ((0, 0, 0), (3, 2, 1)):
                    lengths, n, _ = replay(t, drops, visible, [3]*3, low, 2)
                    empty += lengths[:2] == [0, 0]
                    clipped += 0 < n < t+1
                    number += 1
    assert empty and clipped
    print(f"abstract={number}, double instant drops={empty}, partial bands={clipped}")


def rings():
    # 4-regular graph with edges of lengths 1 and 2 around a cycle.
    # Singleton groups. Use the first h disjoint consecutive pairs.
    # Each has two positive settings (top, both endpoints pinned to zero
    # on their shared edge) and a negative (first zero, second one).
    # A slope on this edge and a path to the second endpoint cover it.
    # The positive and negative pin pairs both lose two ranks. The remaining
    # vertices supply four ranks per vertex by freeing individual zero pins.
    # The visible features are weight thresholds on one first-endpoint
    # port per pair and the free-incidence indicators (also single ports).
    # No feature reads a second endpoint. Hence lower positive and negative
    # have the same feature. All-zero edge addresses certify the positives.
    rng = Random(24)
    paths = changes = 0
    for h in range(1, 10):
        for _ in range(70):
            n = 2*h + rng.randrange(18, 55)
            t = 4*(n-2*h)
            tests = []
            for _ in range(h-1):
                weights = [rng.randrange(4) for _ in range(t+h)]
                threshold = rng.randrange(sum(weights)+2)
                prefix = [0]
                for w in weights:
                    prefix.append(prefix[-1]+w)
                tests.append((prefix, threshold))

            def visible(i, r):
                return tuple(p[h+r] - p[i] >= b for p, b in tests)

            lengths, _, bins = replay(t, [2]*h, visible, [8]*h, [6]*h)
            assert 7*bins >= 4*n+1-10*h
            paths += 1
            changes += len(lengths)-1
    print(f"ring paths={paths}, strict changes={changes}")


if __name__ == '__main__':
    abstract()
    rings()
