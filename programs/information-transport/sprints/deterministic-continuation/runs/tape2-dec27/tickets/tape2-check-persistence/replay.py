"""Finite local replays on prewritten tape, independent of any MCSP labels."""
from collections import Counter, defaultdict
from itertools import groupby, product
from typing import NamedTuple

# Repeated immutable layout tags and an initial data bit on each work cell.
# The read copies a binary word at one rightward work move per advance.
W = 11
S = 1
KINDS = ("hot", "hot-hold", "pause", "move", "hot-step", "hot",
         "initial", "land", "hot-hold", "hot-step", "hot", "outside",
         "exit", "hot-step", "bad", "hot-hold", "hot", "open")
TILES = range(len(KINDS))
N = W * len(KINDS)
VARIABLE = ("pause", "move", "exit", "outside", "open")
PATCH = tuple(i for i in TILES if KINDS[i] in VARIABLE)
Z = dict(pause=5, move=5, exit=1, outside=0, open=5, land=10, bad=5)


def base(x):
    return int(x % W in (1, 2, 5, 6, 9))


def cells(i):
    return range(i * W, (i+1) * W)


def seed_word(seed, wrong=False):
    word = []
    for i, k in enumerate(KINDS):
        changed = set(range(W)) if k.startswith("hot") else {3}
        if k in Z:
            changed.add(Z[k])
        if i in PATCH and (seed >> (i % 3)) & 1:
            changed.add(6)
        if k == "bad" and wrong:
            changed.remove(3)
            changed.add(2)
        word.extend(base(x) ^ int(x % W in changed) for x in cells(i))
    return tuple(word)


class Step(NamedTuple):
    x: int
    y: int
    before: str
    after: str
    old: int
    new: int


