"""Finite tests of simultaneous replacement. No MCSP decision routine."""
from collections import Counter, defaultdict
from itertools import product


def words(size):
    return product(range(2), repeat=size)


def raw_step(block, state, head, tape):
    # Deterministic machine with a pause, rescan of a letter, and a local write.
    before = tape.copy()
    entered = head
    start = state
    lo = hi = head
    for bit in block:
        if bit != state:
            tape[head] ^= state
            head += 1 if bit else -1
            lo, hi = min(head, lo), max(head, hi)
        state ^= tape[head]
        tape[head] = bit
        head += 1 if state else -1
        lo, hi = min(head, lo), max(head, hi)
    record = (start, state, entered-lo, head-lo, tuple(before[lo:hi+1]),
              tuple(tape[lo:hi+1]))
    return state, head, record


def raw(blocks):
    middle = 2 * sum(map(len, blocks))
    state = 0
    tape = [0] * (2 * middle + 1)
    head = middle
    trace = []
    for block in blocks:
        state, head, rec = raw_step(block, state, head, tape)
        trace.append(rec)
    return trace, (state, head, tape)


def raw_trials(log):
    reps = {}
    width = 5
    for word in words(width * 3):
        blocks = [word[i:i+width] for i in range(0, len(word), width)]
        trace, out = raw(blocks)
        chosen = [reps.setdefault(rec, block) for rec, block in zip(trace, blocks)]
        assert raw(chosen) == (trace, out)
        log["streams"] += 1
        log["stream_changes"] += sum(a != b for a, b in zip(blocks, chosen))


def visit(block, entry, reverse):
    # Scan one physical copy, writing as we go. Next visit sees those writes.
    state, leftwards = entry
    row = list(block)
    indices = range(len(row))
    if leftwards != reverse:
        indices = reversed(indices)
    for i in indices:
        state, row[i] = state ^ row[i], state
    return tuple(row), state


def scan(blocks):
    # Outside start and halt. Copies may be in a different order and reversed.
    layout = [(0, False), (1, True), (1, False), (0, True)]
    tape = [blocks[i] for i, _ in layout]
    history = [[] for _ in layout]
    state = 0
    for direction in (False, True, False):
        order = range(len(layout))
        for j in reversed(order) if direction else order:
            entry = state, direction
            tape[j], state = visit(tape[j], entry, layout[j][1])
            history[j].append((entry, state))
    profile = [[] for _ in blocks]
    for (i, reverse), visits in zip(layout, history):
        profile[i].append((reverse, tuple(visits)))
    return tuple(map(tuple, profile)), state


def can_replay(block, record):
    for reverse, visits in record:
        tape = block
        for entry, expected in visits:
            tape, state = visit(tape, entry, reverse)
            if state != expected:
                return False
    return True


def strip_trials(log):
    reps = {}
    width = 6
    pool = list(words(width))
    for blocks in product(pool, repeat=2):
        trace, out = scan(blocks)
        for pins in ((), (0,), (2, 5)):
            replacements = []
            for block, record in zip(blocks, trace):
                kept = tuple((i, block[i]) for i in pins)
                key = record, sum(block), kept
                if key not in reps:
                    choices = [x for x in pool if all(x[i] == b for i, b in kept)
                               and can_replay(x, record)]
                    log["need_weights"] += int(sum(choices[0]) != sum(block))
                    reps[key] = next(x for x in choices if sum(x) == sum(block))
                replacements.append(reps[key])
            assert scan(replacements) == (trace, out)
            for a, b in zip(blocks, replacements):
                assert sum(a) == sum(b) and all(a[i] == b[i] for i in pins)
                log["strip_changes"] += int(a != b)
            log["strips"] += 1


def grids(log):
    for q in (8, 16, 32, 64, 128, 256):
        for w in (2, 4, 8, 16, 32):
            if w > q:
                continue
            owners = defaultdict(list)
            for shift in range(w):
                seen = set()
                for start in range(shift, q, w):
                    cells = {(start + i) % q for i in range(w)}
                    assert not seen.intersection(cells)
                    seen.update(cells)
                    if 0 < start and start + w < q:
                        owners[start].append(shift)
                        owners[start+w].append(shift)
                assert len(seen) == q
            assert all(0 < j < q and 1 <= len(seq) <= 2 and set(seq) == {j % w}
                       for j, seq in owners.items())
            log["grids"] += 1


if __name__ == "__main__":
    results = Counter()
    raw_trials(results)
    strip_trials(results)
    grids(results)
    assert all(results[k] > 0 for k in ("strip_changes", "stream_changes", "need_weights"))
    print(dict(sorted(results.items())))
