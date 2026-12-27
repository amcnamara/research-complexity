"""A finite transition table for k=1 in choice.md. No direct access to records."""
from collections import Counter, deque
from itertools import product
from random import Random

WORK = """
home slot a0 a1 used0 used1 done addrEnd
try tried tryEnd vote voted voteEnd tally tallied tallyEnd
cap full b0 b1 capEnd
left right gone divider proposal mark endMark
child c0 c1 checked data r0 r1 endRow
""".split()
LETTERS = "01#"
HALTS = {("yes",), ("no",)}
START = ("init",)
FAIL = ("drain",)


def rule(state, cell, letter, toss):
    """Only scanned symbols, finite state and current toss enter a step."""
    phase, *args = state

    def go(new=state, delta=1, symbol=cell, eat=0):
        return new, symbol, delta, eat

    def back(*job, write=cell):
        return go(("rewind", *job), -1, write)

    if phase == "drain":
        return go(("no",), 0) if letter == "#" else go(FAIL, 0, eat=1)
    if phase == "rewind":
        return go(tuple(args)) if cell == "home" else go(state, -1)
    if phase == "init" and cell == "home":
        return go(("read",))
    if phase == "read":
        if cell == "slot" and letter in "01":
            return go(symbol="a" + letter, eat=1)
        if cell == "addrEnd":
            return back("next")
    if phase == "next":
        if cell in ("used0", "used1"):
            return go()
        if cell in ("a0", "a1"):
            return go(("attempt",))
        if cell == "addrEnd":
            return go(("finish",))
    if phase == "attempt":
        if cell == "try":
            return go(("budget", "propose"), symbol="tried")
        if cell != "tryEnd":
            return go()
    if phase == "newVote":
        if cell == "vote":
            return go(("budget", "vote"), symbol="voted")
        if cell == "voteEnd":
            return go(("majority",))
        return go()
    if phase == "credit":
        if cell == "tally":
            return back("newVote", write="tallied")
        if cell == "tallyEnd":  # Already has a strict majority.
            return back("newVote")
        return go()
    if phase == "majority":
        if cell == "tally":
            return go(("unmark",))
        if cell == "tallyEnd":
            return back("takeBit")
        return go()
    if phase == "takeBit":
        if cell in ("a0", "a1"):
            side = "right" if cell == "a0" else "left"
            return go(("displace", side), symbol="used" + cell[-1])
        return go()
    if phase == "displace":
        if cell == args[0]:
            return back("promote", *args, write="gone")
        return go()
    if phase in ("promote", "unmark"):
        if cell == "proposal":
            return go(("clear",), -1, args[0] if args else "divider")
        return go()
    if phase == "clear":
        if cell == "home":
            return go(("next",))
        return go(state, -1, {"voted": "vote", "tallied": "tally"}.get(cell, cell))

    # Increment a common little-endian sweep counter. When it rolls over,
    # this sweep is allowed but no more can start.
    if phase == "budget":
        if cell == "cap":
            return go(("add", *args))
        if cell != "full":
            return go()
    if phase == "add":
        if cell == "b0":
            return go(("begin", *args), symbol="b1")
        if cell == "b1":
            return go(symbol="b0")
        if cell == "capEnd":
            return go(("overflow", *args), -1)
    if phase == "overflow":
        if cell == "cap":
            return go(("begin", *args), symbol="full")
        return go(state, -1)
    if phase == "begin":
        return go(("sweep", *args, False)) if cell == "left" else go()
    if phase == "sweep":
        mode, seen = args
        if cell in ("divider", "proposal"):
            return go(("test", mode))
        if cell == "right":
            return back("budget", mode) if seen else go(FAIL, 0)
        return go()
    if phase == "test":
        if cell == "mark":
            return go(state if toss else ("skip", *args))
        if cell == "endMark":
            return go(("won", *args), -1)
    if phase == "skip":
        return go(("sweep", *args, True)) if cell == "endMark" else go()
    if phase == "won":
        if cell in ("proposal", "divider"):
            if args[0] == "propose":
                return back("newVote", write="proposal")
            return back("credit" if cell == "proposal" else "newVote")
        return go(state, -1)

    # Require a singleton. Then shuttle one stored bit at a time to its index.
    if phase == "finish":
        return go(("count", False)) if cell == "left" else go()
    if phase == "count":
        if cell == "child":
            return go(FAIL, 0) if args[0] else go(("count", True))
        if cell == "right":
            return back("compare") if args[0] else go(FAIL, 0)
        return go()
    if phase == "compare":
        if cell in ("used0", "used1"):
            return go(("find", cell[-1]), symbol="done")
        if cell == "addrEnd":
            return go(("find", "value"))
        return go()
    if phase == "find":
        return go(("look", *args)) if cell == "left" else go()
    if phase == "look":
        if args[0] == "value":
            return go(("row", True)) if cell == "data" else go()
        if cell in ("c0", "c1"):
            return back("compare", write="checked") if cell[-1] == args[0] else go(FAIL, 0)
        return go()
    if phase == "row":
        if cell in ("r0", "r1") and letter in "01":
            return go(("row", args[0] and cell[-1] == letter), eat=1)
        if cell == "endRow" and letter == "#":
            return go(("yes",) if args[0] else ("no",), 0)
    return go(FAIL, 0)


