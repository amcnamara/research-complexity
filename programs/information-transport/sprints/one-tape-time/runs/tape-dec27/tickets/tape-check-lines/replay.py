"""Local record replay on a finite machine for 8-bit seeds and four slots."""
from collections import defaultdict
from itertools import product
from math import prod

M = 8
N = 32
CHUNKS = tuple((j+i, j+i+1) for j in range(0, N, M) for i in (0, 2))
K = 2
END = 2


def word(u):
    table = []
    for a, s in product((0, 1), repeat=2):
        indexes = [(v ^ s ^ (a & y))*2+y for v, y in product((0, 1), repeat=2)]
        table.extend(u[i] for i in indexes + list(range(4, 8)))
    return bytes(table)


def direction(x):
    return int(x > 0)-int(x < 0)


def run(z, layout):
    # The head is known to the small finite control by relative movement.
    # Fixed lengths are for the replay only. No clock or coordinate sensor.
    tape = {i: int(i % 3 == 0) for i in range(-5, 6)}
    init = sum(tape.values()) % 2
    log = []
    cursor = head = 0
    q = ('read', 0)

    def step(next_q, move=0, advance=False, toggle=False):
        nonlocal head, cursor, q
        assert -1 <= move <= 1
        if toggle:
            tape[head] ^= 1
        cursor += int(advance)
        log.append((q, head, cursor-int(advance), next_q, head+move, cursor, toggle))
        head += move
        q = next_q

    # A fixed itinerary, with data-dependent holds and excursions.
    for i, bit in enumerate(z):
        assert q == ('read', i) and layout[i] == head and cursor == i
        if bit and i % M == M-1:
            step(('return', i), 1)
            step(('use', i), -1)
        elif bit:
            step(('use', i))
        goal = layout[i+1] if i+1 < N else -5
        delta = goal-layout[i]
        while True:
            motion = direction(delta)
            delta -= motion
            if delta:
                nxt = ('walk', i+1, delta)
            elif i+1 == N:
                nxt = ('scan', -5, init)
            else:
                nxt = ('read', i+1)
            active = q[0] in ('read', 'use')
            step(nxt, motion, advance=active, toggle=active and bit == 1)
            if not delta:
                break
    assert cursor == N
    # Only one answer, after checking total parity on the marker.
    for j in range(-5, 6):
        assert head == j and q[:2] == ('scan', j)
        acc = q[2] ^ tape[j]
        if j == 5:
            step(('halt', int(acc == 0)))
        else:
            step(('scan', j+1, acc), 1)
    return q[1], log


def windows(log, w, offset):
    tile = lambda h: (h+offset)//w
    advance = {a: i for i, (_, _, a, _, _, b, _) in enumerate(log) if b > a}
    owner = [tile(item[1]) for item in log]
    crosses = {i for i, event in enumerate(log) if owner[i] != tile(event[4])}
    good = defaultdict(list)
    for first, last in CHUNKS:
        a, b = advance[first], advance[last]
        if owner[a] == owner[b]:
            good[owner[a]].append(b)
        else:
            assert any(i in crosses for i in range(a, b))
    assert len(CHUNKS) <= len(crosses) + sum(map(len, good.values()))
    groups, batch, marks, size = [], [], set(), 0
    for t, ends in sorted(good.items()):
        if len(ends) >= K:
            for j, i in enumerate(ends[K-1::K]):
                marks.add(i)
                groups.append(((t, j),))
        else:
            batch.append((t, 0))
            size += len(ends)
            if size >= K:
                groups.append(tuple(batch))
                batch, size = [], 0
    assert len(CHUNKS) <= len(crosses) + 2*K*len(groups) + K
    # Return visits in reference order. Update old cells before taking
    # any snapshot, including when crossing at the same time.
    state = defaultdict(int)
    tape = {i: int(i % 3 == 0) for i in range(-5, 6)}
    contents = lambda t: tuple(tape.get(t*w-offset+i, 0) for i in range(w))
    visits = defaultdict(list)
    sequence = []
    first = 0
    starts = {}
    for i, event in enumerate(log):
        t = owner[i]
        key = (t, state[t])
        starts.setdefault(key, contents(t))
        if event[-1]:
            tape[event[1]] ^= 1
        if i in crosses or i in marks or i == len(log)-1:
            visits[key].append((first, i))
            sequence.append(key)
            first = i+1
        if i in marks:
            state[t] += 1
    assert len(sequence) <= len(crosses)+len(groups)+1
    return groups, visits, starts, crosses, marks, sequence


