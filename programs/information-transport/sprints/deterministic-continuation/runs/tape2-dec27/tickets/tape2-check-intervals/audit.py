"""Finite tests of post-cut reconstruction. Run with assertions enabled."""
from functools import cache
from itertools import product

# At the cut a bit is pending. None means the permanent marker.
# Outcomes of a read-only gap stop before a genuine edit.
def visit(word, port, *, readonly=False):
    direction, parity, pending = port
    data = list(word)
    pos = 0 if direction > 0 else len(data) - 1
    seen, edits = set(), set()

    def reply(kind):
        # A divergent run has no returning port. The state of the first
        # repeated microconfiguration is an artifact of our loop detector.
        port = (kind, direction, parity, pending)
        if kind == 'loop':
            port = (kind, None, None, None)
        return port, ''.join(data), edits, len(seen)

    while 0 <= pos < len(data):
        config = pos, direction, parity, pending, tuple(data)
        if config in seen:
            return reply('loop')
        seen.add(config)
        letter = data[pos]
        if letter == 'H':
            return reply('halt')
        if letter == 'R' or (letter == 'B' and direction < 0):
            direction *= -1
        elif letter == '1':
            parity ^= 1
        elif letter == 'P' and pending is not None:
            parity ^= pending
            pending = None
        elif letter in 'xy':
            if readonly:
                return reply('edit')
            edits.add(pos)
            parity ^= int(letter == 'x')
            data[pos] = 'y' if letter == 'x' else 'x'
        pos += direction
    return reply('return')


@cache
def table(word):
    if not word:
        return ()
    return tuple(visit(word, p, readonly=True)[0]
                 for p in product((1, -1), (0, 1), (0, 1, None)))


def sparse_trial(word, bit):
    original = word
    changed = set()
    trace = []
    port = (1, 0, bit)
    time = 0
    # Call again from the exit side, carrying forward parity and input phase.
    for _ in range(3):
        ans, word, edits, steps = visit(word, port)
        changed.update(edits)
        time += steps
        trace.append(ans)
        kind, direction, parity, pending = ans
        if kind != 'return':
            break
        port = -direction, parity, pending
    sites = sorted(changed)
    ends = [-1] + sites + [len(word)]
    gaps = tuple(table(original[a+1:b]) for a, b in zip(ends, ends[1:]))
    tag = bit, tuple(original[i] for i in sites), gaps
    return tag, tuple(trace), tuple(sites), time


def gap_tests():
    representatives = {}
    trials = moved = retimed = 0
    stops = set()
    for letters in product('01PRBHxy', repeat=5):
        for bit in (0, 1):
            key, trace, sites, time = sparse_trial(''.join(letters), bit)
            stops.add(trace[-1][0])
            old, positions, duration = representatives.setdefault(key, (trace, sites, time))
            assert old == trace
            trials += 1
            moved += positions != sites
            retimed += duration != time
    assert moved and retimed and stops == {'halt', 'loop', 'return'}
    assert any(outcome[0] == 'edit' for outcome in table('1x'))
    # The same table can give the wrong answer at an interior start.
    u, v = '0100', '1000'
    assert table(u) == table(v)
    assert visit(u[1:], (1, 0, None))[0] != visit(v[1:], (1, 0, None))[0]
    print(f"Gap calls: {trials} tests, {len(representatives)} classes, "
          f"{moved} moved marks, {retimed} changed durations")


# Two disjoint regions, each bounded by two edges. The exterior contains
# a center cell and two sentinels. Its right sentinel carries a check bit.
REGIONS = (range(4), range(5, 9))


def sweep(data, check, bit):
    """The first scanned occurrence of the pending bit advances to the marker.

    Every forward step toggles the scanned work bit, including the departing
    cells. On ones a stationary step precedes the toggle. A reverse sweep
    restores the data. The right sentinel checks that the phase was predicted,
    then drains any pending bit. The left sentinel accepts even parity.
    """
    tape = list(data)
    parity, pending, steps = 0, bit, 0
    logs = [[], []]

    def cross(old, new, direction):
        for log, region in zip(logs, REGIONS):
            if (old in region) != (new in region):
                log.append((new in region, direction, parity, pending))

    cross(-1, 0, 1)
    for pos, value in enumerate(data):
        steps += 1 + value
        if pending == value:
            pending = None
        parity ^= value
        tape[pos] ^= 1
        cross(pos, pos+1, 1)
    if (pending is None) != check:
        return None
    pending = None
    cross(len(data), len(data)-1, -1)
    for pos in reversed(range(len(data))):
        steps += 1
        tape[pos] ^= 1
        cross(pos, pos-1, -1)
    assert tuple(tape) == data
    if parity:
        return None
    return tuple(map(tuple, logs)), steps


def mutable_tests():
    trials = retimed = distinct = 0
    for bit in (0, 1):
        runs = {}
        choices = [{}, {}]
        for data in product((0, 1), repeat=9):
            for check in (False, True):
                answer = sweep(data, check, bit)
                if answer is None:
                    continue
                logs, duration = answer
                runs[data, check] = answer
                for i, region in enumerate(REGIONS):
                    choices[i].setdefault(logs[i], set()).add(tuple(data[j] for j in region))
        for (data, check), (logs, ref_time) in runs.items():
            family = [by_tag[tag] for by_tag, tag in zip(choices, logs)]
            outputs = set()
            for a, b in product(*family):
                mixed = a + (data[4],) + b
                observed, new_time = sweep(mixed, check, bit)
                assert observed == logs
                trials += 1
                retimed += new_time != ref_time
                outputs.add(mixed)
            assert len(outputs) == len(family[0])*len(family[1])
            distinct += len(outputs)
    assert distinct == trials and retimed
    # Drop the phase only. Two accepting runs now supply matching first
    # region logs, but transplanting that region into the other run rejects.
    x, y = (0,)*9, (1, 1) + (0,)*7
    a, b = sweep(x, False, 1)[0][0], sweep(y, True, 1)[0][0]
    assert a != b and [p[:-1] for p in a] == [p[:-1] for p in b]
    assert sweep(y, False, 1) is None
    print(f"Two-region sweeps: {trials} exchanges, {retimed} changed durations")
    print("Removing the phase admits a rejecting mixture.")


def geometry_tests():
    # Every label b supplies just one low edge, possibly for one bit only.
    # In this toy scaling three contributing tiles suffice for a batch.
    count = 0
    for colors in product((None, 0, 1), repeat=9):
        for bit in (0, 1):
            selected = [i for i, color in enumerate(colors) if color == bit]
            last = -1
            for j in range(0, len(selected)-2, 3):
                left, middle, right = selected[j:j+3]
                assert last < left < middle < right
                assert colors[left] == colors[right] == bit
                last = right
                count += 1
    # Tiles have width two. A hull may contain other tiles, and the head
    # can start inside. Count visits by old sites, never by the last landing.
    walks = 0
    for start in range(-1, 7):
        for moves in product((-1, 0, 1), repeat=7):
            head = start
            visits = [0]*3
            prev = [False]*3
            for move in moves:
                for j, cells in enumerate((range(6), range(2), range(4, 6))):
                    visits[j] += (head in cells and not prev[j])
                    prev[j] = head in cells
                head += move
            assert visits[0] <= 1 + visits[1] + visits[2]
            walks += 1
    print(f"Same-choice batches: {count}, nearest-neighbor paths: {walks}")


if __name__ == '__main__':
    gap_tests()
    mutable_tests()
    geometry_tests()
