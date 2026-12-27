"""Test the two-state record for adaptive table scans on small read-once programs."""

from itertools import product
from random import Random


def machine(n, seed):
    """Independent layer labels. Merge histories with equal unused set and flag."""
    h = 1 << n
    length = h + 2 * n
    rng = Random(seed)
    labels = [[((1 << length) - 1, 0)]]
    steps = []
    for depth in range(length):
        next_labels, layer = {}, []
        for remaining, flag in labels[-1]:
            fresh = [j for j in range(length) if remaining >> j & 1]
            # Begin on a table cell. Later tables and addresses can interleave.
            j = rng.choice(fresh if depth else fresh[:h])
            targets = []
            for bit in (0, 1):
                key = (remaining ^ (1 << j), flag ^ bit ^ (j % 2))
                targets.append(next_labels.setdefault(key, len(next_labels)))
            layer.append((j, targets))
        steps.append(layer)
        labels.append(list(next_labels))
    # This is public metadata of a layer and state, independent of the table.
    table_mask = (1 << h) - 1
    counts = [
        [h - (mask & table_mask).bit_count() for mask, _ in layer]
        for layer in labels
    ]
    return steps, counts


def check(n, seed):
    h = 1 << n
    steps, counts = machine(n, seed)
    length = len(steps)
    width = max(map(len, counts))
    bits = max(1, (width - 1).bit_length())
    sets = set()
    short = split = multiple = queries = 0
    for v in range(1 << h):
        paths, starts = [], set()
        for i in range(h):
            data = v | (i << h) | (i << (h + n))
            path, table = [0], []
            for t, layer in enumerate(steps):
                wire, branch = layer[path[-1]]
                table.append(wire < h)
                if table[-1] and (not t or not table[-2]):
                    starts.add(t)
                path.append(branch[(data >> wire) & 1])
            paths.append((path, table))
        boundaries = sorted(starts) + [length]
        sets.add(tuple(boundaries))
        stop = dict(zip(boundaries, boundaries[1:]))
        pairs, exits = {}, {}
        for path, table in paths:
            for t, b in stop.items():
                if not table[t]:
                    continue
                u = t
                while u < b and table[u]:
                    u += 1
                assert not any(table[u:b])
                key = t, path[t]
                assert exits.setdefault(key, (u, path[u])) == (u, path[u])
                short += u < b
                split += u == b < length and table[b]
                # Deliberately keep the first witness even if another path differs.
                _, witness = pairs.setdefault(key, (path[u], path[b]))
                multiple += witness != path[b]
        packed = {}
        for t in stop:
            for state in range(width):
                exit_state, witness = pairs.get((t, state), (0, 0))
                code = (exit_state << bits) | witness
                assert code < 1 << (2 * bits)
                packed[t, state] = code

        # Decode both addresses using just the public machine, starts and records.
        for i, (path, _) in enumerate(paths):
            t = state = 0
            while t < length:
                wire, branch = steps[t][state]
                if wire >= h:
                    state = branch[(i >> ((wire - h) % n)) & 1]
                    t += 1
                else:
                    b = stop[t]
                    after, witness = divmod(packed[t, state], 1 << bits)
                    delta = counts[b][witness] - counts[t][state]
                    assert 1 <= delta <= b - t
                    t, state = t + delta, after
                assert state == path[t]
            queries += 1
    return queries, len(sets), short, split, multiple


if __name__ == "__main__":
    tests = [check(n, seed) for n, seed in product(range(1, 4), range(12))]
    queries, _, early, splits, different = map(sum, zip(*tests))
    assert max(row[1] for row in tests) > 1 and min(early, splits, different) > 0
    print(
        len(tests), "machines,", queries, "queries,", early, "early exits,",
        splits, "continued scans,", different, "different witness states",
    )
