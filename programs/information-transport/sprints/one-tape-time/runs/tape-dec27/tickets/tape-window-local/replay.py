"""A fixed deterministic binary machine and small exact tests of its traces."""
from itertools import product
from typing import NamedTuple

# Bits within one logical cell. The last two tracks are arithmetic scratch.
LEFT, RIGHT, MOD, P, U, VALID, FLAG, SHIFT, DIFF = range(9)
WIDTH = 9
END = 2
BASE = ("read",)


def get(c, j):
    return (c >> j) & 1


def put(c, j, value):
    return (c & ~(1 << j)) | (value << j)


def logical(q, c, e, skip_last):
    """No position, time, catalogue, length, or other cells are arguments."""
    phase, *args = q
    left, right = get(c, LEFT), get(c, RIGHT)
    f = get(c, FLAG)
    if phase == "read":
        real = int(e != END)
        c = put(put(c, VALID, real), U, e if real else 0)
        return (("end",) if right else BASE), c, 1-right, real
    if phase == "end":
        return ("back", e == END, 0, 1), c, 0, 0
    if phase == "back":
        final, track, init = args
        if init:
            c = put(c, FLAG, left)
        if not left:
            return q, c, -1, 0
        if track == 2:
            return ("fetch", final, 0, 0), c, 0, 0
        return ("pick", final, track, 0), c, 0, 0
    if phase == "pick":
        final, track, bit = args
        if f:
            bit = get(c, (P, U)[track])
        name = "carry" if right else "pick"
        return (name, final, track, bit), c, 1-right, 0
    if phase == "carry":
        return (("measure", *args) if left else q), c, left-1, 0
    if phase == "measure":
        return (("return", *args[:2]) if right else q), c, 1-right, 0
    if phase == "return":
        return (("next", *args, 0) if left else q), c, left-1, 0
    if phase == "next":
        final, track, carry = args
        c = put(c, FLAG, carry)
        if not right:
            return ("next", final, track, f), c, 1, 0
        if f and (track == 2 or (skip_last and track == 1 and final)):
            return (("halt",) if final else ("restart",)), c, 0, 0
        return ("back", final, track+f, f), c, 0, 0
    if phase == "fetch":
        final, bit, real = args
        if f:
            bit, real = get(c, U), get(c, VALID)
        name = "bring" if right else "fetch"
        return (name, final, bit, real), c, 1-right, 0
    if phase == "bring":
        return (("sub", *args, 0) if left else q), c, left-1, 0
    if phase == "sub":
        final, bit, real, borrow = args
        diff = bit - get(c, MOD) - borrow
        c = put(put(c, SHIFT, bit), DIFF, diff & 1)
        debt = int(diff < 0)
        if right:
            assert not get(c, P)
            return ("commit", final, real, debt), c, 0, 0
        return ("sub", final, get(c, P), real, debt), c, 1, 0
    if phase == "commit":
        final, real, debt = args
        if real:
            c = put(c, P, get(c, SHIFT if debt else DIFF))
        return (("next", final, 2, 0) if left else q), c, left-1, 0
    if phase == "restart":
        return (BASE if left else q), c, left-1, 0
    raise AssertionError(q)


def entry(q):
    return ("load", q, 0, 0)


def binary(q, bit, e, skip_last):
    """Each ordinary logical step is exactly 3*WIDTH physical steps."""
    phase, op, j, *rest = q
    if phase == "load":
        if op == ("halt",):
            assert e == END
            return None, bit, 0, 0
        buf = rest[0] | (bit << j)
        if j < WIDTH-1:
            return ("load", op, j+1, buf), bit, 1, 0
        nxt, cell, direction, take = logical(op, buf, e, skip_last)
        return ("write", op, j, nxt, cell, direction, take), bit, 0, 0
    if phase == "write":
        nxt, cell, direction, take = rest
        if j:
            return ("write", op, j-1, *rest), get(cell, j), -1, 0
        return ("move", op, 0, nxt, direction, take), get(cell, 0), 0, 0
    assert phase == "move"
    nxt, direction, take = rest
    if j < WIDTH-1:
        return ("move", op, j+1, *rest), bit, direction, 0
    return entry(nxt), bit, direction, take


class Step(NamedTuple):
    q: tuple
    pos: int
    cursor: int
    symbol: int
    read: int
    action: tuple
    guard: int  # Observer annotation only, excluded from the machine.

    def port(self):
        return self[:4]


transitions = {}


