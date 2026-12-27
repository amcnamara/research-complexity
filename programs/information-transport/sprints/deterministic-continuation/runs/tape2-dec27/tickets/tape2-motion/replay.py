"""Exhaustive small masks, selected segments, late visits, and payment checks.

The finite schedules are encoded in control, not a readable head position
or a clock. One prefix consists of a rightward and a leftward pass. Each
block has four sites. Two tiles have three blocks each. Arrival phases at
a block crossing determine its side. The cut is followed by two more bits.
"""

from collections import defaultdict
from itertools import product

FIRST = tuple(range(24)) + tuple(range(22, -1, -1))
LATE = tuple(range(1, 24)) + tuple(range(22, -1, -1))
ADV = set(range(4)) | set(range(8, 12)) | set(range(20, 24)) | {len(FIRST)-1}
assert FIRST[-1] == 0 and LATE[0] == 1 and len(ADV) == 13
SKIP = {1, 4}  # unselected in the read-only block test
INITIAL = tuple(int(i % 3 == 0) for i in range(24))


def prefix(bits):
    work = list(INITIAL)
    parts = defaultdict(list)
    cursor = ticks = 0
    for pc, pos in enumerate(FIRST):
        bit = bits[cursor]
        # One extra stationary step on set bits, with control restored
        # before departure. Empty visits can have different durations.
        ticks += 1 + bit
        step = pc in ADV
        # The ninth site deliberately forgets one consumed bit. This
        # leaves a nontrivial donor even with a full snapshot at 11.
        if (step and pos != 9) or pos // 4 in SKIP:
            work[pos] ^= bit
        # The reverse pass at the two ends holds the final prefix bit.
        parts[pos // 12].append((pc, pos, cursor, bit, step))
        cursor += step
    assert cursor == len(bits)
    return tuple(work), parts, ticks


def records(bits, spans, tile, selected):
    # All block crossings in the visit, including unselected ones.
    # A tile record may be split at the simultaneous mark and crossing.
    result = []
    owned = []
    start = last = events = None
    for pc, pos, cursor, bit, step in spans:
        if start is None:
            start = pc, pos, cursor, bit
            last, events = cursor, []
        if step and pos // 4 in selected:
            owned.append(cursor)
        landing = FIRST[pc+1] if pc+1 < len(FIRST) else LATE[0]
        new = cursor + step
        exposed = bits[new] if new < len(bits) else -1
        if landing // 4 != pos // 4:
            events.append((int(landing > pos), new-last, exposed))
            last = new
        if landing // 12 != tile or new == len(bits):
            result.append((start, tuple(events), pc+1, landing, new, exposed))
            start = None
    assert start is None
    return tuple(result), tuple(owned)


def visit(work, pc, cursor, state, end, edit, inside):
    # A complete visit or subvisit. The first post-cut sweep accumulates
    # parity. The second can pause on the permanent marker. Writes are
    # local. Only the program phase refers to the fixed walk.
    ticks = 0
    while pc < len(LATE) and inside(LATE[pc]):
        p = LATE[pc]
        x = end[cursor] if cursor < 2 else 0
        ticks += 1 + work[p]
        if pc < 23:
            state ^= work[p]
        if edit or p//4 in SKIP:
            work[p] ^= x ^ (pc % 2)
        if pc in (5, 14) and cursor < 2:
            state ^= x
            cursor += 1
        pc += 1
    return (pc, cursor, state), ticks


def late(tape, end, edit):
    work = list(tape)
    port = (0, 0, 0)
    logs = [[], []]
    ticks = 0
    # Cores [1,10] and [13,22] with one-cell fringes.
    def zone(p):
        return p//12 if 1 <= p % 12 <= 10 else -1

    while port[0] < len(LATE):
        z = zone(LATE[port[0]])
        out, cost = visit(work, *port, end, edit, lambda p: zone(p) == z)
        if z >= 0:
            logs[z].append((port, out))
        port = out
        ticks += cost
    assert port[1] == 2
    return port[2], tuple(map(tuple, logs)), ticks


def response(block, cells, end):
    # All entrances in the finite control, even ones unreachable with
    # this cursor or parity. A quiet visit never needs a new summary.
    assert block not in SKIP
    work = [0]*24
    work[4*block:4*block+4] = cells
    ans = []
    for pc, pos in enumerate(LATE):
        if pos // 4 == block and (pc == 0 or LATE[pc-1]//4 != block):
            for cursor, state in product(range(3), range(2)):
                out, _ = visit(work, pc, cursor, state, end, False, lambda p: p//4 == block)
                ans.append(out)
    return tuple(ans)


def test_records(end, edit, mark):
    blocks = set(range(6)) if edit else set(range(6)) - SKIP
    tables = {(b, word): response(b, word, end)
              for b in blocks - SKIP - {0} for word in product(range(2), repeat=4)}
    paths = {}
    classes = defaultdict(set)
    for x in product((0, 1), repeat=len(ADV)):
        tape, parts, ticks = prefix(x)
        val, logs, extra = late(tape, end, edit)
        if val:
            continue
        groups = {}
        for tile in range(2):
            base = 12*tile
            cells = tape[base:base+12]
            if edit:
                finish = (cells[0], cells[-1], logs[tile])
            else:
                finish = tuple(tape[:4] if b == 0 else tables[b, tape[4*b:4*b+4]]
                               for b in sorted(blocks) if b//3 == tile)
            if mark and tile == 0:
                first, second = parts[tile][:12], parts[tile][12:]
                # Mark exactly after advancing across the tile edge.
                assert first[-1][-1] and first[-1][1] == 11
                snapshot = list(INITIAL[:12])
                for _, p, _, bit, step in first:
                    if (step and p != 9) or p//4 in SKIP:
                        snapshot[p] ^= bit
                portions = [(first, tuple(snapshot), ()), (second, tuple(snapshot), finish)]
            else:
                portions = [(parts[tile], (), finish)]
            for index, (spans, snapshot, final) in enumerate(portions):
                trace, coords = records(x, spans, tile, blocks)
                code = (tile, index, trace, snapshot, final)
                groups[code] = coords
                classes[code].add(tuple(x[j] for j in coords))
        paths[x] = tape, groups, ticks + extra

    total = both = changed_tape = duration = 0
    for x, (tape, groups, ticks) in paths.items():
        # Independently mix every available selected pattern. Keep the
        # original unselected visits. Re-execute the actual mixed input.
        seen = set()
        for samples in product(*(classes[key] for key in groups)):
            z = list(x)
            changed = 0
            for positions, values in zip(groups.values(), samples, strict=True):
                assert len(positions) == len(values)
                changed += any(x[j] != bit for j, bit in zip(positions, values))
                for i, v in zip(positions, values):
                    z[i] = v
            z = tuple(z)
            assert z not in seen and z in paths
            seen.add(z)
            new_tape, new_groups, new_ticks = paths[z]
            assert new_groups == groups
            for i, v in enumerate(tape):
                if i//4 not in blocks:
                    assert new_tape[i] == v
            total += 1
            both += changed >= 2
            changed_tape += tape != new_tape
            duration += ticks != new_ticks
    assert changed_tape and duration
    return len(paths), total, both, changed_tape, duration


def missing_fields():
    # Holding one fresh letter on the boundary without consuming it.
    # The inside and outside each test that letter.
    accepted = {(x, y, z) for x, y, z in product(range(2), repeat=3) if x == y == z}
    bad = [(a, b) for a in accepted for b in accepted if (a[0], b[1], b[2]) not in accepted]
    assert len(bad) == 2 and all(a[1] != b[1] for a, b in bad)
    # Same endpoints, equal exposed letters and equal number of switches,
    # but a varying internal advance count changes the owned positions.
    y, z = (0, 0, 0, 0), (0, 1, 0, 0)
    i, j = 2 + y[1], 2 + z[1]
    assert y[0] == z[0] and y[i] == z[j] and i != j


def partial():
    # Tiny repeated coordinates and overlapping chunks. Every subset of
    # selected positions is allowed to depend on its own chunk.
    rows = [[(i, (i * u + u*u) % 5) for i in range(5)] for u in range(4)]
    choices = []
    for row in rows:
        physical = row * 2
        choices.append([sum(1 << (5*a+b) for a, b in {physical[i] for i in range(10)
                         if mask >> i & 1}) for mask in range(1024) if mask.bit_count() >= 6])
    checked = 0
    for a, b, c in product(*(set(cs) for cs in choices[:3])):
        assert (a | b | c).bit_count() >= 3*3 - 3
        checked += 1
    return checked


if __name__ == "__main__":
    missing_fields()
    print("Partial projections:", partial())
    for edit, mark in product((False, True), repeat=2):
        result = [test_records(end, edit, mark) for end in [(0, 0), (1, 0), (1, 1)]]
        print("edited, mark:", edit, mark, "totals:", [sum(v) for v in zip(*result)])
        assert all(row[2] > 0 for row in result)
