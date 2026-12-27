"""Check movement and protected lists on logical cells over a fixed cursor.

The host supplies the row schedule, trial outputs and public shift budgets.
Single head steps inside shifts and lists use the prior local transitions.
"""
from itertools import combinations
from math import isqrt
from pathlib import Path
from runpy import run_path
from typing import NamedTuple

source = Path(__file__).resolve().parents[1] / "tape-window-switch" / "motion.py"
prior = run_path(str(source))
delta, Cell = prior["delta"], prior["Cell"]
B = 4
STRIDE = B + 2


class ListEvent(NamedTuple):
    start: int
    stop: int
    pos: int
    active: bool


class Tape:
    def __init__(self, x, limit):
        self.word = [(x >> i) & 1 for i in range(B)]
        self.slab = [Cell(i == 0, i == B-1, bit, 0, 0, False, 0, i == 0)
                     for i, bit in enumerate(self.word)]
        self.data = self.slab + [None]*limit
        self.mark = [False]*len(self.data)
        self.pos = self.time = self.paid = 0
        self.lists = []

    def tick(self, state):
        j = self.pos
        assert 0 <= j < len(self.data)
        nxt, self.data[j], self.mark[j], d = delta(state, self.data[j], self.mark[j])
        assert abs(d) <= 1
        self.pos += d
        self.time += 1
        return nxt

    def shift_to(self, dest, budget):
        assert abs(self.pos-dest) <= budget
        start = self.time
        for _ in range(budget):
            if self.pos < dest:
                state = ("push", "right", True, None)
            elif self.pos > dest:
                state = ("far", "left", True)
            else:
                state = ("stay_out", "stay", True)
            while state is not None and state[0] != "compare":
                state = self.tick(state)
            self.paid += 1
        assert self.time == start + budget*(2*B+1)
        assert self.pos == dest and self.data[dest:dest+B] == self.slab
        assert not any(self.data[:dest]+self.data[dest+B:]) and not any(self.mark)

    def measure(self, active, guard=0):
        # Literal one-step holds. The proof permits longer fixed sweeps per tick.
        for _ in range(guard):
            assert self.data[self.pos].first and not self.mark[self.pos]
            self.time += 1
        start, anchor = self.time, self.pos
        state = ("light", active, True)
        tags, reads, visits = [], [], []
        while state[0] != "compare":
            assert anchor <= self.pos < anchor+B
            if self.pos == anchor:
                visits.append(self.time)
            if self.time != start:
                assert self.mark[anchor] == active
            if state[0] == "scan":
                assert state[1] == active
                assert self.pos == anchor + len(reads) % B
                if self.pos == anchor:
                    tags.append(state[3])
                reads.append(self.data[self.pos].data)
            state = self.tick(state)
        assert tags == self.word and reads == self.word*B
        assert visits[0] == start and visits[-1] == self.time-1
        assert any(v > u+1 for u, v in zip(visits, visits[1:]))
        assert self.time-start == 1+6*B*B
        assert self.pos == anchor and not any(self.mark)
        self.lists.append(ListEvent(start, self.time, anchor, active))

    def finish(self):
        assert self.pos == 0 and self.data[:B] == self.slab and not any(self.mark)


def aligned(traces):
    assert len({(t.time, t.paid) for t in traces}) == 1
    assert len({tuple((e.start, e.stop) for e in t.lists) for t in traces}) == 1


def serial():
    rows = [(q, v) for q in range(2, 8) for v in range(q)]
    limit = (len(rows)-1)*STRIDE
    traces = []
    for x in range(16):
        t = Tape(x, limit)
        for i, (q, v) in enumerate(rows):
            if i:
                t.shift_to(i*STRIDE, STRIDE)
            t.measure(x % q == v)
        t.shift_to(0, limit)
        t.finish()
        traces.append(t)
    aligned(traces)
    counts = []
    for x, t in enumerate(traces):
        # Every individual row can be matched by some different word.
        assert all(any(y != x and u.lists[i].active for y, u in enumerate(traces))
                   for i, e in enumerate(t.lists) if e.active)
        for n in range(3):
            for pool in combinations([u for u in traces if u != t], n):
                live = [v.pos for u in pool for v in u.lists if v.active]
                clear = [e for e in t.lists if e.active and
                         all(abs(e.pos-pos) >= B for pos in live)]
                assert clear
                counts.append(len(clear))
    print("serial", len(rows), "rows", len(counts), "demands",
          min(counts), "minimum clear", t.paid, "shifts", t.time, "steps")


def projected():
    # Dropping each of the four bits in turn gives at most one collision per pair.
    demands = 0
    for L in range(1, 9):
        for R in (1, 2, 4, 8):
            traces = []
            for x in range(16):
                t = Tape(x, R-1)
                for j in range(B):
                    f = ((x >> (j+1)) << j) | (x % (1 << j))
                    u, v = divmod(f, R)
                    t.shift_to(v, R)
                    for s in range(8//R):
                        t.measure(u == s, L)
                    t.shift_to(0, R)
                t.finish()
                traces.append(t)
            aligned(traces)
            for phase in range(L):
                rows = [{((e.start+phase)//L, e.pos) for e in t.lists if e.active}
                        for t in traces]
                for x, rx in enumerate(rows):
                    assert len(rx) == B
                    others = rows[:x] + rows[x+1:]
                    assert all(len(rx & y) <= 1 for y in others)
                    for pool in combinations(others, 3):
                        assert rx.difference(*pool)
                        demands += 1
    print("step bins", demands, "demands at arbitrary offsets")
def cut_bins():
    # Depth two, radix four, prime three, four 2-bit words with zero padding.
    checks = alternatives = 0
    for L in (1, 2, 3, 4, 7, 9, 10, 16, 31, 64, 100):
        g = isqrt(L-1)+1
        traces = []
        for x in range(4):
            def f(z):
                return ((x & 1) + (x >> 1)*z) % 3

            t = Tape(x, STRIDE*16*g)
            for i in range(16):
                a = 4*f(i//4)+f(i % 4)
                d = 4 if i % 4 else 16
                t.shift_to(STRIDE*(g*a+i % g), STRIDE*g*(d+1))
                t.measure(True, g)
            t.shift_to(0, STRIDE*g*17)
            t.finish()
            assert t.paid == STRIDE*g*(128+17)
            traces.append(t)
        aligned(traces)
        for phase in range(L):
            # Tight version without any movement cost between guards.
            assert phase//L < (phase+g*g)//L
            for x, t in enumerate(traces):
                clear = 0
                for i, e in enumerate(t.lists):
                    if any(u != t and u.lists[i].pos == e.pos for u in traces):
                        continue
                    clear += 1
                    lo, hi = (e.start+phase)//L, (e.stop+phase)//L
                    for u in traces:
                        for j, v in enumerate(u.lists):
                            if j == i and u == t:
                                continue
                            if abs(v.pos-e.pos) < B:
                                assert v.pos == e.pos
                                if phase == 0 and u != t:
                                    # Without step labels the anchor can come from
                                    # another trial. Every such list still reads
                                    # and tags the same word of the donor.
                                    assert i != j and u.word != t.word
                                    alternatives += 1
                                assert (v.stop+phase)//L < lo or (v.start+phase)//L > hi
                assert clear
                checks += 1
    assert alternatives
    print("cut bins", checks, "targets and offsets with disjoint protected lists")
    print("off-trial donor locations counted at phase zero", alternatives)


if __name__ == "__main__":
    serial()
    projected()
    cut_bins()
