"""Replay single-window splices on actual unit traces with late computation."""
from collections import Counter, defaultdict
from itertools import product
from typing import NamedTuple


class State(NamedTuple):
    control: tuple
    pos: int
    cursor: int
    cells: tuple

    def port(self, word):
        letter = word[self.cursor] if self.cursor < len(word) else None
        return self.control, self.pos, self.cursor, letter

    def image(self, lo, w):
        return tuple(self.cells[i] if 0 <= i < len(self.cells) else 0
                     for i in range(lo, lo + w))

    @property
    def long(self):
        return self.control[0] in ('read', 'write')


def path(word):
    """Eight hardwired input phases. Pause on ones and XOR into the
    scanned cell, walking to 4 and back. At the marker run one five-cell
    read/return command checking parity and complementing all cells."""
    assert len(word) == 8
    t = [State(('bit', 0), 0, 0, (1, 0, 1, 0, 0))]

    def step(q, move=0, advance=0, write=None):
        _, pos, i, cells = t[-1]
        if write is not None:
            cells = cells[:pos] + (write,) + cells[pos+1:]
        t.append(State(q, pos + move, i + advance, cells))

    for i, bit in enumerate(word):
        if bit:
            step(('wait', i))
        s = t[-1]
        step(('bit', i+1), 1 if i < 4 else -1, 1, bit ^ s.cells[s.pos])
    assert t[-1].pos == 0
    read = ()
    step(('read', read))
    for i in range(5):
        read += (t[-1].cells[i],)
        if i < 4:
            step(('read', read), 1)
    answer = sum(read) % 2 == 0
    out = tuple(1-v for v in read)
    step(('write', out, answer))
    for i in reversed(range(5)):
        if i:
            step(('write', out[:i], answer), -1, write=out[i])
        else:
            step(('halt', answer), write=out[i])
    assert answer == (sum(word) % 2 == 0)
    return t


def local_steps(word, t):
    """Ignore all unscanned cells when checking a donated instruction."""
    return tuple((a.port(word), a.cells[a.pos], b.control, b.cursor, b.pos, b.cells[a.pos])
                 for a, b in zip(t, t[1:]))


def windows(word, t, w, shift, cap, stats):
    owned = [(a.pos - shift) // w for a in t[:-1]]
    counts = Counter()
    chunks = defaultdict(list)
    for j, tile in enumerate(owned):
        local = counts[tile] // cap
        chunks[tile, local].append(j)
        counts[tile] += t[j+1].cursor - t[j].cursor
        if (t[j+1].cursor != t[j].cursor and counts[tile] % cap == 0
                and j+1 < len(owned) and owned[j+1] != tile):
            stats['mark on crossing'] += 1
    crossings = sum(a != b for a, b in zip(owned, owned[1:]))
    splits = len(chunks) - len(counts)
    assert splits * cap <= len(word)
    v = images = scratch = 0
    assigned = []
    for (tile, local), steps in chunks.items():
        spans = []
        for j in steps:
            if not spans or spans[-1][1] != j:
                spans.append((j, j+1))
            else:
                spans[-1] = (spans[-1][0], j+1)
        v += len(spans)
        ports = tuple((t[a].port(word), t[b].port(word)) for a, b in spans)
        for a, b in spans:
            scratch += t[a].long + t[b].long
            stats['stall only'] += t[a].cursor == t[b].cursor
        lo = shift + tile * w
        start = t[steps[0]].image(lo, w) if local else None
        end = (t[steps[-1]+1].image(lo, w)
               if (tile, local+1) in chunks else None)
        images += (start is not None) + (end is not None)
        chosen = tuple(i for a, b in spans for i in range(t[a].cursor, t[b].cursor))
        assert len(chosen) <= cap
        assigned.extend(chosen)
        record = (shift, tile, ports, start, end, steps[0] == 0,
                  steps[-1] == len(t)-2)
        yield record, (word, chosen, spans)
    assert sorted(assigned) == list(range(len(word)))
    assert len(chunks) <= v <= 1 + crossings + splits
    assert images == 2 * splits and scratch <= 2 * crossings
    stats['long endpoints'] += scratch
    stats['split pairs'] += splits
    stats['tilings'] += 1


def replay(ref, donor, cache, stats):
    x, chosen, xs = ref
    y, other, ys = donor
    assert chosen == other
    mixed = tuple(y[i] if i in chosen else c for i, c in enumerate(x))
    assert mixed in cache
    expected = []
    last = 0
    for (a, b), (c, d) in zip(xs, ys, strict=True):
        expected.extend(cache[x][last:a])
        expected.extend(cache[y][c:d])
        last = b
    expected.extend(cache[x][last:])
    assert tuple(expected) == cache[mixed]
    stats['replays'] += 1
    stats['unequal visits'] += any(b-a != d-c for (a,b), (c,d) in zip(xs, ys))
    stats['disconnected'] += len(xs) > 1
    stats['changed projection'] += mixed != x
    stats['new word'] += mixed != x and mixed != y


def pause_test():
    # Consume two bits on tile 0. Compare the second with the paused
    # third, then cross to tile 1 with just the verdict and advance.
    def run(x):
        passed = x[0] == 0 and x[1] == x[2]
        entry = (('begin',), 0, 0, x[0])
        exit_port = (('result', passed), 1, 2, x[2])
        return passed, entry, exit_port

    x, y = (0, 0, 0), (0, 1, 1)
    a, b = run(x), run(y)
    assert a[0] and b[0] and a != b
    assert a[:2] == b[:2] and a[2][:-1] == b[2][:-1]
    assert not run(y[:2] + x[2:])[0]


def main():
    pause_test()
    traces = {x: path(x) for x in product((0, 1), repeat=8) if sum(x) % 2 == 0}
    cache = {x: local_steps(x, t) for x, t in traces.items()}
    stats = Counter()
    for w in range(1, 6):
        for shift in range(w):
            for cap in (1, 2, 3, 4, 8):
                groups = defaultdict(list)
                for x, t in traces.items():
                    for key, item in windows(x, t, w, shift, cap, stats):
                        groups[key].append(item)
                for group in groups.values():
                    for donor in group[1:]:
                        replay(group[0], donor, cache, stats)
                        replay(donor, group[0], cache, stats)
    assert all(stats[k] for k in ('long endpoints', 'mark on crossing',
                                  'unequal visits', 'disconnected', 'new word'))
    print('Dropping only the exit symbol permits a false splice.')
    print(dict(stats))


if __name__ == '__main__':
    main()
