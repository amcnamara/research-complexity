"""Changing two boundaries on finite marker-phase traces, including pauses."""
from collections import Counter
from itertools import product
from random import Random
from typing import NamedTuple

from verify import periods


B = 3
BANDS = (2, 11)
CELLS = tuple(x for left in BANDS for x in range(left, left+B))
TILE = tuple(range(1, 16))


class Config(NamedTuple):
    x: int
    pc: int
    waiting: bool
    tape: tuple[int, ...]

    def port(self):
        return self[:3]


def step(program, config):
    """Finite control (pc, waiting). Positions are for the simulator only."""
    x, pc, waiting, tape = config
    delta, op = program[pc]
    if tape[x] == 1 and not waiting:
        return Config(x, pc, True, tape)
    data = list(tape)
    if op == "toggle":
        data[x] ^= 1
    if op == "erase":
        data[x] = 0
    return Config(x+delta, pc+1, False, tuple(data))


def itinerary(seed):
    # Compile a walk into a fixed list of moves. Symbol-dependent pauses
    # leave the program counter unchanged. No position or clock is queried.
    rng = Random(seed)
    path = [0]
    for sweep in range(10):
        end = 0 if sweep % 2 else 16
        while path[-1] != end:
            x = path[-1]
            y = x + (1 if x < end else -1)
            if rng.randrange(4) == 0:
                path.extend([y, x] * rng.randrange(1, 4))
            path.append(y)
    code = [(y-x, "toggle" if x in CELLS else "hold")
            for x, y in zip(path, path[1:])]
    # A stationary change clears one of two persistent flags at the end.
    code += [(1, "hold" if x in (7, 8) else "erase") for x in range(16)]
    code += [(-1, "erase" if x == 16 else "hold") for x in range(16, 7, -1)]
    code += [(0, "erase")]
    return tuple(code)


def run(program, bits):
    tape = [0] * 17
    tape[7] = tape[8] = 2
    for x, value in zip((0, 6, 9, 16), bits):
        tape[x] = value
    log = [Config(0, 0, False, tuple(tape))]
    while log[-1].pc < len(program):
        log.append(step(program, log[-1]))
    assert all(sum(row.tape[x] != 0 for x in TILE) > 1 for row in log[:-1])
    assert sum(log[-1].tape[x] != 0 for x in TILE) == 1
    assert log[-1].x == log[-2].x and log[-1].tape != log[-2].tape
    return log


def schedule(log):
    path = [c.x for c in log]
    directions = [periods(path, left, B) for left in BANDS]
    m = max(map(len, directions))  # both incomplete at this cutoff
    switches = sorted((t, side) for side, rows in enumerate(directions)
                      for _, t, _ in rows[:-1])
    assert all(u < v for (u, _), (v, _) in zip(switches, switches[1:]))
    which = [0, 0]
    start = 0
    pieces, changes, entries = [], 0, 0
    for t, side in switches + [(len(log)-1, None)]:
        lo, hi = (rows[j][2] for rows, j in zip(directions, which))
        zone = range(lo, hi)
        assert set(range(5, 11)).issubset(zone)
        if side is not None:
            assert max(path[t-1:t+1]) == (lo, hi)[side]
            assert BANDS[side]-1 <= path[t] <= BANDS[side]+B
            which[side] += 1
        calls, i = [], start
        while i < t:
            use = path[i] in zone
            j = i+1
            while j < t and (path[j] in zone) == use:
                j += 1
            calls.append((use, i, j))
            entries += use
            i = j
        changes += sum((x in zone) != (y in zone) for x, y in
                       zip(path[start:t], path[start+1:t+1]))
        pieces.append((zone, side, calls, start, t))
        start = t
    assert len(pieces) <= 2*m-1 and changes <= 2*m*B
    assert entries <= changes + len(pieces)
    return pieces


def mixed_tape(r, d, zone):
    return tuple((d if x in zone else r).tape[x] for x in range(len(r.tape)))


def replay(program, ref, donor, stats):
    rs, ds = schedule(ref), schedule(donor)
    assert len(rs) == len(ds)
    head = ref[0]._replace(tape=mixed_tape(ref[0], donor[0], rs[0][0]))
    length = 0
    for k, ((z, side, rr, a, t), (w, dsid, dd, u, v)) in enumerate(zip(rs, ds)):
        assert (z, side) == (w, dsid)
        assert len(rr) == len(dd)
        assert head.port() == ref[a].port() == donor[u].port()
        assert head.tape == mixed_tape(ref[a], donor[u], z)
        for (use, i, j), (other, ii, jj) in zip(rr, dd):
            assert use == other
            assert ref[i].port() == donor[ii].port() == head.port()
            assert ref[j].port() == donor[jj].port()
            if j-i != jj-ii:
                stats["unequal middle" if use else "unequal outside"] += 1
            source, begin, end = (donor, ii, jj) if use else (ref, i, j)
            length += end - begin
            for q in range(begin, end):
                assert head.port() == source[q].port()
                assert head.tape[head.x] == source[q].tape[head.x]
                head = step(program, head)
            assert head.port() == ref[j].port()
            assert head.tape == mixed_tape(ref[j], donor[jj], z)
        if side is not None:
            stats["switches"] += 1
            assert all(ref[t].tape[x] == donor[v].tape[x] for x in CELLS)
            new = rs[k+1][0]
            assert set(z).symmetric_difference(new).issubset(CELLS)
            if set(z) != set(new):
                stats["moved"] += 1
            if (head.x in z) != (head.x in new):
                stats["under head"] += 1
            if ref[t-1].tape != ref[t].tape:
                stats["writing crossing"] += 1
            assert head.tape == mixed_tape(ref[t], donor[v], new)
        else:
            assert ref[t].tape == donor[v].tape == head.tape
            assert head.port() == ref[t].port() == donor[v].port()
    if length != len(ref)-1 and length != len(donor)-1:
        stats["third duration"] += 1
    stats["pairs"] += 1


def omit_snapshot():
    # The old left boundary at edge 3 is crossed to the left. Step writes
    # a symbol at 3 and lands at 2. The new boundary at 4 releases cell 3.
    # Identical crossing and control alone cannot justify the next ref read.
    z, w = range(3, 11), range(4, 11)
    a = Config(3, 0, False, (0,) * 17)
    b = a._replace(tape=tuple(2 if x == 3 else 0 for x in range(17)))
    code = ((-1, "toggle"), (1, "hold"), (0, "erase"))
    r, d = step(code, a), step(code, b)
    assert r.port() == d.port() and r.x == 2
    assert mixed_tape(r, d, z) != mixed_tape(r, d, w)
    assert step(code, r).x == step(code, d).x == 3
    assert step(code, step(code, r)).port() != step(code, step(code, d)).port()
    print("omitting a released cell can change the next visit")


if __name__ == "__main__":
    stats = Counter()
    for seed in range(12):
        p = itinerary(seed)
        traces = [run(p, bits) for bits in product((0, 1), repeat=4)]
        for a, b in product(traces, repeat=2):
            replay(p, a, b, stats)
    assert all(stats[name] for name in ("under head", "moved", "writing crossing",
               "unequal middle", "unequal outside", "third duration"))
    print(dict(stats))
    omit_snapshot()
