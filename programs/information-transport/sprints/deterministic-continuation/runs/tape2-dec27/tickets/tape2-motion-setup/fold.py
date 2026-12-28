"""Test the zero advance counter and the two placements by local moves.

The checker has Python access to the absolute coordinate and the width.
Shifts and erasure themselves navigate by flags. No test here bounds how
long the subsequent MCSP decision takes.
"""
from collections import Counter
from random import Random


class Tape:
    def __init__(self):
        self.cells = {}
        self.head = 0
        self.moves = 0
        self.ops = 0
        self.extent = 0
        self.write("origin", True)
        self.write("edge", True)

    def read(self, name, default=None):
        self.ops += 1
        return self.cells.get((self.head, name), default)

    def write(self, name, value):
        self.ops += 1
        key = self.head, name
        if value is None:
            self.cells.pop(key, None)
        else:
            self.cells[key] = value

    def move(self, dx):
        assert dx in (-1, 1)
        edge = self.read("edge") and dx > 0
        if edge:
            self.write("edge", None)
        self.moves += 1
        self.head += dx
        assert self.head >= 0
        self.extent = max(self.head, self.extent)
        if edge:
            self.write("edge", True)

    def home(self):
        while not self.read("origin"):
            self.move(-1)

    def blank(self):
        # Leave any parked archive, destination, fold, and edge alone.
        while not self.read("edge"):
            self.move(1)
        assert self.head == self.extent
        while True:
            for track in ("+", "-", "a", "b"):
                self.write(track, None)
            if self.read("origin"):
                break
            self.move(-1)
        assert all(k not in ("+", "-", "a", "b") for _, k in self.cells)

    def rewind(self, track):
        while not self.read(track)[1]:
            self.move(-1)

    def load(self, t):
        assert self.read("origin")
        # Initial digits from the trial header in little-endian order.
        for j, bit in enumerate(reversed(bin(t)[2:])):
            last = j + 1 == t.bit_length()
            self.write("a", (int(bit), j == 0, last))
            if not last:
                self.move(1)
        self.rewind("a")
        return "a"

    def tick(self, track):
        borrow = True
        zero = True
        while True:
            digit, first, last = self.read(track)
            new = digit ^ borrow
            borrow = borrow and not digit
            zero = zero and new == 0
            self.write(track, (new, first, last))
            if last:
                break
            self.move(1)
        assert not borrow
        self.rewind(track)
        return zero

    def shift(self, track, dx):
        other = "b" if track == "a" else "a"
        start = self.head
        while True:
            item = self.read(track)
            self.write(track, None)
            self.move(dx)
            assert self.read(other) is None
            self.write(other, item)
            if item[2]:
                break
            self.move(-dx)
            self.move(1)
        self.rewind(other)
        assert self.head == start + dx
        return other

    def unload(self, track):
        # Walk the digits marking the first position temporarily.
        self.write("stop", True)
        while True:
            digit, _, last = self.read(track)
            assert digit == 0
            self.write(track, None)
            if last:
                break
            self.move(1)
        while not self.read("stop"):
            self.move(-1)
        self.write("stop", None)


def ordinary(rule, t):
    cells = {}
    state = x = 0
    trace = []
    while t:
        state, letter, dx, advance = rule(state, cells.get(x, 0))
        if letter:
            cells[x] = letter
        else:
            cells.pop(x, None)
        x += dx
        trace.append((state, x, advance))
        t -= advance
    return cells, trace


def execute(work, rule, digits, negative, center, trace):
    state = 0
    for idx, expected in enumerate(trace):
        if work.read("origin"):
            negative = False
        path = "-" if negative else "+"
        state, letter, dx, advance = rule(state, work.read(path, 0))
        work.write(path, letter or None)
        done = advance and work.tick(digits)
        if dx:
            if work.read("origin"):
                negative = dx < 0
                physical = 1
            else:
                physical = -dx if negative else dx
            digits = work.shift(digits, physical)
        if work.read("origin"):
            negative = False
        x = center + (-work.head if negative else work.head)
        assert expected == (state, x, advance)
        assert bool(done) == (idx + 1 == len(trace))
        if done:
            work.unload(digits)
            return negative
    raise AssertionError("no final advance")


def check_rule(rule, exp, stats, parked):
    w = Tape()
    if parked:
        for letter in [2, 3, 1, 0] * 4:
            w.write("archive", letter)
            w.move(1)
        w.home()
    old = {key: val for key, val in w.cells.items() if key[1] == "archive"}
    counts = []
    bill = 0
    first = exp if parked else 0
    for i in range(first, exp + 1):
        t = 1 << i
        expected, trace = ordinary(rule, t)
        if counts:
            assert len(trace) >= counts[-1]
        counts.append(len(trace))
        begin = w.ops + w.moves
        negative = execute(w, rule, w.load(t), False, 0, trace)
        d = trace[-1][1]
        stats["destinations " + ("left" if d < 0 else "right" if d > 0 else "origin")] += 1
        stats["max distance"] = max(stats["max distance"], abs(d))
        assert w.head == abs(d) and negative == (d < 0)
        w.write("destination", True)
        w.blank()
        digits = w.load(t)
        while not w.read("destination"):
            digits = w.shift(digits, 1)
        w.write("destination", None)
        assert w.head == abs(d)
        sign = not negative and not w.read("origin")
        end = execute(w, rule, digits, sign, d, trace)
        assert w.read("origin") and not end
        observed = {d + (p if tr == "+" else -p): v
                    for (p, tr), v in w.cells.items() if tr in ("+", "-")}
        assert observed == expected and (0, "-") not in w.cells
        assert w.extent <= max(16, 2 * len(trace) + i + 1)
        assert old == {key: val for key, val in w.cells.items() if key[1] == "archive"}
        w.blank()
        spent = w.ops + w.moves - begin
        bill += spent
        assert spent <= 640 * (i+1) * len(trace)
        stats["trials"] += 1
        stats["reference steps"] += len(trace)
        stats["folded steps"] += 2 * len(trace)
        stats["actual unit walks"] += w.moves
        w.moves = 0
    assert bill <= 640 * (exp + 1)**2 * counts[-1]
    stats["schedules"] += 1


def sample(rng, states, drain):
    table = {}
    for q in range(states):
        for a in range(4):
            new = (q + 1) % states
            table[q, a] = (new, rng.randrange(4), rng.randrange(-1, 2),
                           new == 0 or rng.randrange(3) == 0)
            if drain and q == states - 1:
                table[q, a] = q, a, 0, True
    return lambda q, a: table[q, a]


def main():
    rng = Random(90216)
    stats = Counter()
    for j in range(128):
        check_rule(sample(rng, 2 + j % 9, j % 5 == 0), 2 + j % 5, stats, j % 3 == 0)
    # Far heads, final motion in either direction, very expensive first
    # advance followed by immediate drain, and head excursions past zero.
    for sign in (1, -1):
        def far(q, a):
            return (q+1) % 67, a % 3 + 1, sign, q == 66

        def stall(q, a):
            if q >= 2047:
                return 2047, a, 0, True
            return q+1, 1, sign, q == 2046

        def reverse(q, a):
            v = sign if q < 12 or q >= 44 else -sign
            return (q+1) % 64, 1+(a % 3), v, q % 2 == 1

        for rule in (far, stall, reverse):
            check_rule(rule, 6, stats, False)
            check_rule(rule, 6, stats, True)
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
