"""Test actual path products on slices of two tiny grid blocks.

All schedules, the input counter and the control here have bounded
sizes. The visits, snapshots and the offset descent belong only to
the observer. Width and heavy threshold are small test parameters.
"""
from collections import Counter, defaultdict
from itertools import product
from math import prod
from random import Random
from strip import maps

W, N = 4, 10
CUBE = 1 << N
FREE = ((0, 0), (1, 0), (0, 4), (0, 5), (1, 5))  # 5 denotes y


def format_case(q, selectors, rng):
    base, names, cuts, places = [], [], {}, {}
    for block, b in enumerate(selectors):
        def add(v, j, value):
            places[block, v, j] = len(base)
            base.append(value)
            names.append((block, v, j))
        for v in range(4):
            for j in range(5):
                add(v, j, rng.randrange(2))
            if v == q-1:
                cuts[len(base)] = block
                add(0, 6, b)
        for v in range(4):
            add(v, 5, rng.randrange(2))
    loc = [places[i, v, j] for i in range(2) for v, j in FREE]
    terms = [(places[i, v, j], places[i, maps(2, v)[j], 5])
             for i, b in enumerate(selectors) for v in range(4)
             for j in (0, 1+2*b, 2+2*b)]
    return base, names, cuts, loc, terms


def run(bits, names, cuts, loc, offset, coins):
    tape = defaultdict(int)
    pos = mode = cursor = visit = draw = 0
    labels, log = [], []
    epochs, populations = Counter(), Counter()
    counts = defaultdict(lambda: [0]*W)

    def coin():
        nonlocal draw
        draw += 1
        return coins[visit][draw-1]

    def tile(x):
        return (x-offset)//W

    def label():
        return tile(pos), epochs[tile(pos)]

    def step(delta, advance, phase):
        nonlocal visit, draw, cursor, pos
        old = tile(pos)
        if advance:
            labels.append(label())
            if names[cursor][2] == 0:
                populations[old] += 1
            cursor += 1
        if delta:
            counts[label()][(max(pos, pos+delta)) % W] += 1
        pos += delta
        crossed = tile(pos) != old
        cut = advance and cursor in cuts
        if crossed or cut:
            state = (mode, phase)
            new = bits[cursor] if cursor < len(bits) else 2
            if crossed:
                log.append(("cross", delta, cursor, state, new))
            if cut:
                heavy = min(populations, key=lambda t: (-populations[t], t))
                # Here half the identities are at either position.
                assert 4*populations[heavy] > sum(populations.values())
                snap = tuple(tape[offset+W*heavy+i] for i in range(W))
                log.append(("cut", crossed, cursor, pos, state, new, heavy, snap))
                epochs[heavy] += 1
                populations.clear()
            visit += 1
            draw = 0

    # Fixed control knows the cursor (at most 50) and selector mode.
    # Base positions are 0 and 4. No position test is needed.
    def home(i):
        if i == len(bits):
            return 0
        _, v, j = names[i]
        return W*((v % 2) ^ (mode if j == 5 else 0))

    while cursor < len(bits):
        assert pos == home(cursor)
        _, _, j = names[cursor]
        x = bits[cursor]
        if j == 6:
            mode = x
        old = tape[pos]
        tape[pos] ^= x
        # Choose whether to take a local excursion during a hold.
        # Its second step consumes a draw that will be ignored.
        if coin() ^ old ^ x:
            direction = 1 if x else -1
            step(direction, False, ("back", -direction))
            coin()
            step(-direction, False, "ready")
        dx = home(cursor+1)-pos
        unit = (dx > 0)-(dx < 0)
        for remaining in range(abs(dx)-1, 0, -1):
            step(unit, False, ("carry", unit, remaining))
        step(unit, True, "base")
    # Work with the permanent marker visible.
    if coin():
        step(1, False, "return")
        step(-1, False, "answer")
    answer = tape[0] ^ coin()
    return (tuple(log), answer), tuple(labels[j] for j in loc), counts


def selected(a):
    i = 0 if a[0]+a[1] <= a[2]+a[3] else 2
    return i if a[i] <= a[i+1] else i+1


def coloring(labels, selectors):
    # Match only free bits. Ignore the fixed sources of the slice.
    pairs = []
    for i, b in enumerate(selectors):
        for w in (0, 1):
            y = labels[5*i+3+w]
            choices = [labels[5*i+w]]
            if b and w == 1:
                choices.append(labels[5*i+2])
            for source in choices:
                if source != y:
                    pairs.append((source, y))
                    break
    active = sorted({x for pair in pairs for x in pair})
    def separated(s):
        return sum((x in s) != (y in s) for x, y in pairs)
    candidates = ({x for j, x in enumerate(active) if mask >> j & 1}
                  for mask in range(1 << len(active)))
    best = max(candidates, key=separated)
    assert 2*separated(best) >= len(pairs)
    return best, separated(best)


