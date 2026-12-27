"""Local motion and marker test for the blank calibration after initial layout.
One generator step is a single constant-alphabet cell observation and update.
"""
from typing import NamedTuple


class Cell(NamedTuple):
    first: bool
    last: bool
    data: int
    pos: int
    slot: int
    field: bool
    count: int
    index: bool


def compare(mode):
    return ("compare", mode, 0, 1)


def next_iteration(mode, overflow):
    if not overflow:
        return compare(mode)
    if mode == "right":
        return compare("time")
    if mode == "time":
        return compare("left")
    return None


def delta(state, c, mark):
    """No word, time, head address, length, or whole counter in this function."""
    phase, *args = state
    if phase == "compare":
        mode, order, carry = args
        if c.field:
            digit = c.slot if mode == "time" else c.pos
            if c.count != digit:
                order = c.count-digit
            c, carry = c._replace(count=c.count ^ carry), c.count & carry
        return (("rewind" if c.last else "compare", mode, order, carry),
                c, mark, 0 if c.last else 1)
    if phase == "rewind":
        mode, order, overflow = args
        if not c.first:
            return state, c, mark, -1
        if mode == "time":
            return ("light", order == 0, overflow), c, mark, 0
        if order >= 0:
            return ("stay_out", mode, overflow), c, mark, 0
        if mode == "right":
            return ("push", mode, overflow, None), c, mark, 0
        return ("far", mode, overflow), c, mark, 0
    if phase == "far":
        if c.last:
            return ("push", *args, None), c, mark, 0
        return state, c, mark, 1
    if phase == "push":
        mode, overflow, buf = args
        right = mode == "right"
        edge = c.last if right else c.first
        return (("drop" if edge else "push", mode, overflow, c),
                buf, mark, 1 if right else -1)
    if phase == "drop":
        mode, overflow, buf = args
        assert c is None and not mark
        q = ("go_back", mode, overflow) if mode == "right" else next_iteration(mode, overflow)
        return q, buf, mark, 0
    if phase == "stay_out":
        if c.last:
            return ("wait", *args), c, mark, 0
        return state, c, mark, 1
    if phase == "wait":
        return ("go_back", *args), c, mark, 0
    if phase == "go_back":
        if c.first:
            return next_iteration(*args), c, mark, 0
        return state, c, mark, -1

    active, overflow, *extra = args
    if phase == "light":
        assert c.first and not mark
        return ("pick", active, overflow, 0), c, active, 0
    if phase == "pick":
        digit = c.data if c.index else extra[0]
        return (("bring" if c.last else "pick", active, overflow, digit),
                c, mark, 0 if c.last else 1)
    if phase == "bring":
        return (("scan", *args) if c.first else state), c, mark, 0 if c.first else -1
    if phase == "scan":
        return (("back", active, overflow) if c.last else state), c, mark, 0 if c.last else 1
    if phase == "back":
        if c.first:
            return ("advance", active, overflow, False), c, mark, 0
        return state, c, mark, -1
    if phase == "advance":
        nxt = ("advance", active, overflow, c.index)
        if c.last:
            nxt = ("reset", active, overflow, c.index)
        return nxt, c._replace(index=extra[0]), mark, 0 if c.last else 1
    assert phase == "reset"
    if not c.first:
        return state, c, mark, -1
    if extra[0]:
        return next_iteration("time", overflow), c._replace(index=True), False, 0
    return ("pick", active, overflow, 0), c, mark, 0


def trial(x, n, active_sites, lit_sites):
    half = (n+1)//2
    span = 1 << half
    def digit(i):
        return (x >> i) & 1
    v = sum(digit(2*i) << i for i in range(half))
    u = sum(digit(2*i+1) << i for i in range(half))
    cells = [Cell(i == 0, i == n-1, digit(i), digit(2*i), digit(2*i+1),
                  i < half, 0, i == 0) for i in range(n)] + [None]*span
    initial = list(cells)
    marks = [False]*len(cells)
    lit = None
    state = compare("right")
    t = head = hits = slot = 0
    while state is not None:
        assert 0 <= head < n+span
        if lit is not None:
            assert lit == v and marks[lit]
            assert (t, lit) not in lit_sites
            lit_sites.add((t, lit))
        if state[0] == "light":
            assert state[1] == (slot == u) and head == v
            slot += 1
        if state[0] == "scan" and state[1]:
            assert (t, head) not in active_sites
            active_sites.add((t, head))
            if head == v:
                assert state[3] == digit(hits) and marks[head]
                hits += 1
        state, cells[head], newmark, d = delta(state, cells[head], marks[head])
        if marks[head] != newmark:
            if newmark:
                assert lit is None
                lit = head
            else:
                assert lit == head
                lit = None
        marks[head] = newmark
        head += d
        t += 1
    assert cells == initial and head == 0 and not any(marks)
    assert hits == n and slot == span
    # initial layout and final clearing/answer are outside this segment
    assert t == span * (2*(4*n+1) + 2*n+1+6*n*n)
    return t


if __name__ == "__main__":
    for n in range(1, 9):
        scans, marks = set(), set()
        times = {trial(x, n, scans, marks) for x in range(1 << n)}
        assert len(times) == 1
        assert len(scans) == (1 << n)*n*n
        assert len(marks) == (1 << n)*6*n*n
        print(n, times.pop(), len(scans), len(marks))
