"""Adverse length predicates for the CLOCK tables. No graph input."""
from itertools import product

MODES = ("quarter", "grow", "grow2", "swap", "half", "exchange")


def expected(mode, r, b):
    q = 1 << b
    base = r % (2 if mode in ("half", "exchange") else 4) == 0
    if mode == "grow":
        return base or r % q == 1
    if mode == "grow2":
        return base or r % q in (1, 2)
    return base ^ (mode in ("swap", "exchange") and r % (2*q) in (0, 1))


def table(mode, period=256):
    """Emit simultaneous CLOCK rows. Tapes are input, counter and group marks."""
    rows = []
    states = {"start": 0}

    def add(src, dst, read, write=None, steps=(0, 0, 0)):
        if src not in states:
            states[src] = len(states)
        if dst != "yes" and dst not in states:
            states[dst] = len(states)
        write = read if write is None else write
        triples = sum(([i, j, k+1] for i, j, k in zip(read, write, steps)), [])
        rows.append((states[src], dst, triples))

    # 3 and 4 mark the counter's low digit. Upper digits use 1 and 2.
    for x in (1, 2):
        add("start", "read", (x, 0, 0), (x, 3, 2), (0, 0, 1))
        add("read", "read", (x, 3, 0), (x, 4, 0), (1, 0, 0))
        add("read", "carry", (x, 4, 0), (x, 3, 0), (1, 1, 0))
    for x in (0, 1, 2):
        add("carry", "carry", (x, 2, 0), (x, 1, 0), (0, 1, 0))
        for y in (0, 1):
            add("carry", "rewind", (x, y, 0), (x, 2, 0), (0, -1, 0))
        for y in (1, 2):
            add("rewind", "rewind", (x, y, 0), steps=(0, -1, 0))
        for y in (3, 4):
            add("rewind", "read", (x, y, 0))

    # On the chosen shells the n upper digits give exactly b whole groups.
    for y in (3, 4):
        add("read", 0, (0, y, 0), steps=(0, 1, 0))
    for j in range(period):
        tick = int(j + 1 == period)
        for y in (1, 2):
            add(j, (j+1) % period, (0, y, 0), (0, y, tick), (0, 1, tick))
    add(0, "back", (0, 0, 0), steps=(0, -1, -1))
    for y in (1, 2):
        add("back", "back", (0, y, 1), steps=(0, -1, 0))
    for lo in (0, 1):
        add("back", ("low", lo), (0, 3+lo, 1), steps=(0, 1, -1))
        for bit in (0, 1):
            add(("low", lo), ("rest", lo+2*bit, True),
                (0, 1+bit, 1), steps=(0, 1, -1))
    # Consume precisely the first b digits against b marks. Peek at digit b.
    for lo, clean, bit in product(range(4), (False, True), (0, 1)):
        state = ("rest", lo, clean)
        add(state, ("rest", lo, clean and not bit), (0, 1+bit, 1), steps=(0, 1, -1))
        out = lo % (2 if mode in ("half", "exchange") else 4) == 0
        if mode in ("swap", "exchange"):
            out ^= clean and lo < 2 and not bit
        elif mode == "grow":
            out |= clean and lo == 1
        elif mode == "grow2":
            out |= clean and lo in (1, 2)
        add(state, "yes" if out else "dead", (0, 1+bit, 2))
    states["yes"] = len(states)
    return len(states), [[s, states[d], *f] for s, d, f in rows]


def serialize(spec, target=None):
    count, rows = spec
    raw = [count, 3, 5, len(rows)] + [i for row in rows for i in row]
    length = sum(raw) + len(raw)
    if target is not None:
        assert target >= length
        raw[2] += target - length  # unused alphabet only
    return "".join("1"*i+"0" for i in raw)


def parse(blob):
    assert blob.endswith("0") and set(blob) == {"0", "1"}
    fields = iter(map(len, blob[:-1].split("0")))
    states, tapes, sigma, size = [next(fields) for _ in range(4)]
    assert tapes == 3 and sigma >= 5
    rules = {}
    for _ in range(size):
        s, d = next(fields), next(fields)
        assert s < states-1 and d < states
        triples = [[next(fields) for _ in range(3)] for _ in range(tapes)]
        read, write, moves = map(tuple, zip(*triples))
        assert max(read+write) < sigma and max(moves) <= 2
        assert (s, read) not in rules
        rules[s, read] = (d, write, tuple(i-1 for i in moves))
    assert next(fields, None) is None
    return states-1, rules


