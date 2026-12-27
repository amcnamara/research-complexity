"""Small joint exchanges on exact tables, with real suffix trajectories.

One half of the table is zero. A correctness fallback can sweep the
retained suffix and test the finite catalogue in the control. The fixed
schedules below stop earlier. Each read has its own track on a repeated
cell. An extra unit excursion depends on the input and the earlier track.
"""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

tables = run_path(str(Path(__file__).resolve().parents[4] / "control.py"))["tables"]
B, WIDTH = 64, 8
INTERVALS = tuple(range(B // WIDTH))
STRAIGHT = tuple(range(B))
FOLD = tuple(range(B//2)) + tuple(reversed(range(B//2)))


def data(w, j):
    return w[j*WIDTH:(j+1)*WIDTH]


def trace(w, route, read_limit, after_limit):
    tape = defaultdict(list)
    ports = []
    phase = 0
    cursor = pos = steps = 0
    stage = "scan"

    def port():
        return pos, phase, cursor, stage, w[cursor] if cursor < B else None

    def step(dest, tag, take=False):
        nonlocal pos, stage, cursor, phase, steps
        before = port()
        move = abs(pos-dest)
        assert move <= 1
        pos, stage = dest, tag
        if take:
            cursor += 1
            if cursor == B:
                phase, stage = 1, ("sweep", 1 if pos == 0 else -1)
                steps = 0
        if before[1] == phase:
            steps += move
        ports.append((before, port(), move))

    # All extra excursions stay inside one tile.
    for i, p in enumerate(route):
        assert pos == p == route[cursor]
        older = tape[p][0] if tape[p] else 0
        if (p % WIDTH in (1, 2, 4, 5, 6)) and (w[i] ^ older):
            step(p+1, "return")
            if steps == read_limit:
                break
            step(p, "save")
            if steps == read_limit:
                break
        tape[p].append(w[i])
        step(route[i+1] if i+1 < B else p, "scan", True)
        if phase == 0 and steps == read_limit:
            break

    if phase:
        assert cursor == B and read_limit > 3*B
        # Fixed sweep direction, reversing at the two ends. It reads
        # either a single retained track or both tracks on the fold.
        limit = max(route)
        direction = 1 if pos == 0 else -1
        assert stage == ("sweep", direction)
        while steps < after_limit:
            p = pos
            if p % WIDTH in (2, 3, 5) and sum(tape[p]) % 2:
                step(p+1, ("back", direction))
                if steps == after_limit:
                    break
                step(p, ("go", direction))
                if steps == after_limit:
                    break
            if p+direction not in range(limit+1):
                direction = -direction
            step(p+direction, ("sweep", direction))
    # Encode maximal visits, split at the marker. Post-marker
    # movements are summed per tile and pre-marker moves per visit.
    starts = [0]
    for k in range(1, len(ports)):
        assert ports[k-1][1] == ports[k][0]
        u, v = ports[k-1][0], ports[k][0]
        if (u[0]//WIDTH, u[1]) != (v[0]//WIDTH, v[1]):
            starts.append(k)
    visits, consumed = defaultdict(list), defaultdict(set)
    totals = [0, 0]
    later = defaultdict(int)
    for a, b in zip(starts, starts[1:]+[len(ports)]):
        src, end = ports[a][0], ports[b-1][1]
        group = src[0]//WIDTH
        moves = sum(entry[2] for entry in ports[a:b])
        totals[src[1]] += moves
        if src[1] == 1:
            later[group] += moves
        visits[group].append((src, end, moves if src[1] == 0 else None))
        consumed[group].update(range(src[2], end[2]))
    assert totals[phase] == (after_limit if phase else read_limit)
    records = {g: (tuple(history), later[g], port())
               for g, history in visits.items()}
    return tuple(totals), cursor, records, consumed


def test(yes):
    scans = ((STRAIGHT, 4*B, 91), (FOLD, 4*B, 61), (FOLD, 19, 0))
    base = {w: [trace(w, *args) for args in scans] for w in yes}
    labels, classes = {}, defaultdict(dict)
    for w, views in base.items():
        by_interval = {}
        for j in INTERVALS:
            target = set(range(j*WIDTH, (j+1)*WIDTH))
            if any(cut in target for _, cut, _, _ in views):
                continue
            key, side, owners = [], set(), set()
            for machine, (_, cut, records, consumed) in enumerate(views):
                if min(target) > cut:
                    key.append(None)
                    continue
                group, = [g for g, covered in consumed.items() if target <= covered]
                owners.add((machine, group))
                side.update(consumed[group]-target)
                key.append((group, records[group]))
            label = (j, tuple(key), tuple(w[p] for p in sorted(side)))
            classes[label][data(w, j)] = w
            by_interval[j] = (label, owners)
        labels[w] = by_interval

    count = changed = twice = negatives = holds = 0
    for w, view in base.items():
        for i, j in combinations(labels[w], 2):
            li, ai = labels[w][i]
            lj, aj = labels[w][j]
            if ai & aj:
                continue
            for u, v in product(classes[li], classes[lj]):
                count += 1
                if u == data(w, i) and v == data(w, j):
                    continue
                bits = list(w)
                bits[i*WIDTH:(i+1)*WIDTH] = u
                bits[j*WIDTH:(j+1)*WIDTH] = v
                z = tuple(bits)
                for seen, args in zip(view, scans):
                    assert trace(z, *args) == seen
                changed += 1
                twice += u != data(w, i) and v != data(w, j)
                negatives += z not in yes
                holds += next(iter(view[2][2].values()))[-1][3] in ("return", "save")
    print("pairs of intervals and choices, changed, changed both, NO, stopped holds",
          count, changed, twice, negatives, holds)
    assert negatives and twice and holds

    # Remove the agreement on other inputs of the same touched tiles.
    weak = defaultdict(dict)
    for w, info in labels.items():
        for j, (label, _) in info.items():
            weak[label[:2]][data(w, j)] = w
    fails = 0
    for w, info in labels.items():
        for j, (label, _) in info.items():
            for u in weak[label[:2]].keys() - classes[label].keys():
                z = w[:j*WIDTH] + u + w[(j+1)*WIDTH:]
                fails += any(trace(z, *args) != view for args, view in zip(scans, base[w]))
    print("failed isolated replacements without side agreement", fails)
    assert fails


if __name__ == "__main__":
    all_yes = tables(7, 4)
    suffix = {tuple((w >> i) & 1 for i in range(B, 2*B))
              for w in all_yes if w % (1 << B) == 0}
    print("all YES, zero-prefix YES", len(all_yes), len(suffix))
    test(suffix)
