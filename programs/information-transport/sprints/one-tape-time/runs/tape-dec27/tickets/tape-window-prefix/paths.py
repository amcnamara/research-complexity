"""Generate and audit the selected paths in prefix.md. No tape clock or length cell."""
from dataclasses import dataclass
from itertools import product
from typing import NamedTuple


def words(n):
    return (''.join(t) for t in product('01', repeat=n))


class Port(NamedTuple):
    state: str
    head: int
    cursor: int
    symbol: str


class Step(NamedTuple):
    before: Port
    after: Port
    read: int
    write: int

    def action(self):
        # The newly exposed input symbol is not part of the chosen action.
        return (self.after.state, self.write, self.after.head - self.before.head,
                self.after.cursor - self.before.cursor)


@dataclass(frozen=True)
class Layout:
    w: int

    def __post_init__(self):
        assert self.w >= 2

    @property
    def c(self):
        return self.w.bit_length() - 1

    @property
    def q(self):
        return 3 * ((self.w+self.c-1)//self.c)

    @property
    def left(self):
        return max(self.w, self.q)+1

    @property
    def d(self):
        return 3*self.w+1

    @property
    def right(self):
        return self.left+self.d

    @property
    def row_time(self):
        return 2*(self.q+1) + 2*(self.w+1) + 2 + 2*self.d

    @property
    def block_time(self):
        return 2*self.d + self.q*self.row_time + 2*(self.q+1) + 1

    def time(self, n):
        blocks = (n+self.w-1)//self.w
        last = 2*self.w+1 if blocks % 2 else 1
        return self.left + blocks*self.block_time + last + 1


class Catalogue:
    """Layer maps are free selection data, unavailable to the local relation."""

    def __init__(self, accepted):
        self.y = frozenset(accepted)
        self.n, = {len(x) for x in self.y}
        assert self.n > 0
        self.layout = Layout(max(2, len(self.y).bit_length()))
        w = self.layout.w
        self.blocks = (self.n+w-1)//w
        self.maps = []
        labels = {'': '0'*w}
        for i in range(self.blocks):
            prefixes = sorted({x[:(i+1)*w] for x in self.y})
            ends = {p: (format(j, '0%db' % w) if i+1 < self.blocks else '1'+'0'*(w-1))
                    for j, p in enumerate(prefixes)}
            self.maps.append({(labels[p[:i*w]], p[i*w:].ljust(w, '0')): name
                              for p, name in ends.items()})
            labels = ends

    def update(self, i, old, data):
        w = self.layout.w
        dead = '0'*w if i+1 == self.blocks else '1'*w
        return self.maps[i].get((old, data), dead)


def path(program, x):
    """Resolve elementary transitions. All multi-step walks emit their individual steps."""
    l = program.layout
    w, left, right = l.w, l.left, l.right
    assert len(x) == program.n
    tape = [0] * (right+w+1)
    state, head, cursor = 'setup', 0, 0
    steps = []

    def port():
        return Port(state, head, cursor, (x+'#')[cursor])

    def step(move, new=None, write=None, advance=0):
        nonlocal head, cursor, state
        before, read = port(), tape[head]
        scanned = read if write is None else write
        tape[head] = scanned
        head += move
        assert 0 <= head < len(tape)
        state = new or state
        cursor += advance
        steps.append(Step(before, port(), read, scanned))

    def walk(to, next_state):
        assert head != to
        direction = 1 if to > head else -1
        while head != to:
            step(direction, next_state if head+direction == to else None)

    def bank(start):
        return ''.join(map(str, tape[start:start+w]))

    def counter(clear):
        # Walk all the way out and back. There are q counter cells.
        assert head == left
        stop = left-l.q-1
        step(-1)
        while head > stop:
            new, val = state, tape[head]
            if clear:
                val = 0
            elif state == 'seek' and not val:
                new, val = 'marked', 1
            if head-1 == stop:
                new = 'cleared' if clear else 'counted'
            step(-1, new, val)
        walk(left, 'consume' if clear else 'out-left')

    walk(left, 'gate')
    for block in range(program.blocks):
        assert state == 'gate' and cursor == w*block
        m = min(w, program.n - cursor)
        old, new = left+1, left+2*w+1
        if block % 2:
            old, new = new, old

        # Collect without looking past the current symbol. Hold the last one.
        start = len(steps)
        while head != right:
            k = head-(left+w+1)
            wbit = None
            if 0 <= k < w:
                wbit = int(x[cursor]) if k < m else 0
            step(1, 'propose' if head+1 == right else 'collect', wbit, int(0 <= k < m-1))
        assert cursor == w*block+m-1

        # The global policy may use the whole configuration, not future bits.
        while head != left:
            v = None
            if new <= head < new+w:
                v = int(program.update(cursor//w, bank(old), bank(left+w+1))[head-new])
            step(-1, 'seek' if head-1 == left else None, v)
        assert len(steps)-start == 2*l.d

        for row in range(l.q):
            t = len(steps)
            counter(False)
            index = sum(tape[left-l.q:left]) - 1
            assert index == row and head == left
            region, chunk = divmod(index, l.q//3)
            data = bank(left+1+region*w)[chunk*l.c:(chunk+1)*l.c]
            a = 1 + int(data[::-1], 2)
            b = w+1-a
            assert 1 <= a <= w and 1 <= b <= w
            walk(left-a, 'out-left')
            step(0, 'in-left')
            walk(left, 'measure')
            walk(right, 'out-right')
            walk(right+b, 'out-right')
            step(0, 'in-right')
            walk(right, 'back')
            walk(left, 'erase' if index+1 == l.q else 'seek')
            assert len(steps)-t == l.row_time
        counter(True)
        step(0, 'gate', advance=1)
        assert len(steps)-start == l.block_time and head == left

    assert port().symbol == '#'
    target = left + (2*w+1 if program.blocks % 2 else 1)
    step(1, 'answer' if head+1 == target else 'locate')
    if head < target:
        walk(target, 'answer')
    step(0, 'yes' if tape[head] else 'no')
    assert len(steps) == l.time(len(x))
    return tuple(steps)


def audit(program, xs):
    """Re-read the full histories independently. Check first arrivals and every
    action at equal complete configurations across times and words.
    """
    actions, arrivals, paths = {}, {}, {}
    for x in xs:
        p = path(program, x)
        tape, last = 0, Port('setup', 0, 0, x[0])
        for time, s in enumerate(p):
            assert last == s.before
            port, action = s.before, s.action()
            key = (port, tape)
            assert actions.setdefault(key, action) == action
            assert (tape >> port.head) & 1 == s.read
            assert action[2] in (-1, 0, 1) and action[3] in (0, 1)
            assert port.symbol == (x+'#')[port.cursor]
            tape ^= (s.read ^ s.write) << port.head
            last = s.after
            if action[3]:
                # Compare every observation through this action, excluding
                # only the new input symbol on the outgoing port.
                prefix = x[:last.cursor]
                first, t, saved = arrivals.setdefault(prefix, (p, time, tape))
                assert t == time and tape == saved and p[:t] == first[:t]
                assert (s.before, s.read, action) == (first[t].before, first[t].read,
                                                      first[t].action())
        assert last.cursor == len(x) and last.symbol == '#'
        assert last.state == ('yes' if x in program.y else 'no')
        paths[x] = p
    return paths
