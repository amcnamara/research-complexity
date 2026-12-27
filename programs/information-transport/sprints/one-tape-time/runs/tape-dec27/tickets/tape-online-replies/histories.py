"""Finite audit of (7) on alternating visits with fixed ordinary fields.

Inputs are two small private strings. A visit can use its own earlier replies.
Only the analyst sees the pending buffer and the logs. The task here is to
check sets of histories, with no target function to recognize.
"""
from collections import Counter, defaultdict
from itertools import product


def equality(word):
    m = len(word) // 2
    return int(word[:m] == word[m:])


def irregular(word):
    # A second fixed table, non-symmetric even on two-bit words.
    return int(sum((i + 1) * int(x) for i, x in enumerate(word)) % 5 in (1, 3))


def local(bits):
    # Many repeated local submissions, empty submissions and varying pauses.
    for _ in range(3 + int(bits[2:], 2) * 5):
        yield "wait"
        yield "send"
        yield bits[3:] * 2
        yield "send"


def visits(x, y, tail, split_stop):
    # Each yield is a visit. Private state is B's remembered first reply.
    # Fixed control supplies the phase. No branching on buffer metadata.
    yield 0, (*local(x), x[:2])
    first = yield 1, (y[:2], "send", *local(y))
    yield 0, (x[:2],)
    second = yield 1, (y[:2], "send", *local(y),
                       y[:1 + first[0]])
    assert first[0] == second[0]
    if x[2] == "1":
        yield 0, ("send", *local(x), x[3])
    else:
        yield 0, ("wait", x[3])
    yield 1, (y[3] * int(y[4]), "wait")
    if tail:
        yield 0, (x[4], "send", *local(x), x * (5 + int(x[3])))
    else:
        yield 0, (x[4], "wait")
    # A fixed prefix stop can separate A and B, or split B's last visit.
    if split_stop:
        yield 1, (y[4],)
    else:
        yield 1, (y[4], *(("send", *local(y)) if not tail else ("wait",)))
    if split_stop:
        yield 1, (("send", *local(y)) if not tail else ("wait",))


def record(x, y, tail, split_stop, oracle, stats):
    gen = visits(x, y, tail, split_stop)
    cut = []
    incoming = None
    calls = []
    pending = []
    history = [[], []]
    while True:
        try:
            side, actions = gen.send(incoming)
        except StopIteration:
            break
        incoming = []
        for op in actions:
            if op == "send":
                word = "".join(b for _, b in pending)
                reply = oracle(word)
                assert len(word) <= 8
                calls.append((pending, reply))
                pending = []
                incoming.append(reply)
            elif op != "wait":
                pending.extend((side, b) for b in op)
        history[side].append((actions, tuple(incoming)))
        cut.append((len(calls), len(pending)))
    cut.pop()  # No junction at halt.
    if tail:
        assert len(pending) > 8
        stats["overlong abandoned tails"] += 1
    else:
        assert not pending
    states = []
    names = []
    prev = None
    for idx, cursor in cut:
        same = prev == idx
        if not cursor:
            states.append(("empty",))
        elif idx == len(calls):
            states.append(("tail", same))
        else:
            slots, reply = calls[idx]
            states.append(("live", same, cursor, len(slots), reply))
            if not same:
                names.append(idx)
        prev = idx if cursor else None
    # Derive coordinate ownership from only cursors, flags and visit owners.
    owners = [0, 1, 0, 1, 0, 1, 0, 1] + [1] * split_stop
    layout = []
    for j, state in enumerate(states):
        if state[0] == "live":
            _, same, k, m, reply = state
            if not same:
                layout.append(([], m, reply))
            positions, total, bit = layout[-1]
            assert (m, reply) == (total, bit) and len(positions) <= k
            positions.extend([owners[j]] * (k - len(positions)))
            if j + 1 == len(states) or states[j+1][:2] != ("live", True):
                positions.extend([owners[j+1]] * (m - k))
    assert len(layout) == len(names)
    fragments = [[], []]
    for idx, (positions, m, reply) in zip(names, layout):
        slots, actual = calls[idx]
        assert actual == reply and positions == [s for s, b in slots]
        for side in (0, 1):
            fragments[side].append("".join(b for s, b in slots if s == side))
    assert calls[names[0]] == calls[names[1]]
    stats["paths"] += 1
    stats["submitted names"] += len(names)
    stats["local submits"] += len(calls) - len(names)
    stats["largest local count"] = max(stats["largest local count"],
                                       len(calls) - len(names))
    return tuple(states), layout, history, fragments


def audit(oracle, tail, split_stop, stats):
    buckets = defaultdict(dict)
    inputs = ["".join(x) for x in product("01", repeat=5)]
    for x, y in product(inputs, repeat=2):
        key, layout, hist, fragments = record(x, y, tail, split_stop, oracle, stats)
        buckets[key][x, y] = layout, hist, fragments
    for key, records in buckets.items():
        seen = [{}, {}]
        shape = next(iter(records.values()))[0]
        for pair, (layout, hist, frag) in records.items():
            assert shape == layout
            for s, bits in enumerate(pair):
                datum = hist[s], frag[s]
                assert seen[s].setdefault(bits, datum) == datum
        stats["classes"] += 1
        for x, y in product(*seen):
            f = seen[0][x][1], seen[1][y][1]
            failures = []
            for i, (positions, m, reply) in enumerate(shape):
                it = iter(f[0][i]), iter(f[1][i])
                word = "".join(next(it[s]) for s in positions)
                assert len(word) == m and all(next(t, None) is None for t in it)
                if oracle(word) != reply:
                    failures.append(reply)
            assert ((x, y) in records) == (not failures)
            stats["Cartesian pairs tested"] += 1
            stats["excluded by constraints"] += bool(failures)
            stats["incorrectly admitted if NO ignored"] += set(failures) == {0}
            stats["incorrectly admitted if YES ignored"] += set(failures) == {1}


if __name__ == "__main__":
    stats = Counter()
    for args in product((equality, irregular), (False, True), (False, True)):
        audit(*args, stats)
    assert min(stats["incorrectly admitted if NO ignored"], stats["incorrectly admitted if YES ignored"]) > 0
    # Two handovers after writing 0, before final submit. The middle visit
    # can either pass through or submit 0 and write another 0. Without the
    # continuation flag the two descriptions below coincide.
    fields = (1, 1, equality("0"))
    traces = {((False, *fields), (same, *fields)) for same in (False, True)}
    assert len(traces) == 2 and len({(x[1:], y[1:]) for x, y in traces}) == 1
    for key, count in sorted(stats.items()):
        print(f"{key}: {count}")
