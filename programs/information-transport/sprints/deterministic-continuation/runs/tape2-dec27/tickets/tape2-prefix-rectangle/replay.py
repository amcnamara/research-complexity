"""Finite joint-substitution and crossing-list tests. No circuit search."""
from itertools import product

K, WIDTH, CAP = 4, 8, 3
COLUMNS = tuple(range(K))
ALL = tuple(range(256))


def visit(tile, index):
    """Enter at the rightmost site, leave on the left. No input advances.

    The four rightmost bits are sentinels for the four columns. At site
    two, take either three or five round trips back over one internal
    edge. The low payload bit selects the edge, the next selects the time.
    """
    x = WIDTH-1
    edges = [0]*(WIDTH+1)

    def move(step):
        nonlocal x
        x += step
        edges[max(x, x-step)] += 1

    while x >= 0:
        if x == WIDTH-1-index and (tile >> x) & 1:
            return None
        if x == 2:
            for _ in range(3 + 2*((tile >> 1) & 1)):
                d = 1 if tile & 1 else -1
                move(d)
                move(-d)
        move(-1)
    assert edges[0] == 1 and edges[WIDTH] == 0
    cost = sum(min(CAP, x) for x in edges[1:WIDTH])
    return cost, sum(edges), tuple(edges)


def joint():
    table = {(x, t): visit(x, t) for x in ALL for t in COLUMNS}
    # The prefix is placed by one advancing write per site. Each later
    # crossing to the next tile has the same control and held symbol.
    def matches(x, t):
        result = table[x, t]
        return result is not None and result[0] == table[0, t][0]

    singles = [set(x for x in ALL if matches(x, t)) for t in COLUMNS]
    assert [len(s) for s in singles] == [128]*K
    pool = sorted(set.intersection(*singles))
    assert pool == list(range(16))
    # A different sentinel can defeat every individual pool.
    for t in COLUMNS:
        assert all(any(table[x, u] is None for x in singles[t])
                   for u in COLUMNS if u != t)
    # This small positive catalogue consists of four identical payloads
    # and four legal columns. One projection leaves nothing. Two suffice.
    yes = {((d,)*4, t) for d in pool for t in COLUMNS}
    assert {w[0] for w, _ in yes} == set(pool)
    forbid = {w[:2] for w, _ in yes}
    choices = [(0, 0)] + [a for a in product(pool, repeat=2) if a not in forbid]
    assert len(choices) == 241
    ref = (0,)*4
    runs = durations = traffic = 0
    for a, b in product(choices, repeat=2):
        row = a + b
        if row == ref:
            continue
        for t in COLUMNS:
            assert (row, t) not in yes
            histories = [table[x, t] for x in reversed(row)]
            assert None not in histories
            assert sum(v[0] for v in histories) == 4 * table[0, t][0]
            assert sum(v[2][0] for v in histories) == 4
            durations += sum(v[1] for v in histories) != 4 * table[0, t][1]
            traffic += any(v[2] != table[0, t][2] for v in histories)
            runs += 1
    assert durations and traffic and runs == 4*(241**2-1)
    print("sentinel pools", [len(s) for s in singles], "joint", len(pool),
          "alternatives per pair", len(choices)-1)
    print("rejected runs", runs, "duration changed", durations,
          "internal counts changed", traffic)


def encode(prefix, t):
    """Small variable-width representation, with a literal ending."""
    body = "".join("0" if bit == "0" else "11" for bit in prefix[:-4])
    return body + "|" + prefix[-4:] + format(t, "02b")


def emit(word, t, width):
    """One copy of the block string on every internal edge."""
    slots = {}
    for b in range(0, len(word), width):
        if (b // width) % K == t:
            for edge in range(b+1, b+width):
                slots[edge] = word[b:b+width].ljust(width, "_")
    return slots


def routes():
    # Allow the observer one arbitrarily chosen interior edge per original
    # block, a subset of the compulsory edges for a sufficiently fine grid.
    refs = ("0"*12, "1"*12, "100101100110")
    total = shorter = 0
    for ref in refs:
        for width in (3, 4, 5):
            outputs = [emit(encode(ref, t), t, width) for t in COLUMNS]
            for bits in product("01", repeat=len(ref)):
                new = "".join(bits)
                if new == ref:
                    continue
                separated = False
                for t in COLUMNS:
                    vals = emit(encode(new, t), t, width)
                    for b in range(0, len(encode(ref, t)), width):
                        if b//width % K != t:
                            continue
                        if all(outputs[t][e] != vals.get(e, "")
                               for e in range(b+1, b+width)):
                            separated = True
                            break
                    if separated:
                        break
                assert separated
                total += 1
                shorter += len(encode(new, 0)) < len(encode(ref, 0))
    print("different prefixes separated", total, "shorter records", shorter)


if __name__ == "__main__":
    joint()
    routes()