def run(parsed, r, after_count=False, pattern=0):
    halt, rules = parsed
    state = 0
    data = [{i: 1 + ((i+pattern) & 1) for i in range(r)} if not after_count else {},
            {}, {}]
    pos = [0, 0, 0]
    if after_count:
        # Supply the exact configuration after scanning a huge unary length.
        state = rules[0, (1, 0, 0)][0]
        data[1] = {j: 1 + int(bit) + 2*(j == 0)
                   for j, bit in enumerate(reversed(bin(r)[2:]))}
        data[2][0] = 2
        pos[2] = 1
    ticks = 0
    while state != halt:
        key = state, tuple(t.get(h, 0) for t, h in zip(data, pos))
        if key not in rules:
            return False, ticks
        state, writes, steps = rules[key]
        for i in range(3):
            data[i][pos[i]] = writes[i]
            pos[i] += steps[i]
            assert pos[i] >= 0
        ticks += 1
        assert ticks <= (0 if after_count else 5*r) + 4*(r.bit_length()+2)
    return True, ticks


def replay():
    sizes, scans, tails = set(), 0, 0
    for mode in MODES:
        spec = table(mode)
        blob = serialize(spec)
        sizes.add((spec[0], len(spec[1]), len(blob)))
        parsed = parse(blob)
        padded = serialize(spec, 1 << 18)
        assert len(padded) == 1 << 18 and parse(padded) == parsed
        for b in (2, 3, 5, 8):
            n = 256*b
            for bit in range(b+2):
                for low in range(4):
                    for r in ((1 << n) + (1 << bit) + low,
                              (1 << (n+1)) - 4 + low):
                        out, _ = run(parsed, r, True)
                        assert out == expected(mode, r, b)
                        tails += 1
        short = parse(serialize(table(mode, 2)))
        for b in (2, 3, 4):
            n = 2*b
            for r in range(1 << n, 2 << n):
                for pattern in (0, 1):
                    out, ticks = run(short, r, pattern=pattern)
                    assert out == expected(mode, r, b) and ticks <= 8*(1 << n)
                    scans += 1
    print("literal (states, rows, bits)", sorted(sizes))
    print("whole short scans", scans, "period-256 post-count runs", tails)


def corruption():
    # Every tuple contains the changed residues. Its separately reported bits
    # can all equal the outputs of the second input within each bit's budget.
    for b in range(2, 9):
        q = 1 << b
        rows = 4*q
        for base, alt, changed in (("quarter", "grow", 2),
                                   ("quarter", "grow2", 4),
                                   ("quarter", "swap", 2),
                                   ("half", "exchange", 2)):
            diff = [expected(base, i, b) != expected(alt, i, b) for i in range(rows)]
            if alt in ("swap", "exchange"):
                assert sum(expected(base, i, b) for i in range(rows)) == sum(
                    expected(alt, i, b) for i in range(rows))
            assert all(sum(diff[(i+j) % rows] for j in range(2*q)) == changed
                       for i in range(rows))
            assert all(8*sum(diff[(i+j) % rows] for i in range(rows)) == 16*changed
                       for j in range(2*q))
    # Exact large-shell counts in the literal-width regime, without enumeration.
    b = 1 << 18
    n = 256*b
    assert n >= b+1 and 1 - b <= -36  # 2q divides N and 2/q fits each budget
    assert 5*(1 << 1) + 4*(n+3) < 1 << b  # sufficient even before dividing by N
    depth = 4 * (b+1).bit_length()
    ceil_log = n.bit_length()
    extra = 16*b + 4*depth*ceil_log
    assert n + extra < 1 << ceil_log
    address = extra + 4*b + depth.bit_length() + depth*(4*b).bit_length()
    # The width envelope pads both small fields to b bits. Include framed n.
    payload = (8*b + address + (2*n.bit_length()+1)
               + 2*b.bit_length() + (n+b+1).bit_length())
    assert 5*payload < 2*((n+3)//2)  # slope only, excludes lower order terms
    print("28 tuple checks, paid n, b, extra, address, payload, literal cap",
          n, b, extra, address, payload, (n+3)//2)
    # Balanced error pattern at a toy budget 1/8 in each slot and each tuple.
    lengths, slots = 128, 32
    bad = [[int((i+j) % 8 == 0) for j in range(slots)] for i in range(lengths)]
    assert all(sum(line)*8 == len(line) for line in bad)
    assert all(sum(line)*8 == len(line) for line in zip(*bad))
    assert all(sum(line) for line in bad)
    print("regular per-slot corruption", lengths, slots)


if __name__ == "__main__":
    replay()
    corruption()
