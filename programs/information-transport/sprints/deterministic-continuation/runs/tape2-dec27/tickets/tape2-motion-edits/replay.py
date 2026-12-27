"""Edit-slot replay on physical words of equal width and unequal gap lengths."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from typing import NamedTuple


Port = tuple[int, int]
Word = tuple[int, ...]
PORTS = tuple(product((1, -1), range(4)))


@cache
def visit(word: Word, entry: Port, immutable=False):
    """One visit at the permanent marker. Return None for a disallowed passage.

    The control is a direction and one of four modes. In modes 0 and 1 a 2
    is replaced by the mode, and 3 and 4 toggle by a stationary change
    followed by a step. A 1 can cause a reflection. Modes that do not write
    can enter a cycle. Only finite nonediting exits enter a gap table.
    """
    direction, mode = entry
    x = 0 if direction == 1 else len(word)-1
    data = list(word)
    changes = []
    elapsed = 0
    seen = set()
    while 0 <= x < len(data):
        config = (x, direction, mode, tuple(data))
        if config in seen:
            return None
        seen.add(config)
        value = data[x]
        if value == 1 and mode >= 2:
            direction = -direction
            if mode == 2:
                mode = 0
        elif value >= 2 and mode < 2:
            if immutable:
                return None
            data[x] = mode if value == 2 else 7-value
            changes.append((x, value, data[x]))
            elapsed += int(value >= 3)
        x += direction
        elapsed += 1
    return tuple(data), (direction, mode), tuple(changes), elapsed


@cache
def table(word):
    if not word:
        return ()
    return tuple(None if (result := visit(word, port, True)) is None else result[1]
                 for port in PORTS)


class History(NamedTuple):
    start: Word
    calls: tuple[Port, ...]
    end: Word
    exits: tuple[Port, ...]
    sites: tuple[int, ...]
    edits: tuple[tuple[int, int, int], ...]
    elapsed: int

    def key(self, final=True, tables=True):
        marked = tuple(self.start[x] for x in self.sites)
        last = tuple(self.end[x] for x in self.sites)
        cuts = (-1, *self.sites, len(self.start))
        gaps = tuple(table(self.start[x+1:y]) for x, y in zip(cuts, cuts[1:]))
        return marked, last if final else None, gaps if tables else None


def run(start, calls):
    data, elapsed = start, 0
    exits, changes = [], []
    for port in calls:
        result = visit(data, port)
        if result is None:
            return None
        data, out, writes, duration = result
        elapsed += duration
        exits.append(out)
        changes.extend(writes)
    sites = tuple(sorted({x for x, _, _ in changes}))
    # Preserve the order, old and new symbols at corresponding edited cells.
    edits = tuple((sites.index(x), old, new) for x, old, new in changes)
    return History(start, calls, data, tuple(exits), sites, edits, elapsed)


def omit_final_symbols():
    # One excess difference elsewhere in the tile is erased just after the
    # complete block visits. The baseline and sparse snapshot are in actual
    # physical coordinates. Symbols 0 and 1 are immutable on these calls.
    base = (0, 0, 1, 1, 1)
    common = (0, 0, 1, 1, 0)
    returns = ((-1, 0), (1, 0)) * 4
    ref = run((0, 2, 1, 1, 0), ((1, 0),) + returns)
    donor = run((0, 0, 2, 1, 0), ((1, 1),) + returns)
    assert ref.key(False) == donor.key(False) and ref.key() != donor.key()
    assert ref.end == donor.end == common
    assert sum(x != y for x, y in zip(common, base)) == 1
    # Initially 2 differences within the block, then 1. With an additional
    # outside difference the first sparse time at s=1 is the later outside edit.
    for hist in (ref, donor):
        assert len(hist.sites) == 1 and sum(x != y for x, y in zip(hist.start, base)) == 2
    bad = run(donor.start, ref.calls)
    assert bad.exits == ref.exits and bad.end == (0, 0, 0, 1, 0)
    assert bad.end != common
    print("without final symbols, expected and actual", common, bad.end)


def check_replay():
    calls = tuple((p,) for p in PORTS) + (
        ((1, 0), (-1, 1), (1, 0)),
        ((-1, 0), (1, 0)),
        ((1, 2), (1, 0), (-1, 0)),
        ((1, 1), (-1, 2), (-1, 0), (1, 0)),
        ((-1, 3), (1, 2), (1, 0)),
    )
    groups, exact, weak = defaultdict(dict), defaultdict(dict), {}
    histories = []
    for word in product(range(4), repeat=6):
        for requests in calls:
            z = run(word, requests)
            if z is None:
                continue
            histories.append(z)
            groups[z.key()][z.sites] = z
            exact[z.key(), z.end][z.sites] = z
            weak.setdefault(z.key(tables=False), z)
    totals = Counter()
    for x in histories:
        for variants, handoff in ((groups[x.key()], False), (exact[x.key(), x.end], True)):
            y = next((v for k, v in variants.items() if k != x.sites), variants[x.sites])
            mixed = run(y.start, x.calls)
            assert mixed and mixed.exits == x.exits
            assert mixed.edits == x.edits and mixed.sites == y.sites
            assert mixed.end == y.end
            if handoff:
                assert mixed.end == x.end
                # After handoff ordinary motion need no longer respect any gap.
                for p in PORTS:
                    assert visit(mixed.end, p) == visit(x.end, p)
                totals["handoff with relocation"] += x.sites != y.sites
            totals["replays"] += 1
            totals["relocated"] += x.sites != y.sites
            totals["unequal durations"] += mixed.elapsed != x.elapsed
            totals["multiple edited cells"] += len(x.sites) >= 2
            totals["restoration"] += any(x.start[i] == x.end[i] for i in x.sites)
            totals["different calls"] += y.calls != x.calls
        other = weak[x.key(tables=False)]
        test = run(other.start, x.calls)
        totals["failures ignoring tables"] += (test is None or test.exits != x.exits
                                               or test.end != other.end)
    assert min(totals.values()) > 0
    print("histories", len(histories), dict(totals))


if __name__ == "__main__":
    omit_final_symbols()
    check_replay()
