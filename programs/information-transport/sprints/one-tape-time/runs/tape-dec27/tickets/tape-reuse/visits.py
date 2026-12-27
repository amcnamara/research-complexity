"""Exercise the event record in motion.md on the machine in scan.py."""
from collections import defaultdict
from math import prod

from scan import accepted, transition


def trace(word, width, shift, cap):
    """A mark and crossing on the same step use the *old* tile's snapshot."""
    p = head = elapsed = 0
    state, tape = 'init', {}
    counts = defaultdict(int)
    owners, events = [], []
    stalls = double = 0
    while state != 'yes':
        assert state != 'no'
        bit = word[p] if p < len(word) else '$'
        # Slow the decider by one identity step when seeing '1'. That step
        # neither advances nor crosses and can use a finite auxiliary state.
        elapsed += 1 + int(bit == '1')
        state, symbol, move, advance = transition(state, bit, tape.get(head, '_'))
        old = (head - shift) // width
        tape[head] = symbol
        if advance:
            owners.append((old, counts[old] // cap))
            counts[old] += 1
        head += move
        p += advance
        crossing = (head - shift) // width - old
        mark = advance and counts[old] % cap == 0
        if crossing or mark:
            shared = word[p] if p < len(word) else '$'
            start = shift + width * old
            image = tuple(tape.get(i, '_') for i in range(start, start + width)) if mark else ()
            offset = head - start if not crossing else None
            events.append((crossing, state, p, shared, image, offset))
            stalls += int(crossing != 0 and advance == 0)
            double += int(bool(crossing and mark))
    assert p == len(word) == len(owners)
    return (shift, tuple(events)), owners, elapsed, stalls, double


def recover(record, width, cap, n):
    """Derive owners from shift and events, using no elapsed times or states."""
    shift, events = record
    tile = (-shift) // width
    epoch, owners = defaultdict(int), []
    for move, _, p, _, image, offset in events:
        assert len(owners) <= p <= n
        owners.extend([(tile, epoch[tile])] * (p - len(owners)))
        if image:
            assert len(image) == width
            epoch[tile] += 1
        assert (offset is None) == bool(move)
        tile += move
    owners.extend([(tile, epoch[tile])] * (n - len(owners)))
    return owners


def replay(m=8, k=3):
    groups = mixed = async_groups = stalls = double = 0
    words = list(accepted(m, k))
    for width in (1, 2, 3, 4, 5, 9, 12):
        for cap in (1, 2, 3, 7, 12, 33):
            for shift in range(width):
                classes = defaultdict(list)
                for word in words:
                    record, owners, time, idle, both = trace(word, width, shift, cap)
                    stalls += idle
                    double += both
                    assert owners == recover(record, width, cap, len(word))
                    classes[record].append((word, time))
                for record, runs in classes.items():
                    groups += 1
                    owners = recover(record, width, cap, len(words[0]))
                    parts = defaultdict(list)
                    for i, label in enumerate(owners):
                        parts[label].append(i)
                    assert max(map(len, parts.values())) <= cap
                    sizes = [len({tuple(w[i] for i in part) for w, _ in runs})
                             for part in parts.values()]
                    # For this complete deterministic enumeration every hybrid
                    # has the same record, so product cardinality suffices.
                    assert prod(sizes) == len(runs)
                    if sum(v > 1 for v in sizes) >= 2:
                        mixed += 1
                        async_groups += len({time for _, time in runs}) > 1
    assert stalls and double and async_groups
    print(f'{groups} records, {mixed} with multiple variable parts, '
          f'{async_groups} of those with unequal durations')
    print(f'{stalls} paused crossings, {double} simultaneous crossings and marks')


if __name__ == '__main__':
    replay()