def records(z, log, w, offset, layout):
    groups, visits, starts, crosses, marks, sequence = windows(log, w, offset)
    front = z+bytes([END])
    records = []
    for group in groups:
        patterns = []
        items = []
        for key in group:
            t, j = key
            boundary = []
            for start, end in visits[key]:
                q, h, i = log[start][:3]
                new, pos, b = log[end][3:6]
                patterns.extend(range(i, b))
                boundary.append((q, h, i, front[i], new, pos, b, front[b],
                                 end in marks, end in crosses))
            outgoing = starts[t, j+1] if visits[key][-1][1] in marks else None
            items.append((key, starts[key] if j or outgoing is not None else None,
                          outgoing, tuple(boundary)))
        indexes = tuple(sorted(patterns))
        assert len(indexes) == len(set(indexes))
        assert sum(a in indexes and b in indexes for a, b in CHUNKS) >= K
        assert len({layout[i] for i in indexes}) >= M//8
        key = (w, offset, tuple(items))
        records.append((key, indexes, tuple(z[i] for i in indexes)))
    total = sum(len(result[1]) for result in records)
    assert total == len(set().union(*(r[1] for r in records)))
    flags = {key: n for n, group in enumerate(groups) for key in group}
    names = [flags[key] for key in sequence if key in flags]
    interleaved = any(names[i] == names[j] != names[i+1] for i in range(len(names)-2)
                      for j in range(i+2, len(names)))
    return records, bool(crosses & marks), interleaved, len(crosses)


def run_layout(targets):
    assert targets[0] == 0
    origins = word(tuple(range(M)))
    words = {word(bits) for bits in product((0, 1), repeat=M)}
    assert len(words) == 1 << M
    trials = simultaneous = woven = multi = unequal = changed = mixes = 0
    seen = set()
    for w in range(1, 4):
        by_record = defaultdict(dict)
        indexes = {}
        runs = []
        for z in sorted(words):
            accepted, log = run(z, targets)
            assert accepted
            crossings = 0
            for u in range(w):
                results, both, interleave, c = records(z, log, w, u, origins)
                for key, idx, pat in results:
                    assert indexes.setdefault(key, idx) == idx
                    by_record[key].setdefault(pat, set()).add(len(log))
                runs.append((z, results))
                simultaneous += both
                woven += interleave
                trials += 1
                crossings += c
            assert crossings == sum(abs(step[1]-step[4]) for step in log)
        for choices in by_record.values():
            unequal += int(len(choices) > 1 and len(set.union(*choices.values())) > 1)
        for z, results in runs:
            menus = [by_record[key] for key, _, _ in results]
            multi += int(sum(len(menu) > 1 for menu in menus) >= 2)
            count = 0
            for selected in product(*menus):
                mixed = list(z)
                for (_, idx, _), pat in zip(results, selected):
                    for i, b in zip(idx, pat):
                        mixed[i] = b
                mixed = bytes(mixed)
                if mixed not in seen:
                    assert run(mixed, targets)[0]
                    seen.add(mixed)
                mixes += 1
                count += 1
                changed += int(mixed not in words)
            assert count == prod(map(len, menus))
    return trials, simultaneous, woven, multi, unequal, mixes, changed, len(seen-words)


def early(z):
    # Compare bits 1 and 2. Advance past 0 and 1 on tile zero, then
    # hold 2 while crossing to tile one. All work cells stay unchanged.
    cursor = head = 0
    entry = ('start', head, cursor, z[cursor])
    cursor += 1
    saved = z[cursor]
    cursor += 1
    verdict = int(saved == z[cursor])
    head += 1
    leaving = (verdict, head, cursor)
    first = (entry, leaving, z[cursor])
    # One empty visit holding the same symbol, then an early decision.
    head += 1
    old_moves = head
    while cursor < len(z):
        cursor += 1
    assert old_moves == head == 2
    return verdict, first


def check_boundary():
    accepted = {}
    for z in product((0, 1), repeat=5):
        answer, record = early(z)
        assert answer == (z[1] == z[2])
        if answer:
            accepted[z] = record
    matched = unsafe = failures = 0
    for donor, ref in product(accepted, repeat=2):
        if accepted[donor][:-1] != accepted[ref][:-1]:
            continue
        answer, _ = early(donor[:2]+ref[2:])
        unsafe += 1
        failures += 1-answer
        if accepted[donor] == accepted[ref]:
            assert answer
            matched += 1
    assert (matched, unsafe, failures) == (64, 128, 64)
    print('early verdict: full matches, matches omitting exit symbol, failures',
          matched, unsafe, failures)


def main():
    check_boundary()
    rows = []
    # Target relative work cell for each data bit. The final four positions
    # of each slot are unmarked but still part of the group patterns.
    for positions in ((0, 1, 0, 1, 0, 1, 0, 1),
                      (0, 2, -2, 0, 3, 2, 0, -2),
                      (0, 2, 1, -1, 3, -2, 4, -3)):
        route = tuple(x for j in range(4) for x in
                      (positions[2*j],)*2 + (positions[2*j+1],)*6)
        rows.append(run_layout(route))
    # A fourth route splits some grid chunks.
    rows.append(run_layout(tuple([0, 1, 1, 1, 2, 2, 2, 2, -1, -1, 2, 2, 0, 0, 0, 0]*2)))
    assert all(map(sum, zip(*rows)))
    print('runs, cut and crossing, interleaved, multi, unequal, mixes, off-source, distinct off-source')
    for row in rows:
        print(row)
    print('sum across layouts', tuple(map(sum, zip(*rows))))


if __name__ == '__main__':
    main()
