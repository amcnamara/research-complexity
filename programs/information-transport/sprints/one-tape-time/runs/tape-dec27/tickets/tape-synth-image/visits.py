"""Independent finite tests of the two splices in image.md."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations, product
from random import Random


def exchange(sites, u, v):
    """Slot -> donor. Pair occurrences by local rank."""
    a, b = [[i for i, y in enumerate(sites) if x == y] for x in (u, v)]
    perm = list(range(len(sites)))
    for i, j in zip(a, b, strict=True):
        perm[i], perm[j] = j, i
    return perm


def inequalities():
    # All interleavings with up to three slots per side, including zeros.
    total = strict = 0
    for k in range(1, 4):
        for places in combinations(range(2 * k), k):
            sites = [int(i in places) for i in range(2 * k)]
            perm = exchange(sites, 0, 1)
            for sizes in product((0, 1, 2, 5), repeat=2 * k):
                for a, b in enumerate(perm):
                    if a < b:
                        moved = sum(sizes[j] for j in perm[:a])
                        assert moved + sizes[a] <= sum(sizes[:b])
                        total += 1
                        strict += sizes[a] > 0 and sizes[b] > 0
    return total, strict


@dataclass(frozen=True)
class Step:
    pos: int
    state: int
    symbol: str
    old: int
    advance: int
    move: int


def effect(state, symbol, old, advance):
    # A toy local relation. Advancement and displacement are path choices.
    # The scanned bit can affect a cell even during a pause.
    return state ^ (advance and symbol == "1"), old ^ (symbol == "1") ^ state


def build(sites, width, sizes, seed):
    """Lay out one legal walk. Some crossings themselves advance the input."""
    rng = Random(seed)
    chunks = []
    for length in sizes:
        assert length % 4 == 0
        if length:
            body = "".join(rng.choices("01", k=length - 2))
            chunks.append("0" + body + str(body.count("1") % 2))
        else:
            chunks.append("")
    s = "".join(chunks)
    cursor = pos = state = 0
    work = defaultdict(int)
    steps = []
    spans = []

    def step(advance, move):
        nonlocal cursor, pos, state
        symbol = s[cursor] if cursor < len(s) else "$"
        assert not advance or symbol != "$"
        steps.append(Step(pos, state, symbol, work[pos], advance, move))
        state, work[pos] = effect(state, symbol, work[pos], advance)
        pos += move
        cursor += advance

    for i, (site, chunk) in enumerate(zip(sites, chunks, strict=True)):
        assert pos // width == site
        begin = len(steps)
        out = sites[i + 1] - site if i + 1 < len(sites) else 0
        assert out in (-1, 1) or i == len(sites) - 1
        last = int(bool(chunk) and i % 2 == 0)
        for j in range(len(chunk) - last):
            if (i + j) % 3 == 0:
                step(0, 0)
            step(1, 0)
        if out:
            while (pos + out) // width == site:
                step(0, out)
        step(last, out)
        spans.append((begin, len(steps)))
    assert state == 0 and cursor == len(s)
    return s, steps, spans


def replay(width, s, steps):
    """Recompute every read from the new input and the updated local tape."""
    pos = cursor = state = 0
    work = defaultdict(int)
    events = []
    for row in steps:
        sym = s[cursor] if cursor < len(s) else "$"
        assert (pos, state, sym, work[pos]) == (row.pos, row.state, row.symbol, row.old)
        assert abs(row.move) <= 1 and (not row.advance or sym != "$")
        events.append((pos, state, cursor, sym))
        state, work[pos] = effect(state, sym, work[pos], row.advance)
        pos += row.move
        cursor += row.advance
    assert cursor == len(s) and state == 0
    events.append((pos, state, cursor, "$"))
    return events


def exchange_walks():
    # Go from tile 0 to tile 5 and back one or more times. Vary the
    # consumed length independently of the direction and the width.
    rng = Random(907)
    stats = Counter()
    for trial in range(144):
        width = 1 + trial % 6
        sites = [0] + [1, 2, 3, 4, 5, 4, 3, 2, 1, 0] * (1 + trial % 4)
        sizes = [4 * rng.randrange(5) for _ in sites]
        sizes[-1] = 8
        s, steps, spans = build(sites, width, sizes, trial)
        events = replay(width, s, steps)
        records = defaultdict(list)
        for i, (a, b) in enumerate(spans):
            def port(event):
                pos, state, cursor, symbol = event
                return pos - sites[i] * width, state, cursor % 4, symbol
            records[sites[i]].append((port(events[a]), port(events[b])))
        for x, y in combinations(range(1, 5), 2):
            assert records[x] == records[y]
            perm = exchange(sites, x, y)
            new_steps = []
            new_bits = []
            for i, j in enumerate(perm):
                start, stop = spans[j]
                shift = (sites[i] - sites[j]) * width
                for t in steps[start:stop]:
                    new_steps.append(Step(t.pos + shift, t.state, t.symbol,
                                          t.old, t.advance, t.move))
                a, b = events[start][2], events[stop][2]
                new_bits.append(s[a:b])
                if i < j and sizes[i] and sizes[j]:
                    assert sum(map(len, new_bits[:-1])) + sizes[i] <= a
            new_s = "".join(new_bits)
            assert len(new_s) == len(s)
            new_events = replay(width, new_s, new_steps)
            assert new_events[-1] == events[-1]
            stats["exchanges"] += 1
            stats["changed"] += new_s != s
            stats["adjacent"] += y == x + 1
            stats["empty"] += any(not sizes[i] and i != j for i, j in enumerate(perm))
            stats["unequal"] += any(sizes[i] != sizes[j] for i, j in enumerate(perm))
    assert all(stats[k] for k in ("empty", "adjacent", "unequal", "changed"))
    return dict(stats)


def snapshots(steps, width, marked):
    work = defaultdict(int)
    for row in steps:
        _, work[row.pos] = effect(row.state, row.symbol, row.old, row.advance)
    return tuple(work[t * width + i] for t in sorted(marked) for i in range(width))


def rectangles():
    # The same toy relation, now swapping prefixes on marked tiles only.
    # Always split AT an advance, possibly in the middle of a visit.
    merged = changed = split = 0
    width = 3
    sites = [0, 1, 2, 3, 2, 1, 0]
    sizes = [0, 8, 4, 4, 4, 8, 0]
    marked = {0, 1, 3}
    for cut in (2, 8, 10, 12, 17, 22, 27):
        seen = {}
        for seed in range(512):
            s, steps, spans = build(sites, width, sizes, seed)
            events = replay(width, s, steps)
            split_at = next(i for i, row in enumerate(events) if row[2] == cut)
            boundaries = sorted({v for pair in spans for v in pair} | {split_at})
            early = steps[:split_at]
            raw = "".join(t.symbol for t in early if t.advance and t.pos // width not in marked)
            record = (tuple(events[i] for i in boundaries), raw, snapshots(early, width, marked))
            u, other = seen.setdefault(record, (s, steps))
            if s == u:
                continue
            prefix = [other[i] if t.pos // width in marked else t for i, t in enumerate(early)]
            mixed = u[:cut] + s[cut:]
            replay(width, mixed, prefix + steps[split_at:])
            merged += 1
            changed += mixed not in (s, u)
            split += all(split_at != end for _, end in spans)
    assert changed and split
    return merged, changed, split


if __name__ == "__main__":
    print("ordered inequalities, positive pairs", inequalities())
    print("local walks", exchange_walks())
    print("rectangle splices, new words, interior cuts", rectangles())
