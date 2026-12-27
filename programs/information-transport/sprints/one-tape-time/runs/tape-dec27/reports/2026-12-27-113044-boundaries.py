"""Finite checks for observed work-tape differences. Requires Python 3."""
from collections import Counter
from itertools import product


def gradients(tape, g, left, right):
    return tuple((tape[i+1] - tape[i]) % g for i in range(left, right))


def traces():
    # Exhaust three stretches with one possible intervening edit per gap,
    # including a gap before the first stretch. Each observes an interval.
    size, g = 4, 3
    ranges = [(a, b) for a in range(size) for b in range(a, size)]
    edits = [(0, 0)] + list(product(range(size), range(1, g)))
    checked = tight = unobserved = partial = 0
    for steps in product(edits, repeat=3):
        tape = [0] * size
        snapshots = []
        cost = 0
        for i, delta in steps:
            tape[i] = (tape[i] + delta) % g
            cost += bool(delta)
            snapshots.append(tuple(tape))
        data = []
        for tape in snapshots:
            row = []
            for left, right in ranges:
                observed = gradients(tape, g, left, right)
                row.append((left, right, observed))
            data.append(row)
        for sequence in product(*data):
            last = [0] * (size - 1)
            epochs = [0] * (size - 1)
            variation = 0
            seen = {}
            for tape, (left, right, diffs) in zip(snapshots, sequence):
                for i, value in enumerate(diffs, left):
                    if last[i] != value:
                        variation += 1
                        epochs[i] += 1
                        last[i] = value
                # A single interior node [1,2]. Partial observations may
                # never use a class shared with a different stretch.
                if left <= 1 and right >= 2:
                    pair = tape[1:3]
                    key = (epochs[1], tape[1])
                    assert seen.setdefault(key, pair) == pair
                    assert (pair[0] + last[1]) % g == pair[1]
                elif left <= 2 and right >= 1:
                    partial += 1
            assert variation <= 2 * cost
            checked += 1
            tight += 0 < variation == 2 * cost
            unobserved += cost > 0 and variation == 0
    assert tight and unobserved and partial
    return checked, tight, unobserved


def adverse():
    # A zero difference throughout does not determine a constant color.
    a, b = (0, 0, 0), (1, 1, 1)
    assert gradients(a, 2, 0, 2) == gradients(b, 2, 0, 2) and a != b
    # Both visits have the same temporal endpoints, node entry and exit.
    # The returning short visit hides a new symbol at the far endpoint
    # of [1,3]. Treating it as a full observation gives a false match.
    walks = [(0, 1, 2, 3, 2, 1, 0), (0, 1, 2, 1, 0)]
    tapes = [(0, 0, 0, 0), (0, 0, 0, 1)]
    records = []
    last = [0, 0, 0]
    for tape, walk in zip(tapes, walks):
        lo, hi = min(walk), max(walk)
        last[lo:hi] = gradients(tape, 2, lo, hi)
        records.append((walk[1], walk[-2], tape[1], tuple(last[1:3])))
        assert walk[0] == walk[-1] == 0
    assert records[0] == records[1] and tapes[0][3] != tapes[1][3]
    assert all(1 <= max(walk) <= 3 for walk in walks)
    # Make just the longer visit pass beyond the node before returning.
    # Now it has two visits, both see the whole interval.
    full = (0, 1, 2, 3, 4, 3, 2, 1, 0)
    assert max(full) > 3 and max(walks[1]) == 2


def factors():
    total = doubles = 0
    for m in range(6, 13):
        f = (m - 1).bit_length()
        b = 1 << f
        tags = "".join(format(i, "0%db" % (m - f)).ljust(b, "0")
                       for i in range(1 << (m - f)))
        assert len(tags) == 1 << m
        h = 3 * b
        assert len({tags[i:i+h] for i in range(len(tags)-h+1)}) == len(tags)-h+1
        # Choose hostile data giving an equal factor at unlike parities.
        # This tests the combinatorics only, without a circuit assumption.
        data = ["0"] * len(tags)
        data[:h] = tags[h:2*h]
        data[h+1:2*h+1] = tags[:h]
        word = "".join(d + t for d, t in zip(data, tags))
        assert word[:2*h] == word[2*h+1:4*h+1]
        seen = [set(), set()]
        counts = Counter()
        for i in range(len(word)-2*h+1):
            factor = word[i:i+2*h]
            assert factor not in seen[i % 2]
            seen[i % 2].add(factor)
            counts[factor] += 1
        assert max(counts.values()) == 2
        total += sum(counts.values())
        doubles += sum(v == 2 for v in counts.values())
    return total, doubles


if __name__ == "__main__":
    adverse()
    print("Factors and repeated factors", factors())
    print("Histories, tight positive bounds, invisible changes", traces())
