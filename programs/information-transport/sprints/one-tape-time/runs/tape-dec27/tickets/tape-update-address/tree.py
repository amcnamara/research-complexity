"""Explicit one-tape table for the write-once upper bound. No random access at run time."""
from collections import deque
from itertools import product
from random import Random

WORK = "[]+-fx^.w|DT_?!;01$"
LETTERS = "01#"
START = ("clock", 1)
HALTS = {"yes", "no"}


def rule(k, state, cell, bit):
    """Return (state, work symbol, head delta, input advance). Malformed cases may reject."""
    phase, j, *aux = state

    def go(s, offset=1, write=cell, eat=0):
        return s, write, offset, eat

    if phase == "clock":
        if cell in "^w":
            return go(state)
        if cell == "." and bit != "#":
            return go(("queue", j, bit), write="w", eat=1)
        if cell == "|":
            return go(("record", j, "final"))
    if phase == "queue":
        return go(("record", j, *aux) if cell == "|" else state)
    if phase == "record" and cell in "DT":
        return go(("flag", j, *aux, cell))
    if phase == "flag":
        mode, tag = aux
        if cell == "!":
            return go(("record", j, mode))
        if cell == "?":
            if mode == "final":
                return go(("find", j, "skip" if tag == "T" else "take"),
                          write="!" if tag == "T" else "?")
            word = "TT" if tag == "T" else ("TD" if mode == "1" else "D")
            after = mode if tag == "T" else "clock"
            return go(("append", j, after, word), write="!")
    if phase == "append":
        after, todo = aux
        if cell == "_":
            if len(todo) == 1:
                return go(("back", j, after), -1, todo)
            return go(("append", j, after, todo[1:]), write=todo[0])
        return go(state)
    if phase == "back":
        if cell == "^":
            return go(("clock", j) if aux[0] == "clock" else ("queue", j, *aux))
        return go(state, -1)
    # Header test. Heading left searches for level j-1, heading right for j.
    # The state loses its offset on the outward pass and reconstructs it on return.
    if phase == "find":
        if cell == "[":
            return go(("out", j, *aux))
        return go(state, -1 if aux[0] == "return" else 1)
    if phase == "out" and cell in "+-":
        if j:
            return go(("out", j-1, *aux))
        return go(("in", 0, *aux, cell == "+"), -1)
    if phase == "in":
        action, match = aux
        if cell == "[":
            if not match:
                return go(("find", j, action), -1 if action == "return" else 1)
            return go(("close", j, action))
        if j < k:
            return go(("in", j+1, *aux), -1)
    if phase == "close":
        return go(("child", j, *aux) if cell == "]" else state)
    if phase == "child":
        action, = aux
        if action == "return" and j < k:
            return go(("resume", j+1))
        if cell == "x":
            return go(("find", j, action))
        if cell == "f" and 1 <= j <= k:
            if action == "skip":
                return go(("find", j-1, "return"), -1, "x")
            return go(("compare", 0, True) if j == k else ("clock", j+1))
    if phase == "resume" and cell == "^":
        return go(("queue", j, "final"))
    if phase == "compare":
        if cell == "^":
            return go(state)
        if cell in "01" and bit in "01":
            return go(("compare", 0, aux[0] and cell == bit), eat=1)
        if cell == "$" and bit == "#":
            return go("yes" if aux[0] else "no", 0)
    return go("no", 0)


def machine(k):
    """Close under all local transitions, even on malformed combinations."""
    rules = {}
    states = set()
    todo = deque([START])
    while todo:
        s = todo.popleft()
        if s in states or s in HALTS:
            continue
        states.add(s)
        _, j, *_ = s
        assert 0 <= j <= k
        for x, b in product(WORK, LETTERS):
            y, t, movement, advance = rule(k, s, x, b)
            assert t in WORK and abs(movement) <= 1 and advance in (0, 1)
            rules[s, x, b] = y, t, movement, advance
            if y not in states:
                todo.append(y)
    return rules, len(states) + 2


def widths(k, d):
    return [d // k + int(j < d % k) for j in range(k)]


def prepare(k, rows):
    d = len(rows[0])
    sizes = widths(k, d)

    def layout(j, prefix):
        header = "[" + "-" * j + "+" + "-" * (k-j) + "]f^"
        if j == k:
            return header + rows[prefix] + "$"
        B = 2 ** sizes[j]
        work = "." * sizes[j] + "|D?" + "_?" * (2 * B - 2) + ";"
        return header + work + "".join(layout(j+1, prefix * B + t) for t in range(B))
    return layout(0, 0), k + 4


def trace(table, prep, query):
    raw, x = prep
    tape = list(raw)
    word, cursor, state, moves = query + "#", 0, START, 0
    changed = set()
    while state not in HALTS:
        assert 0 <= x < len(raw)
        state, y, step, eat = table[state, tape[x], word[cursor]]
        if y != tape[x]:
            assert x not in changed
            assert (tape[x], y) in {(".", "w"), ("_", "T"), ("_", "D"), ("?", "!"), ("f", "x")}
            changed.add(x)
            tape[x] = y
        x += step
        cursor += eat
        moves += abs(step)
    assert cursor == len(query)
    return state == "yes", len(changed), moves


def exact_cost(k, addr):
    ans = len(addr)
    for a in widths(k, len(addr)):
        digit, addr = addr[:a], addr[a:]
        number = 0
        for bit in digit:
            number = 2 * number + int(bit)
            ans += 2 * (number + 1)
        ans += number
        assert number < 2 ** a
    return ans


def words(d):
    return ["".join(w) for w in product("01", repeat=d)]


def tests():
    rng = Random(5131)
    for k in (1, 2, 3, 4, 6, 8):
        rules, states = machine(k)
        count, total, positives, peak = 0, 0, 0, 0
        for d in range(1, 9):
            vals = words(d)
            arrays = (product(vals, repeat=len(vals)) if d <= 2 else
                      [rng.choices(vals, k=len(vals)), list(reversed(vals))])
            for rows in arrays:
                prep = prepare(k, rows)
                for i, addr in enumerate(vals):
                    probes = vals if d <= 4 else [rows[i], rng.choice(vals)]
                    for z in probes:
                        accept, edits, movement = trace(rules, prep, addr + z)
                        assert accept == (rows[i] == z)
                        assert edits == exact_cost(k, addr)
                        assert edits <= d + 5 * sum(2**a - 1 for a in widths(k, d))
                        positives += accept
                        count += 1
                        peak = max(peak, edits)
                        total += movement
        print("levels, states, queries, positives, peak edits, movement:",
              k, states, count, positives, peak, total, flush=True)


if __name__ == "__main__":
    tests()
