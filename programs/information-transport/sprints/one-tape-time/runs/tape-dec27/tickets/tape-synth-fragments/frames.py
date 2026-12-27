"""Ordered owner tests for frames.md. No oracle and no predicate simulation."""
from collections import Counter
from itertools import combinations, product
from math import comb


def changes(labels):
    return sum(x != y for x, y in zip(labels, labels[1:]))


def traces(remaining, stack=(), count=0, appends=()):
    """All legal complete stack action sequences of one given length."""
    if remaining == 0:
        assert not stack
        yield appends
        return
    if remaining >= len(stack)+2:
        yield from traces(remaining-1, stack+(count,), count+1, appends)
    if stack:
        if remaining > len(stack):
            yield from traces(remaining-1, stack, count, appends+stack[-1:])
        yield from traces(remaining-1, stack[:-1], count, appends)


def trace_test():
    # Appends are labelled by fresh frame identity in push order.
    # Every pop ends that identity even if a new frame enters the same level.
    cases = Counter()
    for length in range(1, 14):
        for ids in traces(length):
            cases["complete"] += 1
            if len(set(ids)) < 2:
                continue
            indices = {i: [t for t, j in enumerate(ids) if i == j] for i in set(ids)}
            # Deepest first, with later siblings first. Check contiguity.
            filtered = list(ids)
            for i in sorted(indices, reverse=True):
                j = filtered.index(i)
                assert filtered[j:j+len(indices[i])] == [i]*len(indices[i])
                del filtered[j:j+len(indices[i])]
            assert not filtered
            for own in product((False, True), repeat=len(ids)):
                cases["owners"] += 1
                costs = [changes([own[t] for t in indices[i]]) for i in indices]
                f = sum(c > 0 for c in costs)
                if not f:
                    continue
                J = changes(own)
                assert sum(costs) + 1 <= J+f
                if f >= 2:
                    cases["multiple"] += 1
                    cases["tight"] += sum(costs) + 1 == J+f
                    cases["extra"] += sum(costs) > f
    print("Complete traces through 13 actions", dict(cases))
    # An indexed device can interleave two words in this pattern.
    # Each word is exactly balanced. They would require 4 <= 3.
    owners = "00111100"
    costs = [changes(owners[i::2]) for i in range(2)]
    assert costs == [2, 2] and changes(owners) == 2


def labels():
    checked = 0
    for n in range(1, 10):
        seen = set()
        by_counts = Counter()
        for chosen in combinations(range(2*n), n):
            t = set(chosen)
            owners = [i in t for i in range(2*n)]
            cuts = tuple(i for i in range(1, 2*n) if owners[i-1] != owners[i])
            code = owners[0], cuts[:-1]
            assert code not in seen
            seen.add(code)
            by_counts[len(cuts)] += 1
            checked += 1
        assert len(seen) == comb(2*n, n)
        for c, value in by_counts.items():
            assert value == 2 * comb(n-1, (c+2)//2-1) * comb(n-1, (c+1)//2-1)
    print("Balanced descriptions checked", checked)


def capture():
    # A uniformly chosen half of the coarse buckets has enough coverage
    # to meet the randomized source on its own support.
    checked = 0
    for t in range(1, 33):
        b = 1 << (4*t-1).bit_length()
        for k in range(t+1):
            assert 4**t * comb(b-k, b//2-k) >= comb(b, b//2)
            checked += 1
    print("Coarse bucket ratios checked", checked)


if __name__ == "__main__":
    labels()
    capture()
    trace_test()