def side_record(counts, left, offset):
    parts = []
    for side in (True, False):
        a = [sum(v[i] for key, v in counts.items() if (key in left) == side)
             for i in range(W)]
        i = offset//2*2
        parts.extend((sum(a), a[0]+a[1], a[2]+a[3], a[i], a[i+1]))
    return tuple(parts)


def rectangle(rows, mask):
    return len({x & mask for x, *_ in rows})*len({x & ~mask for x, *_ in rows}) == len(rows)


def test(q, selectors, offset, rng, totals):
    bits, names, cuts, loc, terms = format_case(q, selectors, rng)
    coins = [[rng.randrange(2) for _ in range(160)] for _ in range(320)]
    classes = defaultdict(list)
    owners = {}
    moves = []
    for x in range(CUBE):
        for j, at in enumerate(loc):
            bits[at] = x >> j & 1
        record, labels, counts = run(bits, names, cuts, loc, offset, coins)
        assert owners.setdefault(record, labels) == labels
        a = [sum(v[i] for v in counts.values()) for i in range(W)]
        moves.append(sum(a))
        o = selected(a)
        assert W*a[o] <= sum(a)
        sign = (-1)**(record[1]+sum(bits[z]*bits[y] for z, y in terms))
        classes[record].append((x, counts, sum(a), o, sign))
    cap = sorted(moves)[CUBE//2]
    for record, rows in classes.items():
        labels = owners[record]
        masks = [sum(1 << j for j, y in enumerate(labels) if y == lab)
                 for lab in set(labels)]
        assert prod(len({x & mask for x, *_ in rows}) for mask in masks) == len(rows)
        totals["products"] += 1
        totals["mixed products"] += sum(len({x & m for x, *_ in rows}) > 1 for m in masks) > 1
        left, ell = coloring(labels, selectors)
        mask = sum(1 << j for j, y in enumerate(labels) if y in left)
        passing = [z for z in rows if z[2] <= cap and z[3] == offset]
        if not rectangle(passing, mask):
            totals["nonrectangular raw filters"] += 1
        refined = defaultdict(list)
        for z in rows:
            refined[side_record(z[1], left, offset)].append(z)
        for rect in refined.values():
            assert rectangle(rect, mask)
            assert len({(m, o == offset) for _, _, m, o, _ in rect}) == 1
            if rect[0][2] <= cap and rect[0][3] == offset:
                totals["certified rectangles"] += 1
                totals["nontrivial certified"] += len(rect) > 1 and ell > 0
                assert sum(z[4] for z in rect)**2 * (1 << ell) <= CUBE**2


def four_corners():
    # Only x = first identity source and y = its target are free.
    # The two excursions are local to the corresponding side.
    for candidate, cap, route in ((2, 8, [0, 1, 0, 1, 2, 3, 4]),
                                  (0, 10, [0, 1, 2, 3, 2, 3, 4])):
        good = []
        keys = set()
        for x, y in product(range(2), repeat=2):
            counts = defaultdict(lambda: [0]*W)
            crosses = []
            for stage, path in enumerate(([0, 1, 0] if x else [0],
                                          route, [4, 5, 4] if y else [4])):
                for a, b in zip(path, path[1:]):
                    assert abs(a-b) == 1
                    offset = max(a, b) % W
                    # Charge all pre-crossing work to the earlier side.
                    lab = (a-candidate)//W
                    counts[lab][offset] += 1
                    if offset == candidate:
                        crosses.append((stage, a, b))
            assert len(crosses) == 1 and crosses[0][0] == 1
            a = [sum(v[j] for v in counts.values()) for j in range(W)]
            assert a == ([1, 3+2*(x+y), 1, 1] if candidate == 2
                         else [1, 1+2*(x+y), 1, 3])
            keys.add(side_record(counts, {(-candidate)//W}, candidate))
            if selected(a) == candidate and sum(a) <= cap:
                good.append((x, y))
        assert good == [(0, 0), (0, 1), (1, 0)] and len(keys) == 4
        print("offset, cap, passing corners, refined classes", candidate, cap, good, len(keys))


def main():
    four_corners()
    rng = Random(196001)
    totals = Counter()
    for q, selectors, offset in product((2, 4), ((0, 1), (1, 0)), range(W)):
        test(q, selectors, offset, rng, totals)
    print(dict(totals))


if __name__ == "__main__":
    main()