def machine():
    """Close all local rules before choosing d, array, input or randomness."""
    table, seen = {}, set()
    todo = deque([START])
    while todo:
        q = todo.popleft()
        if q in seen or q in HALTS:
            continue
        seen.add(q)
        for x, b in product(WORK, LETTERS):
            pair = tuple(rule(q, x, b, c) for c in (0, 1))
            if pair[0] != pair[1]:
                assert q[0] == "test" and x == "mark"
            for r, y, m, a in pair:
                assert y in WORK and abs(m) <= 1 and a in (0, 1)
                if r not in seen:
                    todo.append(r)
            table[q, x, b] = pair
    return table, len(seen) + len(HALTS)


def depth(d, split):
    # The split before zero-based child j has depth d - v_2(j).
    return d - ((split & -split).bit_length() - 1)


def prepare(rows, width=None):
    d = len(rows[0])
    assert len(rows) == 2**d and all(len(row) == d for row in rows)
    s = d + 3
    tape = ["home"] + ["slot"]*d + ["addrEnd"]
    tape += ["try"]*(2*s) + ["tryEnd"] + ["vote"]*(2*s) + ["voteEnd"]
    tape += ["tally"]*(s+1) + ["tallyEnd", "cap"]
    tape += ["b0"]*(12*s if width is None else width) + ["capEnd", "left"]
    for j, row in enumerate(rows):
        if j:
            tape += ["divider"] + ["mark"] * (6*depth(d, j)) + ["endMark"]
        tape += ["child"] + ["c"+b for b in format(j, f"0{d}b")]
        tape += ["data"] + ["r"+b for b in row] + ["endRow"]
    return tuple(tape + ["right"])


def run(table, prep, query, coins, stats):
    tape = list(prep)
    inp, state, pos, cur = query+"#", START, 0, 0
    marked, drawn = set(), set()
    moves = opportunities = 0
    while state not in HALTS:
        assert 0 <= pos < len(tape)
        p0, p1 = table[state, tape[pos], inp[cur]]
        if p0 != p1:
            drawn.add(pos)
            opportunities += 1
            out = p1 if next(coins) else p0
        else:
            out = p0
        state, sym, step, advance = out
        if sym != tape[pos]:
            marked.add(pos)
            tape[pos] = sym
        pos += step
        moves += abs(step)
        cur += advance
    assert cur == len(query)
    d = len(query)//2
    s = d + 3
    assert not drawn.intersection(marked)
    assert len(marked) <= 2*d + 19*s + 4
    assert opportunities <= 6*d*(2**d)*2**(12*s)
    stats["queries"] += 1
    stats["largest edit count"] = max(stats["largest edit count"], len(marked))
    stats["largest choice-site count"] = max(stats["largest choice-site count"], len(drawn))
    stats["choices"] += opportunities
    stats["moves"] += moves
    return state == ("yes",)