def run(x, b, m, skip_last=False):
    assert b >= 2 and 2 <= m and 2*m < (1 << b)
    x = tuple(x)
    tape = [0] * (WIDTH*b)
    for j in range(b):
        tape[j*WIDTH+LEFT] = int(j == 0)
        tape[j*WIDTH+RIGHT] = int(j == b-1)
        tape[j*WIDTH+MOD] = get(m, j)
    pos = cur = 0
    q = entry(BASE)
    guard = -1
    trace = []
    while q is not None:
        assert 0 <= pos < len(tape) and cur <= len(x)
        e = END if cur == len(x) else x[cur]
        if q[0] == "load" and q[2] == 0:
            op = q[1]
            if op[0] == "back" and pos == WIDTH*(b-1) and op[2] < 2:
                guard += 1
            if op[0] == "measure" and pos == 0:
                start = b*(guard//(2*b))
                value = 0
                for v in x[:start]:
                    value = (2*value+v) % m
                want = tuple(get(value, j) for j in range(b))
                want += (x[start:start+b]+(0,)*b)[:b]
                assert want == tuple(tape[j*WIDTH+t] for t in (P, U) for j in range(b))
                assert op[3] == want[guard % (2*b)]
        symbol = tape[pos]
        action = binary(q, symbol, e, skip_last)
        key = skip_last, q, symbol, e
        assert transitions.setdefault(key, action) == action
        trace.append(Step(q, pos, cur, e, symbol, action, guard))
        q, tape[pos], move, take = action
        pos += move
        cur += take
        assert len(trace) <= 1000*(len(x)+b)*b
    assert cur == len(x) and guard+1 == 2*b*((len(x)+b-1)//b)
    if not skip_last:
        assert sum(tape[j*WIDTH+P] << j for j in range(b)) == int("".join(map(str, x)), 2) % m
    return trace


def prefix_safe(words, modulus):
    for i in range(1, len(words[0])+1):
        prefixes = {x[:i] for x in words}
        if len({int("".join(map(str, p)), 2) % modulus for p in prefixes}) != len(prefixes):
            return False
    return True


def horizontal(traces, z, donors, ref):
    """Reachable last donors, dropping the entire vertical reference test."""
    current = set(donors)
    for t, step in enumerate(traces[z]):
        if traces[ref][t].port() == step.port():
            current = set(donors)
        current = {x for x in current if traces[x][t] == step}
        if not current:
            return False
    return True


def vertical(traces, z, donors, ref):
    """Independent choices per cell with only the vertical reference test."""
    current = {}
    last = {}
    for t, step in enumerate(traces[z]):
        j = step.pos
        reference_bit = traces[ref][t].read
        if j not in last or last[j] == step.read:
            current[j] = set(donors)
        assert j not in last or last[j] == reference_bit
        current[j] = {x for x in current[j] if traces[x][t] == step}
        if not current[j]:
            return False
        last[j] = traces[ref][t].action[1]
    return True
def schedule(traces):
    paths = list(traces.values())
    assert len({len(p) for p in paths}) == 1
    assert all(len({(s.pos, s.cursor, s.guard) for s in row}) == 1 for row in zip(*paths))


def audit(traces, z, donor, reference):
    """References are indexed by cuts before steps. Check both rules."""
    schedule(traces)
    last = {}
    horizontal_changes = vertical_changes = 0
    assert len(donor) == len(reference) == len(traces[z])
    for t, s in enumerate(traces[z]):
        assert traces[donor[t]][t] == s
        if t and donor[t-1] != donor[t]:
            port = s.port()
            assert port == traces[donor[t-1]][t].port() == traces[reference[t]][t].port()
            horizontal_changes += 1
        if s.pos in last:
            u = last[s.pos]
            assert traces[z][u].action[1] == s.read
            if donor[u] != donor[t]:
                # All paths have the same head schedule. No visit in (u,t).
                assert any(traces[reference[k]][t].read == s.read for k in range(u+1, t+1))
                vertical_changes += 1
        last[s.pos] = t
    return horizontal_changes, vertical_changes


def counterexamples():
    x, y, z = (0, 0, 0, 0, 0), (1, 0, 0, 0, 1), (0, 0, 0, 0, 1)
    paths = {u: run(u, 3, 2) for u in (x, y, z)}
    assert not prefix_safe((x, y), 2)
    cut = 1+max(i for i, s in enumerate(paths[z]) if paths[y][i] != s)
    steps = len(paths[z])
    changes = audit(paths, z, [x]*cut + [y]*(steps-cut), [x]*steps)
    print("collision", cut, steps, changes)

    b = 5
    z = (0,)*4
    donors = [tuple(int(j == i) for j in range(4)) for i in range(4)]
    assert prefix_safe(donors, 11)
    paths = {u: run(u, b, 11, True) for u in [z]+donors}
    refs, owners, active = [], [], {-1: 3}
    for s in paths[z]:
        g = s.guard
        coord = g-b  # outside 0..3 for old residue or padding
        if g not in active:
            active[g] = 2+(g % 2)
            assert active[g] not in (coord, active[g-1])
        refs.append(donors[active[g]])
        cell = s.pos//WIDTH
        if g < 0:
            j = 3 if s.cursor == 0 else 0
        else:
            j = next(j for j in range(4) if j != cell and j != coord)
        owners.append(donors[j])
    changes = audit(paths, z, owners, refs)
    assert all(not horizontal(paths, z, donors, r) and not vertical(paths, z, donors, r)
               for r in donors)
    print("fresh references", list(active.values()), len(refs), changes)


def closure():
    words = list(product(range(2), repeat=5))
    paths = {u: run(u, 3, 3) for u in words}
    schedule(paths)
    counts = [0, 0]
    for a, b in (("00000", "10001"), ("00001", "10111"), ("11111", "01110")):
        donors = tuple(tuple(map(int, bits)) for bits in (a, b))
        assert prefix_safe(donors, 3)
        for r, z in product(donors, words):
            for j, test in enumerate((horizontal, vertical)):
                assert test(paths, z, donors, r) == (z in donors)
                counts[j] += 1
    print("closure by control alone and cells alone", *counts)
    for n, width, m in [(1, 3, 3), (3, 3, 3), (6, 3, 3), (7, 3, 3), (9, 5, 11),
                        (18, 6, 23), (20, 6, 18)]:
        checks = {x: run(x, width, m)
                  for x in [(0,)*n, (1,)*n, tuple(i % 2 for i in range(n))]}
        schedule(checks)
    print("local entries exercised", len(transitions))


if __name__ == "__main__":
    counterexamples()
    closure()