def trace(word, u):
    # Each test fixes u. All loops use finite control, local tags, sentinels
    # and the current data bit. No access to the observer's running counts.
    tape = list(word)
    out = []
    x, state = N, "marker"

    def step(direction, q, data=None):
        nonlocal x, state
        old = tape[x] if 0 <= x < N else -1
        if data is not None:
            tape[x] = data
        out.append(Step(x, x+direction, state, q, old, old if data is None else data))
        x, state = x+direction, q

    step(-1, "left")
    while x >= 0:
        k, a = KINDS[x//W], x % W
        orig = base(x)
        v = tape[x]
        assert state == "left"
        if k.startswith("hot"):
            if a:
                for j in range(u//2):
                    step(-1, f"bounce{j}")
                    step(1, f"exit{j}")
            if k == "hot-step" or (k == "hot-hold" and a > 1):
                v = orig
            if k == "hot-hold" and a == 0:
                step(0, "cleared", orig)
                step(0, "restored", v)
        elif k in VARIABLE and a == 6 and v != orig:
            step(1, "delay")
            step(-1, "back")
            v = orig
        elif k == "bad" and a == 3 and v != orig:
            step(0, "saw-one")
        elif a == Z.get(k) and k != "open":
            if k == "pause":
                step(0, "cleared", orig)
                step(0, "restored", v)
            else:
                v = orig
        step(-1, "left", v)
    step(1, "right")
    while x < N:
        step(1, "right" if x+1 < N else "halt")
    return out


def blocks(log, owner):
    for i, g in groupby(enumerate(log, 1), key=lambda p: owner(*p)):
        yield i, [e for _, e in g]


class Run:
    def __init__(self, word, u):
        self.word = word
        self.log = trace(word, u)
        tape = list(word)
        diff = {i: sum(tape[x] != base(x) for x in cells(i)) for i in TILES}
        self.stop, self.image = {}, {}
        self.on_move = {}
        self.moves = [0]
        self.events = defaultdict(list)

        def observe(i, n):
            if i in diff and diff[i] <= S and i not in self.stop:
                self.stop[i] = n
                self.image[i] = tuple(tape[x] for x in cells(i))

        for i in TILES:
            observe(i, 0)
        for n, e in enumerate(self.log, 1):
            self.moves.append(self.moves[-1] + (e.x != e.y))
            if e.x != e.y:
                self.events[e.x].append(n)
            if 0 <= e.x < N:
                i = e.x//W
                assert e.old == tape[e.x]
                tape[e.x] = e.new
                diff[i] += (e.new != base(e.x)) - (e.old != base(e.x))
                observe(i, n)
            if e.x != e.y:
                for i in TILES:
                    if diff[i] <= S:
                        self.on_move.setdefault(i, n)
        self.interior = {}
        self.paid = set()
        for i in TILES:
            xs = cells(i)
            h = self.stop.get(i, len(self.log))
            hits = Counter(max(e.x, e.y) for e in self.log[:h]
                           if e.x != e.y and e.x in xs and e.y in xs)
            low = [x for x in xs[1:] if hits[x] < u]
            self.interior[i] = range(low[0], low[-1]) if len(low) > 1 else range(0)
            for x in xs:
                if word[x] != base(x) and min(hits[x], hits[x+1]) >= u:
                    assert self.events[x][u-1] <= h
                    self.paid.add(x)

    def active(self, i, n, e):
        return n <= self.stop.get(i, len(self.log)) and e.x in self.interior[i]

    def parts(self, i):
        return [g for yes, g in blocks(self.log, lambda n, e: self.active(i, n, e)) if yes]

    def record(self, i):
        xs = cells(i)
        inner = self.interior[i]
        # Fixed one-pass read. Entry/exit cursor and head offsets are fixed.
        ports = (self.word[xs.start], self.word[xs.stop] if xs.stop < N else None)
        outside = tuple(self.word[x] for x in xs if x not in inner)
        visits = tuple((g[0].x, g[0].before, g[-1].y, g[-1].after) for g in self.parts(i))
        split = None
        if self.stop.get(i, 0):
            e = self.log[self.stop[i]-1]
            if e.y in inner:
                split = e.y, e.after
        image = tuple(self.image[i][x % W] for x in inner) if i in self.stop else None
        return ports, inner, outside, visits, i in self.stop, split, image

    def assemble(self, donors, omit=False):
        pieces = {}
        word = list(self.word)
        for i, donor in donors.items():
            a, b = self.record(i), donor.record(i)
            assert (a[:-1] == b[:-1] if omit else a == b)
            pieces[i] = iter(donor.parts(i))
            for x in cells(i):
                word[x] = donor.word[x]

        def owner(n, e):
            i = e.x//W
            return i if i in pieces and self.active(i, n, e) else None

        predicted = []
        for i, group in blocks(self.log, owner):
            predicted.extend(group if i is None else next(pieces[i]))
        assert all(next(it, None) is None for it in pieces.values())
        return tuple(word), predicted


def check_pair(a, b, u, totals):
    q = u - 1
    sites = a.paid & b.paid
    assert all(KINDS[x//W].startswith("hot") for x in sites)
    assert len(sites) == (W-2) * sum(k.startswith("hot") for k in KINDS)
    assert all(a.word[x] == b.word[x] != base(x) for x in sites)
    k = len(sites) * q // 8
    budget = Counter()
    for run in (a, b):
        assert run.moves[-1] > k
        budget.update(e.x for e in run.log[:run.moves.index(k+1)-1] if e.x != e.y)
    kept = {x for x in sites if 2*budget[x] < q}
    assert len(kept) * 2 >= len(sites)
    counts = Counter(x//W for x in kept)
    pick = {i for i in counts if 4*len(TILES)*counts[i] >= len(sites)} - {0, len(TILES)-1}
    assert 8*W*len(pick) >= len(sites)
    assert [e for e in a.log if e.x//W in pick] == [e for e in b.log if e.x//W in pick]
    for run in (a, b):
        for x in kept:
            i = x//W
            end = run.stop.get(i, len(run.log)+1)
            # Every pause through this budget also precedes the first dip.
            if end <= len(run.log):
                assert run.moves[end] > k
            later = [n for n in run.events[x] if run.moves[n] > k and n < end]
            assert 2 * len(later) > q
    totals["changed move duration"] += a.moves[-1] != b.moves[-1]
    totals["moved clearing times"] += a.stop != b.stop
    totals["replays"] += 1


def run_all():
    totals = Counter()
    for u in (5, 7, 9):
        bank = [Run(seed_word(t), u) for t in range(8)]
        possible = {m.word for m in bank}
        for t, ref in enumerate(bank):
            assert all(ref.stop[i] == 0 for i in TILES if KINDS[i] == "initial")
            assert all(i not in ref.stop for i in TILES if KINDS[i] in ("open", "hot"))
            for i in TILES:
                name = KINDS[i]
                if name in ("pause", "hot-hold"):
                    assert i in ref.stop and i not in ref.on_move
                    totals["transient stationary dips missed by move sampling"] += 1
                if name == "hot-step":
                    x = cells(i).start + 1
                    assert x in ref.paid and ref.events[x][u-1] == ref.stop[i]
                    totals["last required departure exactly at first dip"] += 1
                if name in ("pause", "move", "outside", "exit", "land"):
                    e = ref.log[ref.stop[i]-1]
                    loc = ref.interior[i]
                    assert (e.x in loc, e.y in loc) == {
                        "pause": (True, True), "move": (True, True),
                        "outside": (False, False), "exit": (True, False),
                        "land": (False, True)}[name]
                    totals[name] += 1

            for selected in product((False, True), repeat=len(PATCH)):
                # A donor seed can disagree on unrelated tiles. Use just its
                # selected tile, independently for every interval.
                donors = {i: bank[t ^ (1 << (i % 3))] for i, use in zip(PATCH, selected) if use}
                totals["adjacent donors"] += any(i+1 in donors for i in donors)
                # Exercise both an initial stop and a zero-action landing.
                # These two tiles have the same word under every seed.
                for name in ("initial", "land"):
                    i = KINDS.index(name)
                    assert ref.parts(i) == []
                    assert (ref.record(i)[-2] is not None) == (name == "land")
                    donors[i] = bank[t ^ 1]
                word, prediction = ref.assemble(donors)
                actual = Run(word, u)
                assert prediction == actual.log
                totals["outside seed family"] += word not in possible
                check_pair(ref, actual, u, totals)

            bad = KINDS.index("bad")
            donor = Run(seed_word(t, wrong=True), u)
            assert ref.record(bad)[-1] != donor.record(bad)[-1]
            word, prediction = ref.assemble({bad: donor}, omit=True)
            actual = trace(word, u)
            assert prediction != actual
            assert prediction[:ref.stop[bad]] == actual[:ref.stop[bad]]
            assert len(prediction) != len(actual)
            totals["failures without handoff image"] += 1
    print(dict(sorted(totals.items())))


if __name__ == "__main__":
    run_all()
