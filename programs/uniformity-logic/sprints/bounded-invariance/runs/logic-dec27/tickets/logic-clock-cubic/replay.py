"""All first vertices on shuffled cubic witnesses. Run with python3 -B replay.py."""
from collections import Counter
from dataclasses import replace
from functools import cache
from hashlib import sha256
from pathlib import Path
import sys

from blocks import check_geometry, encode, recover

# Pinned SYMMETRY graph constructor and physical reader, including their
# digest checks of the two-tape history and carry fixtures.
source = Path(__file__).resolve().parent.parent / "logic-symmetry-regular"
for name, digest in (
    ("cubic", "60a83d450351624e8f886cde2a5c695a9fe0149daff906a69d76b863290f766b"),
    ("histories_cubic", "325b04c74355a9f9213ed7ed73368957a7236208e5f27b94e8da8436d0275610"),
):
    assert sha256((source / (name + ".py")).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(source))
from histories_cubic import fixture, labels, positions, rule
from cubic import all_starts, cost, cubic, make, reader, root_from_start


def connected(g):
    reached, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in g[u] - reached:
            reached.add(v)
            stack.append(v)
    return len(g) == len(reached)


def voters(g, alphabet, check):
    """Only the physical checks of the pinned reader are used here.
    Its old example has an additional raw commutation condition.
    """
    q = len(alphabet)
    _, weak, checked = reader(g, q, None)

    def label(x):
        return alphabet[weak(x).label]

    def parity(x):
        a = label(x)
        return a.x, a.y

    @cache
    def raw(x):
        links = checked(x)
        return tuple(links[d] for d in (3, 4, 6, 7))

    @cache
    def moves(x):
        return recover(x, raw(x), parity)

    def flags(x):
        left, _, down, _ = moves(x)
        return replace(label(x), x=left is None, y=down is None)

    @cache
    def good(x):
        for y in raw(x):
            for z in raw(y):
                for w in raw(z):
                    checked(w)
        check_geometry(x, moves)
        left, right, down, up = moves(x)
        here = flags(x)
        # A missing step to the right or above is read by the payload
        # fixture as a cut. No symbol from a nonexistent neighbor is used.
        check(here, flags(left) if left is not None else here,
              flags(right) if right is not None else replace(here, x=True),
              flags(down) if down is not None else here,
              flags(up) if up is not None else replace(here, y=True))
        return weak(x).votes

    result = {}
    for f in range(len(g)):
        try:
            root = root_from_start(g, f, q+9)
            if f in good(root):
                result[f] = root
        except (ValueError, KeyError):
            continue
    return result


def table_for(sides):
    # As in the previous CLOCK finite checks, one initial state with
    # disjoint instruction chains. Use the two old cut bits for parity.
    table, by_side = {}, {}
    for s in sides:
        def state(x):
            return 0 if x == 0 else (s, x)
        for t, (a, b, ins) in fixture(s-1)[1].items():
            table[s, t] = state(a), None if b is None else state(b), ins
        bits, _ = encode(s, s)
        by_side[s] = [replace(c, x=p, y=r, data=((s, c.data[0]), *c.data[1:]))
                      for c, (p, r) in zip(labels(s), bits)]
    return by_side, rule(table)


def union(sides):
    pair = [[], []]
    for side in sides:
        _, part = encode(side, side)
        n = len(pair[0])
        for p, a in zip(pair, part):
            p.extend(i+n for i in a)
    return pair


def exchange(pair, index, i, j):
    p = pair[index]
    p[i], p[j] = p[j], p[i]


stats = Counter()


def inspect(title, letters, pair, alphabet, check, single, balanced):
    q = len(alphabet)
    g, cells = make([alphabet.index(c) for c in letters], *pair, q, seed=22+stats["graphs"])
    assert len(g) == cost(q)*len(letters) and cubic(g)
    assert connected(g) == single
    planned = {u: c.root for c in cells for u in c.votes}
    hits = voters(g, alphabet, check)
    assert hits.items() <= planned.items()
    assert (2*len(hits) == len(g)) == balanced, title
    if balanced:
        assert hits == planned
    stats["graphs"] += 1
    stats["starts"] += len(g)
    stats["balanced"] += int(balanced)
    stats["connected balanced"] += int(single and balanced)
    loss = len(g)-2*len(hits)
    print(title, len(g), "deficit", loss, flush=True)
    return g, cells, loss


