"""Finite tests of the movement, timing, separation and scan lemmas.

Run with python3 -B. The harness supplies evaluation results at trial boundaries.
The local machine below never receives a time, address, word or integer width.
"""
from collections import namedtuple
from itertools import combinations
from pathlib import Path
from runpy import run_path

# Reuse the published single-cell shift and marked-scan transitions.
prior = Path(__file__).resolve().parents[1] / "tape-window-switch" / "motion.py"
primitive = run_path(str(prior))["delta"]

Cell = namedtuple("Cell", "first last data pos slot field count index "
                           "trial boundary pay goal")
INC = ("inc", 1, True)
MOVE = ("order", 0, 1)
SLOTS = ("compare", "time", 0, 1)


def step(state, c, mark):
    """Input is held fixed. Only the supplied cell, mark bit and state are read."""
    op, *args = state
    if op == "inc":
        carry, paying = args
        assert not c.count
        c, carry = c._replace(trial=c.trial ^ carry, pay=paying), c.trial & carry
        paying = paying and (carry or not c.boundary)
        return (("incBack",) if c.last else ("inc", carry, paying),
                c, mark, 0 if c.last else 1)
    if op == "incBack":
        return (None if c.first else state), c, mark, 0 if c.first else -1
    if op == "order":
        order, carry = args
        if c.pos != c.goal:
            order = c.goal - c.pos
        if c.pay:
            c, carry = c._replace(count=c.count ^ carry), c.count & carry
        return (("rew" if c.last else "order", order, carry),
                c, mark, 0 if c.last else 1)
    if op == "rew":
        return (("add", *args, args[0]) if c.first else state,
                c, mark, 0 if c.first else -1)
    if op == "add":
        direction, done, carry = args
        word = c.pos + carry
        nxt = ("addBack", direction, done) if c.last else ("add", direction, done, word//2)
        if c.last:
            assert 0 <= word < 2
        return nxt, c._replace(pos=word % 2), mark, 0 if c.last else 1
    if op == "addBack":
        if not c.first:
            return state, c, mark, -1
        direction, done = args
        branch = (("push", "right", done, None) if direction > 0 else
                  ("far", "left", done) if direction < 0 else
                  ("stay_out", "stay", done))
        return branch, c, mark, 0

    # The prior shift routine normally continues to a different phase.
    # Replace its continuation by the next move or the end of this segment.
    end = (op == "drop" and args[0] == "left") or (op == "go_back" and c.first)
    nxt, written, flag, delta = primitive(state, c, mark)
    if op == "reset" and nxt == ("compare", "left", 0, 1):
        nxt = None
    if end:
        nxt = None if args[1] else MOVE
    return nxt, written, flag, delta


def bit(x, i):
    return (x >> i) & 1


def address(x, W, D, q, k, t):
    ans = 0
    for i in reversed(range(k)):
        z = (t // D**i) % D
        value = sum(bit(x, j)*pow(z, j, q) for j in range(W)) % q
        ans = ans * D + value
    return ans


def run(x, W, D, q, k, R):
    P = D**k
    B = P.bit_length()-1
    width = D.bit_length()-1
    assert D == 1 << width and R & (R-1) == 0 and 1 <= R <= P
    assert W <= B and D < 2*q <= 2*D
    cells = [Cell(i == 0, i == B-1, bit(x, i), 0, 0, (1 << i) < P//R, 0,
                  i == 0, 0, (i+1) % width == 0, True, 0)
             for i in range(B)] + [None]*(R-1)
    flags = [False]*len(cells)
    head = time = 0
    schedule = []
    movements = set()
    actual = paid = 0
    lit = None

    def segment(state):
        nonlocal head, time, lit, slot
        while state is not None:
            assert 0 <= head < len(cells)
            before = state
            if lit is not None:
                assert flags[lit] and lit == v and slot == u
                if head == lit:
                    visits.append(time)
            if state[0] == "light":
                slot = len(light_times)
                assert head == v and state[1] == (slot == u)
            if state[0] == "scan":
                assert state[1] == (slot == u)
                offset = len(reads) % B
                assert head == v + offset
                assert cells[head].data == bit(x, offset)
                reads.append(cells[head].data)
                if offset == 0:
                    assert flags[head] == (slot == u)
                    if slot == u:
                        tags.append(state[3])
                        tag_times.append(time)
            state, cells[head], flag, delta = step(state, cells[head], flags[head])
            if before[0] == "addBack" and delta == 0:
                movements.add(before[1])
            if before[0] == "light":
                light_times.append(time)
            if flag != flags[head]:
                if flag:
                    assert lit is None
                    lit = head
                else:
                    assert lit == head
                    lit = None
                flags[head] = flag
            head += delta
            time += 1

    def value(field):
        return sum(getattr(cells[head+i], field) << i for i in range(B))

    for t in range(P+1):
        if t:
            start = time
            segment(INC)
            assert time == start + 2*B
        assert value("trial") == t % P
        assert value("pos") == head and value("data") == x
        budget = P
        if 0 < t < P:
            budget = D
            while t % budget == 0:
                budget *= D
        assert value("pay") == budget-1
        a = address(x, W, D, q, k, t) if t < P else 0
        u, v = divmod(a, R)
        # Only this interface writes evaluation results directly into the packet.
        for i in range(B):
            cells[head+i] = cells[head+i]._replace(goal=bit(v, i), slot=bit(u, i))
        assert abs(head-v) < min(R, budget)
        actual += abs(head-v)
        paid += budget
        start = time
        segment(MOVE)
        assert time == start + budget*(6*B+1)
        assert head == v == value("pos") and value("count") == 0
        assert value("data") == x and value("trial") == t % P
        assert all(c is None for c in cells[:head]+cells[head+B:])
        if t == P:
            break

        start = time
        tags, tag_times, visits, reads, light_times = [], [], [], [], []
        slot = 0
        segment(SLOTS)
        assert head == v and value("index") == 1 and not value("count")
        assert time == start + (P//R)*(2*B+1+6*B*B)
        assert not any(flags) and lit is None
        assert len(reads) == (P//R)*B*B and len(light_times) == P//R
        assert tags == [bit(x, i) for i in range(B)]
        assert set(tag_times).issubset(visits)
        assert max(b-a for a, b in zip(visits, visits[1:])) > 1
        assert all(visits[0] <= z <= visits[-1] for z in tag_times)
        schedule.append((start, u, v, tuple(tag_times)))
    assert head == 0 and paid == (2+k*(D-1))*P
    return schedule, time, paid, actual, movements


def check(W, D, q, k, R, r):
    tests = [run(x, W, D, q, k, R) for x in range(1 << W)]
    assert len({time for _, time, *_ in tests}) == 1
    assert set.union(*(t[-1] for t in tests)) == {-1, 0, 1} or R == 1
    P = D**k
    columns = [[u*R+v for _, u, v, _ in row] for row, *_ in tests]
    # Every trial begins together, as does every first tagged read for the
    # same slot. Any remaining difference is a fixed displacement.
    for window in zip(*(t[0] for t in tests)):
        assert len({s for s, *_ in window}) == 1
        for a, b in combinations(window, 2):
            assert (a[1] == b[1]) == (a[3] == b[3])
            if a[1] != b[1]:
                assert set(a[3]).isdisjoint(b[3])

    min_clear, pools = P, 0
    for x, col in enumerate(columns):
        bad = {}
        for y, other in enumerate(columns):
            if y == x:
                continue
            matches = [z for z in range(D)
                       if address(x, W, D, q, 1, z) == address(y, W, D, q, 1, z)]
            assert len(matches) <= 2*(W-1)
            bad[y] = sum(1 << i for i in range(P) if col[i] == other[i])
            assert bad[y].bit_count() == len(matches)**k
        for size in range(r+1):
            for A in combinations(bad, size):
                forbidden = 0
                for y in A:
                    forbidden |= bad[y]
                min_clear = min(min_clear, P - forbidden.bit_count())
                pools += 1
    assert min_clear > 0
    print(f"{W=} {D=} {q=} {k=} {R=} {r=} {pools=} {min_clear=} "
          f"reserved={tests[0][2]} max_moved={max(t[3] for t in tests)} "
          f"steps={tests[0][1]}")


def adverse():
    # A single trial digit can lose to a different reference each time.
    x, W, D, q = 1, 4, 8, 7
    for A in combinations([y for y in range(1 << W) if x != y], 4):
        def clear(k):
            return sum(all(address(x, W, D, q, k, t) != address(y, W, D, q, k, t)
                           for y in A) for t in range(D**k))
        if clear(1) == 0:
            assert clear(2) > 0
            print(f"{x=} {A=} clear_at_one=0 clear_at_two={clear(2)}")
            return
    raise AssertionError("missing adverse case")


if __name__ == "__main__":
    adverse()
    for span in (1, 2, 4, 8, 16):
        check(2, 4, 3, 2, span, 3)
    check(2, 4, 3, 3, 8, 3)
    check(3, 8, 7, 2, 8, 3)
    check(4, 8, 7, 2, 16, 4)
    check(4, 8, 7, 2, 64, 4)
