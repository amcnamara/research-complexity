"""Independent literal plat and port tests for the pinned filling proof."""

from collections import Counter
from itertools import permutations, product


def schedule(m, word, period, greedy):
    """Generate the proof's placement or the first compatible row for each letter."""
    b = max(4, m)
    letters = word + tuple(range(2*m, 2*b, 2))
    length = len(letters)
    height = 4 * (length + b) - 1
    grid = [dict.fromkeys(range(2 - r % 2, 2*b, 2), 0) for r in range(height)]
    row = 0
    for j, letter in enumerate(letters):
        if not greedy:
            row = 2*j
        if abs(letter) not in grid[row]:
            row += 1
        assert row < 2*length and abs(letter) in grid[row]
        grid[row][abs(letter)] = 1 if letter > 0 else -1
        row += 1
    boxes = []
    for r, entries in enumerate(grid):
        for index, old in entries.items():
            if r < 2*length:
                new = 4*period + old
            elif height - 1 - r < 2*length:
                new = (2*grid[-1-r][index] - 4)*period
            else:
                new = -4*period if 2*r == height - 1 else -2*period
            assert (new-old) % period == 0 and 4 <= abs(new) <= 6*period
            boxes.append((index-1, old, new))
    assert tuple((i+1)*e for i, e, _ in boxes if e) == letters
    size = sum(abs(a) for _, _, a in boxes)
    assert size == 4*period*(2*b-1)*(2*length+b) + (1-2*period)*sum(
        1 if v > 0 else -1 for v in letters)
    assert size <= 24*period*b*(length+b)
    d = (height+1 + 2*(b-2)-1) // (2*(b-2))
    assert d == (height + 2*(b-2)-1) // (2*(b-2)) and d > 2
    return boxes


def strand_order(m, word):
    strand = list(range(2*m))
    for v in word:
        i = abs(v)-1
        strand[i], strand[i+1] = strand[i+1], strand[i]
    return strand


def oriented_cycle(bottom):
    """Trace the component from top-left, down through the braid and back via caps."""
    slots = {v: i for i, v in enumerate(bottom)}
    arc, signs = 0, {}
    while arc not in signs:
        signs[arc] = 1
        back = bottom[slots[arc] ^ 1]
        assert back not in signs
        signs[back] = -1
        arc = back ^ 1
    assert arc == 0
    return signs


def literal(i, a):
    return [i+1 if a > 0 else -1-i] * abs(a)


def check_diagram(m, word, period, greedy, signs):
    b = max(m, 4)
    boxes = schedule(m, word, period, greedy)
    before = strand_order(b, tuple((i+1)*e for i, e, _ in boxes if e))
    assert all(oriented_cycle(before)[i] == s for i, s in signs.items())
    strands = list(range(2*b))
    q = 2*period+1
    # Columns are separate Fox inputs. Work by individual signed crossings.
    top = [tuple(int(i//2 == j) for j in range(b)) for i in range(2*b)]
    cols = top.copy()
    for i, old, new in boxes:
        pair = strands[i:i+2]
        for v in literal(i, new):
            strands[i], strands[i+1] = strands[i+1], strands[i]
            x, y = cols[i:i+2]
            if v > 0:
                cols[i:i+2] = [y, tuple((2*z-w) % q for w, z in zip(x, y))]
            else:
                cols[i:i+2] = [tuple((2*w-z) % q for w, z in zip(x, y)), x]
        assert strands[i:i+2] == (pair[::-1] if old else pair)
    assert cols == top and strands == before
    assert len(oriented_cycle(strands)) == 2*b
    return sum(abs(new) for _, _, new in boxes)


# A separate literal test of the conditional port interface, with noncommuting
# labels. This asserts no longitude period.
G = list(permutations(range(3)))


def mul(g, h):
    return tuple(g[i] for i in h)


def inv(g):
    return tuple(g.index(i) for i in range(3))


def cross(row, v):
    i = abs(v)-1
    g, h = row[i:i+2]
    if v > 0:
        row[i:i+2] = [h, mul(inv(h), mul(g, h))]
    else:
        row[i:i+2] = [mul(g, mul(h, inv(g))), g]


def closed(m, word):
    for caps in product(G, repeat=m):
        top = [x for g in caps for x in (g, inv(g))]
        bottom = top.copy()
        for letter in word:
            cross(bottom, letter)
        if all(inv(x) == y for x, y in zip(bottom[::2], bottom[1::2])):
            yield top, bottom


def ports(m, word, greedy):
    b = max(4, m)
    boxes = schedule(m, word, 12, greedy)
    stabilized = word + tuple(range(2*m, 2*b, 2))
    source = {tuple(row) for row, _ in closed(m, word)}
    projected = []
    for top, bottom in closed(b, stabilized):
        projected.append(tuple(top[:2*m]))
        row = top.copy()
        old = top.copy()
        for i, e, a in boxes:
            if e:
                cross(old, (i+1)*e)
            for v in literal(i, a):
                cross(row, v)
            assert row == old
        assert row == bottom
        for i, e, a in reversed(boxes):
            for v in literal(i, -a):
                cross(row, v)
            if e:
                cross(old, -(i+1)*e)
            assert row == old
        assert row == top
    assert len(projected) == len(source) and set(projected) == source
    return len(source), sum(any(mul(g,h) != mul(h,g) for g in r for h in r) for r in source)


def knots():
    for m, limit in ((1, 2), (2, 3), (3, 2), (4, 3)):
        letters = [i*s for i in range(1, 2*m) for s in (1, -1)]
        for t in range(limit+1):
            for word in product(letters, repeat=t):
                if len(oriented_cycle(strand_order(m, word))) == 2*m:
                    yield m, word
    for m in (1, 2, 3, 4, 5, 7, 12):
        # Long same-parity runs, including both signs and the rightmost index.
        yield m, tuple(range(2, 2*m, 2)) + (2*m-1, 1-2*m)*13


def main():
    if not __debug__:
        raise SystemExit("Assertions are required")
    counts = Counter()
    largest = 0
    for m, word in knots():
        signs = oriented_cycle(strand_order(m, word))
        for period, greedy in product((2, 4, 12), (False, True)):
            largest = max(largest, check_diagram(m, word, period, greedy, signs))
            counts[m] += 1
    print("Diagrams by original width:", dict(counts), "total:", sum(counts.values()),
          "largest crossing count:", largest)
    for m, word in ((1, ()), (2, (2, 2, 2)), (3, (-2, 4)), (4, (2, 4, -6, 7))):
        assert len(oriented_cycle(strand_order(m, word))) == 2*m
        pair = ports(m, word, False)
        assert pair == ports(m, word, True)
        print("S3 based exterior maps and noncommuting subset:", m, word, pair)
    # Negative control. An idle prefix box at P=2 adds eight crossings.
    test = [(1, 0, 2), (0, 2, 1)]
    original = test.copy()
    for _ in range(8):
        cross(test, 1)
    assert test != original


if __name__ == "__main__":
    main()