def main():
    letters, check = table_for((1, 2, 3))
    alphabet = list(dict.fromkeys(c for row in letters.values() for c in row))
    print("common alphabet, cell size", len(alphabet), cost(len(alphabet)), flush=True)
    graphs = {}
    for w in (1, 2, 3):
        graphs[w] = inspect("side "+str(w), letters[w], union([w]),
                            alphabet, check, True, True)
    # A direct composition requiring physical commutation loses valid starts.
    g, cells, _ = graphs[3]
    old = all_starts(g, len(alphabet), lambda *_: None)
    assert not set(cells[0].votes) & old.keys() and 2*len(old) < len(g)
    print("raw commutation, side 3", len(old), "of", len(g)//2, flush=True)
    return letters, check, alphabet


def seams(letters, check, alphabet):
    for sides in ((1, 1), (2, 2), (2, 1), (2, 2, 1)):
        row = [c for s in sides for c in letters[s]]
        pair = union(sides)
        inspect("separate "+str(sides), row, pair, alphabet, check, False, True)
        if sides == (1, 1):
            exchange(pair, 1, 0, 1)
        elif sides == (2, 1):
            exchange(pair, 1, 1, 4)
        else:
            exchange(pair, 1, 1, 4)
            exchange(pair, 1, 3, 6)
            if len(sides) == 3:
                exchange(pair, 1, 5, 8)
        inspect("joined "+str(sides), row, pair, alphabet, check, True, False)
    pair = union((2, 2))
    exchange(pair, 0, 0, 4)
    inspect("interior join crossed", letters[2]*2, pair, alphabet, check, True, False)
    other = replace(letters[1][0], x=1)
    inspect("singleton pair recoloured", letters[1]+[other], [[0, 1], [1, 0]],
            alphabet+[other], check, True, False)
    # Keep legal area and geometry, change the initial symbol.
    row = list(letters[2])
    row[0] = replace(row[0], data=(row[0].data[0], 1, *row[0].data[2:]))
    inspect("changed initial symbol", row, union([2]), alphabet+[row[0]], check, True, False)


def collision():
    # These three tests use one common alphabet, table and size. The machine
    # has an initial stop or one transition leading to a forced stop.
    small, short = table_for((1, 2))
    grid = []
    for i, c in enumerate(labels(3)):
        y, x = divmod(i, 3)
        t = min(1, y)
        data = small[2][2*t+x].data if x < 2 else ((2, t), 0, 0, 0, 0)
        grid.append(replace(c, x=x % 2, y=y % 2, data=data))
    assert {c.data[0] for c in grid} == {(2, 0), (2, 1)}
    row = small[2]*2 + small[1]
    alphabet = list(dict.fromkeys(row+grid))
    pair = union((2, 2, 1))
    inspect("short table, separate", row, pair, alphabet, short, False, True)
    for a, b in ((1, 4), (3, 6), (5, 8)):
        exchange(pair, 1, a, b)
    inspect("short table, joined", row, pair, alphabet, short, True, False)
    _, _, loss = inspect("short table, forced stop repeated", grid, union([3]),
                       alphabet, short, True, False)
    assert loss == 3*cost(len(alphabet))
    print("short table cell size", cost(len(alphabet)), flush=True)


def cap_switch():
    # Connect two cells through edges internal to their terminal caps.
    row, check = table_for((1,))
    g, cells = make([0, 0], [0, 1], [0, 1], 1)
    a, b = cells[0].caps[0][1:3]
    c, d = cells[1].caps[0][1:3]
    for x, y in ((a, b), (c, d), (a, d), (c, b)):
        g[x] ^= {y}
        g[y] ^= {x}
    assert connected(g) and cubic(g)
    assert not voters(g, row[1], check)
    print("broken caps, connected, zero votes", len(g), flush=True)


def previous():
    # SYMMETRY's unmodified modular-permutation example passes this seam.
    old = labels(2)
    h, v = positions(2)
    pair = [h+[a+4 for a in h], v+[a+4 for a in v]]
    for i in (1, 3):
        exchange(pair, 0, i, i+4)
    g, cells = make(list(range(4))*2, *pair, 4, seed=11)
    assert connected(g)
    test = rule(fixture(1)[1])
    hits = all_starts(g, 4, lambda *tags: test(*(old[a] for a in tags)))
    assert hits == {f: c.root for c in cells for f in c.votes}
    print("old modular seam, connected and balanced", len(g), flush=True)


if __name__ == "__main__":
    collision()
    cap_switch()
    seams(*main())
    previous()
    print(dict(stats))
