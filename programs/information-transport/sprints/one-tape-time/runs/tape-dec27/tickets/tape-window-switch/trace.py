"""Exact binary replay of the measured groups of guard.md, starting after flag setup."""
from itertools import combinations
from typing import NamedTuple

# Fixed tracks in one logical cell. Input remains on the marker throughout.
LEFT, RIGHT, INDEX, FLAG, OLD, DATA = range(6)
WIDTH = 6
START = ("pick", 0)


def bit(c, i):
    return (c >> i) & 1


def logical(op, c):
    name, arg = op
    left, right = bit(c, LEFT), bit(c, RIGHT)
    if name == "pick":
        if bit(c, INDEX):
            arg = c >> FLAG
        return ("bring" if right else "pick", arg), c, 1-right
    if name == "bring":
        return ("scan" if left else "bring", arg), c, left-1
    if name == "scan":
        return (("return", 0) if right else op), c, 1-right
    if name == "return":
        return (("shift", 0) if left else op), c, left-1
    if name == "shift":
        f = bit(c, INDEX)
        c = (c & ~(1 << INDEX)) | (arg << INDEX)
        if right:
            return (None if f else ("again", 0)), c, 0
        return ("shift", f), c, 1
    assert name == "again"
    return (START if left else op), c, left-1


def entry(op):
    return ("load", op, 0, 0) if op is not None else None


def delta(state, read):
    """One physical step. Neither positions nor lengths nor pair values are parameters."""
    stage, op, j, *rest = state
    if stage == "load":
        buf = rest[0] | (read << j)
        if j < WIDTH-1:
            return ("load", op, j+1, buf), read, 1
        new, cell, direction = logical(op, buf)
        return ("write", op, j, new, cell, direction), read, 0
    if stage == "write":
        new, cell, direction = rest
        if j:
            return ("write", op, j-1, *rest), bit(cell, j), -1
        return ("move", op, 0, new, direction), bit(cell, 0), 0
    assert stage == "move"
    new, direction = rest
    if j < WIDTH-1:
        return ("move", op, j+1, new, direction), read, direction
    return entry(new), read, direction


class Record(NamedTuple):
    state: tuple
    head: int
    read: int
    action: tuple

    def port(self):
        return self.state, self.head


def run(x, b, q, offset=0):
    """x packs an old residue in the high b digits and a padded block below."""
    tape = []
    for i in range(b):
        tape.extend((int(i == 0), int(i == b-1), int(i == 0),
                     int(x % q == offset+i), bit(x, b+i), bit(x, b-1-i)))
    s, pos, trace, scans = entry(START), 0, [], 0
    while s is not None:
        assert 0 <= pos < WIDTH*b
        if pos == 0 and s[0] == "load" and s[2] == 0 and s[1][0] == "scan":
            expected = (int(x % q == offset+scans) | (bit(x, b+scans) << 1)
                        | (bit(x, b-1-scans) << 2))
            assert s[1][1] == expected
            scans += 1
        action = delta(s, tape[pos])
        trace.append(Record(s, pos, tape[pos], action))
        s, out, motion = action
        if pos % WIDTH != INDEX:
            assert tape[pos] == out
        tape[pos] = out
        pos += motion
        assert len(trace) <= 120*b*b
    assert scans == b
    return trace


def match(paths, z):
    """Donors and active references are different axes of the calculation."""
    target = paths[z]
    assert all(len(p) == len(target) for p in paths.values())
    data = []
    for t, s in enumerate(target):
        options, controls, cells = set(), set(), set()
        for x, path in paths.items():
            a = path[t]
            assert a.head == s.head
            if x == z:
                continue
            if a == s:
                options.add(x)
            if a.port() == s.port():
                controls.add(x)
            if a.read == s.read:
                cells.add(x)
        data.append((s.head, options, controls, cells))
    return data


def feasible(data, donors, refs, control):
    """Feasibility for one rule at a time, allowing arbitrary reference changes."""
    last = {}
    for addr, options, ports, cells in data:
        key = None if control else addr
        fits = (ports if control else cells) & refs
        # Under the vertical rule the reference bit cannot change between visits.
        before = donors if fits or key not in last else last[key]
        now = before & options
        if not now:
            return False
        last[key] = now
    return True


def both(paths, z, pool):
    """Force an admissible simultaneous choice with the outgoing donor as reference."""
    trace = paths[z]
    prev = None
    last = {}
    horizontal = vertical = 0
    for t, step in enumerate(trace):
        who = next(x for x in sorted(pool) if paths[x][t] == step)
        if prev is not None and prev != who:
            # At this cut use the donor of the preceding step.
            assert paths[prev][t].port() == paths[who][t].port() == step.port()
            horizontal += 1
        if step.head in last:
            old, i = last[step.head]
            if old != who:
                # At cut i+1 this very donor is already the chosen reference.
                assert paths[old][i].action[1] == step.read
                vertical += 1
        last[step.head] = who, t
        prev = who
    return horizontal, vertical


def cases():
    # Old four-bit failure: two references with solitary ones, last block padded.
    old = {1 << i for i in range(1, 5)}
    paths = {x: run(x, 5, 3) for x in old | {0}}
    test = match(paths, 0)
    assert all(not feasible(test, old, {2, 4}, c) for c in (True, False))
    print("old example excluded", len(test))

    # Three words colliding with zero modulo 3 have disjoint sets of one bits.
    # The other three do not collide. The candidate is the all-zero word.
    colliding = {3 << 1, 12 << 1, 48 << 1}
    separating = {1 << 1, 2 << 1, 4 << 1}
    donors = colliding | separating
    paths = {x: run(x, 7, 3) for x in donors | {0}}
    test = match(paths, 0)
    assert all(options & colliding for _, options, _, _ in test)
    assert all(not feasible(test, donors, separating, c) for c in (True, False))
    assert all(feasible(test, donors, colliding, c) for c in (True, False))
    print("complete support, changes for both rules", len(test), both(paths, 0, colliding))

    # All nonempty reference pools for the same six donors. In particular the
    # control/cell pools can change between scans, but the cap counts their union.
    pools = [set(p) for k in range(1, len(donors)+1) for p in combinations(donors, k)]
    hist = {}
    for r in pools:
        key = tuple(feasible(test, donors, r, c) for c in (True, False))
        hist[key] = hist.get(key, 0)+1
    print("single group (control, cell)", sorted(hist.items()))
    other = match({x: run(x, 7, 5) for x in donors | {0}}, 0)
    assert all(not feasible(other, donors, r, c) for r in pools for c in (True, False))

    # A later, partially filled group and a nonzero old residue. All six
    # supplied pairs have a different residue from the candidate.
    b, q, offset = 6, 11, 6
    z = (3 << b) | 5
    assert offset <= z % q
    more = {z + 1, z + 2, z + 8, z + 64, z + 65, z + 128}
    assert all(y % q != z % q for y in more)
    later = match({x: run(x, b, q, offset) for x in more | {z}}, z)
    assert all(not feasible(later, more, more, c) for c in (True, False))
    print("later partial group excluded", len(later))


if __name__ == "__main__":
    cases()
