"""MOTION's supplied three-tile test, with whitespace normalized."""

from collections import defaultdict
from itertools import product

W = 3
positions = [*range(9), *range(7, -1, -1), *range(1, 9), *range(7, -1, -1)]
# State is the index in this finite itinerary. A local invocation at i
# may stutter once, writes only at its departure, and advances on a
# guessed step or on a step with a predeclared control flag.
n = len(positions)


def make(word, letter, mode):
    cells = list(word)
    path = []
    phase = 1
    for i, x in enumerate(positions):
        y = positions[i + 1] if i + 1 < n else x
        before = cells[x]
        change = (
            x // W == 0
            or (x // W == 1 and i >= 9)
            or (x // W == 2 and i >= 17 and mode == 1)
        )
        after = 0 if change else before
        consume = i == letter
        # Each packet has q,position,held at start, likewise at end, old,
        # new, and the number of extra local holding steps in this packet.
        path.append(
            ((i, x, phase), (i + 1, y, 2 if consume else phase), before, after, before)
        )
        cells[x] = after
        if consume:
            phase = 2
    return path


def valid(word, path):
    cell = list(word)
    port = (0, 0, 1)
    for i, step in enumerate(path):
        a, b, old, new, wait = step
        _, x, v = a
        if a != port or cell[x] != old or wait != old or b[2] - v not in (0, 1):
            return False
        cell[x] = new
        port = b
    return port == (n, 0, 2)


def record(T, word, path, u):
    left, right = T * W, (T + 1) * W
    bits = list(word[left:right])
    crossings = {x: 0 for x in range(left, right + 1)}
    end = 0
    for (i, x, _), (_, y, _), old, new, wait in path:
        if sum(bits) <= 1:
            break
        if left <= x < right:
            bits[x - left] = new
        if x != y and max(x, y) in crossings:
            crossings[max(x, y)] += 1
        end += 1
    low = [x for x, c in crossings.items() if c < u]
    a, b = (low[0], low[-1]) if len(low) >= 2 else (left, left)
    fringe = word[left:a] + word[b:right]
    for x in range(left, right):
        if a <= x < b:
            continue
        special = {low[0] - 1, low[-1]} if low else set()
        if x not in special:
            assert crossings[x] >= u and crossings[x + 1] >= u
            leaves = sum(a0[1] == x and a1[1] != x for a0, a1, *_ in path[:end])
            assert leaves >= u - 1
    slices = []
    for i in range(end):
        if not a <= positions[i] < b:
            continue
        if slices and slices[-1][1] == i:
            slices[-1][1] += 1
        else:
            slices.append([i, i + 1])
    final_inside = bool(
        slices and slices[-1][1] == end and end < n and a <= positions[end] < b
    )
    trimmed = bool(slices and slices[-1][1] < end and sum(bits) <= 1)
    snap = tuple(bits[a - left : b - left]) if sum(bits) <= 1 else None
    seq = tuple((path[i][0], path[j - 1][1]) for i, j in slices)
    return (a, b, fringe, final_inside, seq, snap), slices, end, trimmed


cases = multi = diffdur = split = fringe = advsplit = advcross = keptdense = 0
lostPhase = lostSparse = 0
for mode, u in product((0, 1), (2, 3)):
    tests = []
    index = [defaultdict(list) for _ in range(3)]
    omitted = [[{}, {}] for _ in range(3)]
    for x in product((0, 1), repeat=9):
        for tick in [0, 1, 2, 4, 5, 8, 10, 12, 14, 16, 19, 22, 27, 30]:
            path = make(x, tick, mode)
            assert valid(x, path)
            info = []
            for T in range(3):
                key, parts, stop, tr = record(T, x, path, u)
                info.append((key, parts, stop, tr))
                index[T][key].append((x, path))
                a, b, fr, flag, ports, snap = key
                weakkeys = [
                    (a, b, fr, flag, tuple((a0[:2], a1[:2]) for a0, a1 in ports), snap),
                    key[:-1],
                ]
                for which, wk in enumerate(weakkeys):
                    before = omitted[T][which].setdefault(wk, (x, path))
                    v, other = before
                    test = path.copy()
                    for i, j in parts:
                        test[i:j] = other[i:j]
                    if not valid(
                        x[: 3 * T] + v[3 * T : 3 * T + 3] + x[3 * T + 3 :], test
                    ):
                        if which == 0:
                            lostPhase += 1
                        if which == 1:
                            lostSparse += 1
            tests.append((x, path, info))
    for x, path, info in tests:
        out = []
        steps = path.copy()
        changed = 0
        for T, (key, parts, stop, tr) in enumerate(info):
            opts = index[T][key]
            first, last = opts[0], opts[-1]
            src, donor = (
                first if first[0][3 * T : 3 * T + 3] != x[3 * T : 3 * T + 3] else last
            )
            portion = src[3 * T : 3 * T + 3]
            out += portion
            changed += portion != x[3 * T : 3 * T + 3]
            for i, j in parts:
                steps[i:j] = donor[i:j]
            split += key[3]
            fringe += tr
            keptdense += key[-1] is None
            if key[3] and 0 < stop < n:
                advsplit += path[stop - 1][0][-1] != path[stop - 1][1][-1]
        assert valid(out, steps)
        assert all(path[i][0][:2] == steps[i][0][:2] for i in range(n))
        cases += 1
        multi += changed >= 2
        diffdur += sum(r[-1] for r in steps) != sum(r[-1] for r in path)
        advcross += any(a[1] // W != b[1] // W and a[-1] != b[-1] for a, b, *_ in steps)
print("mixtures, multiple changed tiles, changed durations", cases, multi, diffdur)
print(
    "splits, trimmed through fringe, advance at split, advance on crossing, dense",
    split,
    fringe,
    advsplit,
    advcross,
    keptdense,
)
print("bad without phase or snapshot", lostPhase, lostSparse)
assert (
    min(
        cases,
        multi,
        diffdur,
        split,
        fringe,
        advsplit,
        advcross,
        keptdense,
        lostPhase,
        lostSparse,
    )
    > 0
)