def draw(d, lo, hi, split):
    """External test inputs only. Force the first hit at the requested split."""
    assert lo < split < hi
    return [0]*(split-lo-1) + [1]*(6*depth(d, split))


def scripted(d, addr, *, retries=False, splits=None):
    s = d+3
    lo, hi, tosses = 0, 2**d, []
    for t, bit in enumerate(addr):
        if hi-lo < 2:
            break
        pos = (lo+hi)//2 if splits is None else splits[t]
        target = draw(d, lo, hi, pos)
        if retries:
            tosses.extend([0]*(hi-lo-1))  # All tests fail once.
            if hi-lo >= 3:
                other = draw(d, lo, hi, lo+1 if lo+1 != pos else lo+2)
                # Exactly s matches fails. Then s+1 passes.
                tosses.extend(other*(s+1) + target*s)
                tosses.extend(target*(s+2) + other*(s-1))
            else:
                tosses.extend(target*(2*s+1))
        else:
            tosses.extend(target*(2*s+1))
        if bit == "0":
            hi = pos
        else:
            lo = pos
    return tosses


def checks():
    rng = Random(558712)
    table, states = machine()
    print("states, scanned triples:", states, len(table), flush=True)
    controlled, random = Counter(), Counter()

    def check(prep, query, tosses, accepted):
        stream = iter(tosses)
        assert run(table, prep, query, stream, controlled) == accepted
        assert next(stream, None) is None

    for d in range(1, 6):
        vals = ["".join(bits) for bits in product("01", repeat=d)]
        arrays = (product(vals, repeat=len(vals)) if d <= 2 else
                  [rng.choices(vals, k=len(vals)), vals[::-1]])
        for rows in arrays:
            prep = prepare(rows)
            for idx, addr in enumerate(vals):
                probes = vals if d <= 3 else [rows[idx], vals[(vals.index(rows[idx])+1) % len(vals)]]
                for z in probes:
                    for retry in (False, True):
                        check(prep, addr+z, scripted(d, addr, retries=retry), z == rows[idx])
    print("normal and retry scripts", dict(controlled), flush=True)
    # All rows identical so failure to validate the index could falsely
    # look like correct selection. All these paths must report failure.
    prep = prepare(["11"]*4)
    check(prep, "0111", scripted(2, "01", splits=[3, 2]), False)  # Wrong singleton.
    check(prep, "0011", scripted(2, "00", splits=[3, 2]), False)  # Too many children.
    check(prep, "0111", scripted(2, "01", splits=[1]), False)     # Too few children.
    s = 5
    check(prep, "0011", (draw(2, 0, 4, 1) + draw(2, 0, 4, 2)*(2*s))*(2*s), False)
    # Tiny sweep budgets exercise overflow without the exponential wait.
    # With d=1 exactly nine successful draws are needed. With seven failed
    # sweeps the sixteenth is still allowed. One more failure must time out.
    small = prepare(["0", "1"], width=4)
    check(small, "11", [0]*7 + [1]*54, True)
    check(small, "11", [0]*8 + [1]*48, False)
    print("with adverse scripts", dict(controlled), flush=True)

    def fair():
        while True:
            yield rng.getrandbits(1)
    accepted = 0
    for d, trials in ((1, 40), (2, 4)):
        vals = ["".join(bits) for bits in product("01", repeat=d)]
        rows = vals[::-1]
        prep = prepare(rows)
        for j in range(trials):
            i = j % len(rows)
            z = rows[i] if (j % 4) in (0, 3) else vals[i]
            got = run(table, prep, vals[i]+z, fair(), random)
            assert not got or z == rows[i]
            accepted += int(got)
    print("seeded draws", dict(random), "accepted", accepted)


if __name__ == "__main__":
    checks()
