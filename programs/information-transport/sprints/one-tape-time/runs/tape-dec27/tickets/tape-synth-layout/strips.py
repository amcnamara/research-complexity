"""Check crossing combinatorics of equal-list strips, including bounces.

The alphabet, entropy and machine soundness arguments are separate hand proofs.
Indices of successive crossings at each boundary start at one.
"""
from collections import defaultdict
from itertools import product
from math import gcd


def strip(exits):
    """Enumerate one-strip walks by the side reached on each exit."""
    k = len(exits)
    counts = [0, 0]
    source = 0
    order, follow = [], {}
    for target in exits:
        counts[source] += 1
        i = counts[source]
        counts[target] += 1
        j = counts[target]
        assert i % 2 == 1 - source and j % 2 == target
        order.append(i)
        follow[i] = j
        source = target
    if counts != [k, k]:
        return None
    assert sorted(order) == sorted(follow.values()) == list(range(1, k + 1))
    return order, follow


def replay(order, follow, lengths, s):
    """Run all scans by crossing number, enforcing every chronological list."""
    k = len(order)
    history = [[] for _ in range(s)]
    counters = [0] * (s + 1)
    event_log, positions = [], defaultdict(list)
    i, side, ordinal, excursion = 1, 0, 0, 0
    # The first and last regions play histories of fixed lengths.
    while True:
        ordinal += (2 * i + int(side != 0)) % 4
        counters[side] += 1
        assert counters[side] == i
        copy = 0 if side == 0 else s - 1
        excursion += 1
        while 0 <= copy < s:
            here = history[copy]
            assert len(here) < k and i == order[len(here)]
            here.append(i)
            event_log.append((copy, i, ordinal))
            for offset in range(lengths[i]):
                positions[excursion, i, offset].append((copy, ordinal + offset))
            ordinal += lengths[i]
            j = follow[i]
            edge = copy + (j % 2)
            counters[edge] += 1
            assert counters[edge] == j
            copy += 1 if j % 2 else -1
            i = j
        side = 0 if copy < 0 else s
        if i == k:
            break
        i += 1
    assert side == (s if k % 2 else 0) and excursion <= 2 * k
    assert history == [order] * s and counters == [k] * (s + 1)
    assert len(event_log) == s * k

    # First bit of each nonempty local word is zero. Zero consumption leaves
    # that same symbol held. Independently change later bits of just one copy.
    def emit(changed):
        return {(j, pos + z) for j, state, pos in event_log if j == changed
                for z in range(1, lengths[state])}

    changed = emit(s // 2)
    fixed = {pos + z for j, i, pos in event_log if j != s // 2 for z in range(lengths[i])}
    assert not fixed.intersection(pos for j, pos in changed)

    # Eliminate copy number between any two repeated scan types with
    # occurrences in the same copy. Check that each type gives its own
    # affine equation from the cycle, allowing signed displacements.
    lines = defaultdict(list)
    for (_, i, _), seq in positions.items():
        j, h, length = i, 0, 0
        while True:
            length += lengths[j]
            j = follow[j]
            h += 1 if j % 2 else -1
            if j == i:
                break
        if h == 0:
            assert len(seq) == 1
            continue
        start, x = seq[0]
        c = h * x - length * start
        for t, (j, y) in enumerate(seq):
            assert (j, y) == (start + t * h, x + t * length)
            assert h * y - length * j == c
            lines[j].append((h, length, c, y))
    for group in lines.values():
        for a, b, c, x in group:
            for d, e, f, y in group:
                assert b*d*y - e*a*x == b*f - e*c
    return len(event_log), ordinal


def cover(types, h):
    # Entry i is the inward boundary of cell i on a ray.
    i, covered = 0, set()
    while i < len(types):
        j = max(t for t in range(i, len(types)) if types[t] == types[i])
        if j > i and types[i] <= h:
            group = set(range(i, j))
            assert not covered.intersection(group)
            covered.update(group)
            i = j
        else:
            i += 1
    left = [types[j] for j in range(len(types)) if j not in covered and types[j] <= h]
    assert len(left) == len(set(left))


def main():
    cases = reversals = copies = scans = 0
    for k in range(1, 12):
        for exits in product(range(2), repeat=k):
            pair = strip(exits)
            if pair is None:
                continue
            order, follow = pair
            cases += 1
            reversals += any(i % 2 != j % 2 for i, j in follow.items())
            for lengths in ([0] * (k + 1), [i % 3 for i in range(k + 1)],
                            [1 + i % 2 for i in range(k + 1)]):
                exterior = None
                for s in (1, 2, 3, 8, 2 * k + 3):
                    copies += 1
                    count, total = replay(order, follow, lengths, s)
                    scans += count
                    inside = s * sum(lengths[1:])
                    if exterior is None:
                        exterior = total - inside
                    assert total == exterior + inside
    print("balanced patterns", cases, "with returns", reversals,
          "histories", copies, "scans", scans)
    cov = 0
    for length in range(1, 10):
        for types in product((1, 2, 3), repeat=length):
            cover(types, 2)
            cov += 1
    print("greedy covers", cov)
    for a, b in product(range(1, 26), repeat=2):
        step = a*b // gcd(a, b)
        for base in (7, 101, 1024):
            target = base + 3 * step
            assert (target - base) % a == (target - base) % b == 0


if __name__ == "__main__":
    main()
