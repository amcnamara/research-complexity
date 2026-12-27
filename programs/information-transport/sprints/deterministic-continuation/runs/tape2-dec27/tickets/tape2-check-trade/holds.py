"""Cross-tile holds and index-dependent stops, outside the size regime.

The finite control is specialized to 32 input bits and a zero prefix.
It writes a complete copy of the suffix, which an unobserved final sweep
can read to decide by the exact three-gate catalogue. The stops below
are observers. All moves and reads up to them are simulated locally.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

tables = run_path(str(Path(__file__).resolve().parents[4] / "control.py"))["tables"]
B = 16
# tile width, read threshold, later threshold, positions causing a hold
SPECS = [(4, 25, 11, (0, 4, 8, 12)), (6, 27, 14, (0, 6, 12)),
         (5, 12, 7, (5, 10))]
INTERVALS = tuple(range(0, B, 2))


def observe(w, spec):
    width, read_cap, later_cap, flags = spec
    # Before inspecting letter i the head is one cell to its left.
    x, i, stage = -1, 0, "inspect"
    tape = {}
    moves = [0, 0]
    visits = []
    owner = {}
    later = Counter()

    def port():
        return x, i, stage, (w >> i) & 1 if i < B else 2

    while True:
        src = port()
        tile, phase = x//width, int(i == B)
        before = x
        if stage == "inspect":
            if i in flags and src[-1]:
                x -= 1
                stage = "back"
            else:
                x += 1
                stage = "copy"
        elif stage == "back":
            x += 1
            stage = "ready"
        elif stage == "ready":
            x += 1
            stage = "copy"
        elif stage == "copy":
            assert i == x
            tape[x] = src[-1]
            owner[i] = tile
            i += 1
            if i == B:
                x += 1
                stage = "scan"
            else:
                stage = "inspect"
        elif stage == "scan":
            assert i == B and 0 < x <= B
            if x in (7, 11) and tape[x]:
                x += 1
                stage = "return"
            else:
                x -= 1
        elif stage == "return":
            x -= 1
            stage = "pass"
        else:
            assert stage == "pass"
            x -= 1
            stage = "scan"

        step = abs(x-before)
        assert step <= 1
        moves[phase] += step
        if phase:
            later[tile] += step
        key = tile, phase
        if not visits or visits[-1][0] != key:
            visits.append([key, src, port(), step])
        else:
            assert visits[-1][2] == src
            visits[-1][2] = port()
            visits[-1][3] += step
        if moves[0] == read_cap or moves[1] == later_cap:
            break
    return (tuple(moves), port(), owner, visits, later)


def describe(views, start, protect):
    target = {start, start+1}
    side, used, fields = set(), set(), []
    for k, (moves, end, owner, visits, later) in enumerate(views):
        cut = end[1]
        if cut in target:
            return None
        if cut < start:
            fields.append(None)
            continue
        tile = owner[start]
        if owner[start+1] != tile:
            return None
        used.add((k, tile))
        side.update(p for p, group in owner.items() if group == tile and p not in target)
        history = []
        for (g, phase), a, b, cost in visits:
            if g == tile:
                history.append((phase, a if protect else a[:-1],
                                b if protect else b[:-1], None if phase else cost))
        # Keep terminal information, including any exposed stop symbol,
        # even in the weakened experiment.
        fields.append((tile, end, moves[0] == SPECS[k][1], tuple(history), later[tile]))
    return (start, tuple(fields), tuple(sorted(side))), used


def costs(views):
    return tuple(v[0] for v in views)


def replace(w, start, bits):
    return (w & ~(3 << start)) | (bits << start)


def test(yes, protect):
    base = {w: tuple(observe(w, spec) for spec in SPECS) for w in sorted(yes)}
    patterns = defaultdict(set)
    labels = defaultdict(dict)
    for w, views in base.items():
        for start in INTERVALS:
            info = describe(views, start, protect)
            if info is None:
                continue
            fields, used = info
            label = (fields, tuple((w >> p) & 1 for p in fields[-1]))
            labels[w][start] = label, used
            patterns[label].add((w >> start) & 3)
    # For positions 0,1 a unique witness survives only when the entry
    # letters are dropped. It matches every required side position.
    witness = {v for v in yes if v & 3 == 3 and 0 in labels[v]
               and labels[v][0][0] == labels[0][0][0]}
    assert witness == (set() if protect else {0x303})
    assert 3 not in yes
    count = Counter()
    first = None
    for w, choices in labels.items():
        for a, b in combinations(choices, 2):
            key, tiles = choices[a]
            other, others = choices[b]
            if tiles & others:
                continue
            for va, vb in product(sorted(patterns[key]), sorted(patterns[other])):
                v = replace(replace(w, a, va), b, vb)
                if v == w:
                    continue
                new = tuple(observe(v, spec) for spec in SPECS)
                count["changed"] += 1
                count["NO"] += v not in yes
                count["both changed"] += (w >> a & 3) != va and (w >> b & 3) != vb
                count["arrival tie"] += costs(base[w])[0][0] == SPECS[0][1]
                count["stopped on hold"] += base[w][2][1][2] in ("back", "ready")
                if costs(base[w]) != costs(new):
                    count["unequal"] += 1
                    if v not in yes and first is None:
                        first = w, v, a, b, costs(base[w]), costs(new)
                else:
                    assert all(old[1] == replay[1] for old, replay in zip(base[w], new))
    print("Held letters" if protect else "Suppressed", dict(count))
    if protect:
        assert not count["unequal"] and count["NO"] == 779 and count["both changed"] == 93
        assert count["arrival tie"] == 92 and count["stopped on hold"] == 246
    else:
        print("First change to NO with different charges", first)
        assert count["unequal"] == 902
        assert first == (0, 3, 0, 6, ((17, 11), (17, 14), (12, 0)),
                         ((19, 11), (19, 14), (12, 0)))


if __name__ == "__main__":
    all_words = tables(5, 3)
    yes = {x >> B for x in all_words if not x & ((1 << B)-1)}
    assert (len(all_words), len(yes)) == (872, 90)
    test(yes, True)
    test(yes, False)
