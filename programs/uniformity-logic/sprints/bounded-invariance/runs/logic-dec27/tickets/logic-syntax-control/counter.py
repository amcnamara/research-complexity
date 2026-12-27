"""A deterministic binary two-head instruction table and finite controls."""
from itertools import product

SYMBOLS = "<01>"
BITS = "01"
START, STOP = "start", "reject"
PLUS, COPY = "+", "="


def machine(r):
    """An entry gives (next state, trailer advance, leader advance)."""
    assert r >= 2
    states = {START, STOP, PLUS, COPY}
    states.update(("Z", j) for j in range(1, r + 1))
    states.update((mode, j) for mode in "GWPEC" for j in range(1, r))
    assert len(states) == 6 * r - 1
    end = {"G": ("Z", r), "W": PLUS, "P": STOP, "E": COPY, "C": PLUS}
    reject = STOP, 0, 0

    def rule(s, x, y):
        if s == START:
            return (("Z", r), 1, 1) if x == y == "<" else reject
        if x not in BITS or y not in BITS:
            return reject
        if s in (COPY, PLUS):
            left = r - 1
            first = ({"01": "G", "11": "W", "10": "P"} if s == PLUS
                     else {"00": "C", "11": "E"})
            mode = first.get(x + y)
        else:
            mode, remaining = s
            left = remaining - 1
            if mode == "Z":
                if y != "0":
                    return reject
                return (("Z", left) if left else PLUS), 0, 1
            if mode == "W":
                if x + y != "10":
                    return reject
            elif mode == "P":
                mode = {"10": "P", "01": "E"}.get(x + y)
            elif x != y:
                return reject
            elif x == "1":
                mode = "E"
        if mode is None:
            return reject
        return ((mode, left) if left else end[mode]), 1, 1

    table = {(s, x, y): rule(s, x, y)
             for s, x, y in product(states - {STOP}, SYMBOLS, SYMBOLS)}
    assert len(table) == (6 * r - 2) * 16
    assert all(t in states and a in (0, 1) and b in (0, 1)
               and (t == STOP or a + b) for t, a, b in table.values())
    return table


def run(table, w):
    tape = "<" + w + ">"
    t = l = peak = 0
    state = START
    while state != STOP:
        state, dt, dl = table[state, tape[t], tape[l]]
        t, l = t + dt, l + dl
        assert t <= l <= len(w) + 1
        peak = max(peak, l - t)
    return peak


def stream(r, last_width):
    """Independent arithmetic specification, with a growth event per bit."""
    radix = 2**r - 1
    pieces, events = [], []
    step = 0
    for n in range(last_width + 1):
        for value in range(radix**n):
            a = value
            for _ in range(n):
                a, d = divmod(a, radix)
                pieces.append(format(d + 1, f"0{r}b")[::-1])
                step += r
            assert a == 0
            pieces.append("0" * r)
            if value == 0:
                events.extend(range(step + 1, step + r + 1))
            step += r
    w = "".join(pieces)
    assert len(w) == r * sum((n + 1) * radix**n for n in range(last_width + 1))
    return w, events


def digit_tests(r, table):
    # Verify both start modes for all old and new r-bit blocks.
    radix = 2**r - 1
    count = 0
    for initial, x, y in product((PLUS, COPY), range(radix + 1), range(radix + 1)):
        state = initial
        for j in range(r):
            state, dt, dl = table[state, str((x >> j) & 1), str((y >> j) & 1)]
            if state == STOP:
                break
            assert (dt, dl) == (1, 1)
        if initial == COPY:
            expected, successor = x, (PLUS if x == 0 else COPY)
        else:
            expected = x % radix + 1
            successor = ("Z", r) if x == 0 else (PLUS if x == radix else COPY)
        assert state == (successor if y == expected else STOP)
        count += 1
    return count


def main():
    count = sum(digit_tests(r, machine(r)) for r in range(2, 9))
    print(f"Digit tests: {count}")
    trials = mutations = 0
    for r, n in ((2, 4), (3, 3), (4, 2), (5, 1)):
        w, events = stream(r, n)
        table = machine(r)
        assert run(table, w) == (n + 1) * r
        for i, size in enumerate(events, 1):
            assert run(table, w[:size-1]) == i - 1
            assert run(table, w[:size]) == i
            # A single changed bit before or on this growth cannot advance it.
            for j in range(size):
                damaged = w[:j] + str(1 - int(w[j])) + w[j+1:size]
                assert run(table, damaged) < i
                mutations += 1
        for size in range(15):
            limit = sum(t <= size for t in events)
            assert run(table, w[:size]) == limit
            for bits in product(BITS, repeat=size):
                assert run(table, "".join(bits)) <= limit
                trials += 1
        print(f"r={r} states={6*r-1} bits={len(w)} growth positions={events}")
    print(f"All short words: {trials}, single-bit changes: {mutations}")


if __name__ == "__main__":
    main()
