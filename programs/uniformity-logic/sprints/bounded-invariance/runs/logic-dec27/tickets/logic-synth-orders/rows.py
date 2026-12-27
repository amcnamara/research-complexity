"""Finite controls for the paired-row trace, separate from the formula tests."""
from dataclasses import dataclass, replace
from itertools import product


@dataclass(frozen=True)
class Cell:
    left: bool
    right: bool
    top: bool
    bottom: bool
    origin: bool
    west: bool
    east: bool
    symbol: tuple
    heads: tuple
    tag: int


def table(t):
    # State r runs step r, with a duplicate indexed first instruction.
    # The sole accepting state t has one stop. Both tapes use blank 0.
    steps = []
    for r in range(t):
        moves = (1, -1) if r % 2 else (-1, 1)
        s = int(r >= 2)
        steps.extend([(r, (s, s), (1, 1), moves, r+1)] * (2 if r == 0 else 1))
    return steps + [(t, None, None, None, None)]


def history(t, first_choice=0):
    pos = [0, 0]
    written = [set(), set()]
    rows = []
    for r in range(t+1):
        index = r+1 if r else first_choice
        rows.append([Cell(j == -t, j == t, r == 0, r == t,
                          j == 0, j == -r, j == r,
                          tuple(int(j in tape) for tape in written),
                          tuple(j == h for h in pos), index)
                     for j in range(-t, t+1)])
        for a in (0, 1):
            written[a].add(pos[a])
            pos[a] += (-1 if (a+r) % 2 == 0 else 1)
    return rows


def emit(rows):
    for x in rows[0]:
        yield 'F', x
    for old, new in zip(rows, rows[1:]):
        for y, x in zip(new, old, strict=True):
            yield 'F', y
            yield 'R', x
    for x in rows[-1]:
        yield 'R', x


def row_check(row, steps, top):
    # Whole-row notation for these controls. All sums below can saturate at 2.
    if not row or sum(x.origin for x in row) != 1:
        return False
    for a in (0, 1):
        if sum(x.heads[a] for x in row) != 1:
            return False
    for j, x in enumerate(row):
        if not (0 <= x.tag < len(steps)) or x.tag != row[0].tag:
            return False
        state, read, _, _, _ = steps[x.tag]
        if x.left != (j == 0) or x.right != (j+1 == len(row)):
            return False
        if x.top != top or x.bottom != (read is None):
            return False
        if (x.left and x.west != x.bottom) or (x.right and x.east != x.bottom):
            return False
        if x.top and not (state == 0 and x.symbol == (0, 0)
                          and x.heads == (x.origin, x.origin)
                          and x.west == x.east == x.origin):
            return False
    return True


def update(old, new, steps):
    _, read, write, move, target = steps[old[0].tag]
    if read is None or target != steps[new[0].tag][0] or len(old) != len(new):
        return False
    for j, (x, y) in enumerate(zip(old, new)):
        if x.origin != y.origin:
            return False
        if y.west != (not x.right and old[j+1].west):
            return False
        if y.east != (not x.left and old[j-1].east):
            return False
        for a in (0, 1):
            if x.heads[a] and x.symbol[a] != read[a]:
                return False
            if y.symbol[a] != (write[a] if x.heads[a] else x.symbol[a]):
                return False
            src = j - move[a]
            if y.heads[a] != (0 <= src < len(old) and old[src].heads[a]):
                return False
            if x.heads[a] and not (0 <= j + move[a] < len(old)):
                return False
    return True


def regular(events, steps):
    # Group only at right borders. No memory of an earlier whole row
    # is carried across a group. Use of lists inside a group is for replay.
    it = iter(events)

    def take(side):
        s, x = next(it)
        if s != side:
            raise ValueError
        return x

    def one(s):
        row = [take(s)]
        while not row[-1].right:
            row.append(take(s))
        return row

    try:
        first = one('F')
        if not row_check(first, steps, True):
            return False
        top, done = True, first[0].bottom
        while not done:
            old, new = [], []
            while True:
                new.append(take('F'))
                old.append(take('R'))
                if new[-1].right or old[-1].right:
                    break
            if not row_check(new, steps, False) or not row_check(old, steps, top):
                return False
            if not update(old, new, steps):
                return False
            top, done = False, new[0].bottom
        last = one('R')
        return (row_check(last, steps, top) and last[0].bottom and
                next(it, None) is None)
    except (ValueError, StopIteration):
        return False


def valid(events, steps):
    return (regular(events, steps) and
            [x for s, x in events if s == 'F'] == [x for s, x in events if s == 'R'])


def check():
    cuts = changes = times = 0
    for t in range(9):
        steps = table(t)
        for choice in range(1 if t == 0 else 2):
            e = list(emit(history(t, choice)))
            assert valid(e, steps) and len(e) == 2 * (t+1) * (2*t+1)
            times += 1
            for i in range(len(e)):
                assert not valid(e[:i], steps)
                assert not valid(e[:i]+e[i+1:], steps)
                cuts += 1
            for key in ('left', 'right', 'top', 'bottom', 'origin', 'west', 'east',
                        'symbol', 'heads', 'tag'):
                for i, v in enumerate(history(t, choice)):
                    for j, x in enumerate(v):
                        value = getattr(x, key)
                        if key in ('heads', 'symbol'):
                            value = (1 - value[0], value[1])
                        elif key == 'tag':
                            value = len(steps)  # unused code
                        else:
                            value = not value
                        rows = history(t, choice)
                        rows[i][j] = replace(x, **{key: value})
                        assert not valid(list(emit(rows)), steps)
                        changes += 1
    e = list(emit(history(2)))
    # Change the old initial row only in its paired occurrence. The duplicate
    # instruction still gives exactly the same new row.
    forged = [(s, replace(x, tag=1)) if s == 'R' and x.top else (s, x) for s, x in e]
    assert regular(forged, table(2)) and not valid(forged, table(2))
    # Equal width and identical symbol histories do not justify mixing a tag.
    rows = history(2)
    rows[0][0] = replace(rows[0][0], tag=1)
    assert not valid(list(emit(rows)), table(2))
    # Take F(new) before R(old), even when the event labels differ.
    assert not valid(e[:5] + e[6:7] + e[5:6] + e[7:], table(2))
    # The two heads moved outward. Returning them to the origin in row one
    # gives two incorrect individual moves but leaves one head per tape.
    rows = history(2)
    rows[1] = [replace(x, heads=(x.origin, x.origin)) for x in rows[1]]
    assert not valid(list(emit(rows)), table(2))
    # Exact and through queries. All subsets up to time five, both images.
    horizons = 0
    for selected in product((False, True), repeat=6):
        for a, b in ((26, 33), (128, 48)):
            p = [a*(t+1)*(2*t+1) for t in range(6)]
            q = [b*(t+1)*(2*t+1) for t in range(6)]
            for x, y in ((p, q), (q, p)):
                for h in range(x[-1]+2):
                    j = b*h//a if x is p else a*h//b
                    assert any(i <= h and s for i, s in zip(x, selected)) == any(
                        i <= j and s for i, s in zip(y, selected))
                    if h in x:
                        assert j in y and selected[x.index(h)] == selected[y.index(j)]
                    horizons += 1
    print(f"indexed examples {times}, prefix/deletion pairs {cuts}, "
          f"two-copy field corruptions {changes}, inclusive horizons {horizons}")


if __name__ == '__main__':
    check()
