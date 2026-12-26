"""Reuse the pinned vertex allocation and rewrite just the common bank.
All active adjacencies are represented. S and inactive labels are implicit.
"""
from itertools import chain, combinations
from math import comb
from pathlib import Path
import subprocess
import sys

base = Path(__file__).resolve().parent
root = next(p for p in base.parents if (p/"research/board.py").is_file())
parent = base.parent/"sim-rank-induced"
revision = "fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0"
for name in ("fixture.py", "local.py", "exercise.py", "control.py"):
    path = parent / name
    assert path.read_bytes() == subprocess.check_output(
        ["git", "show", revision+":"+str(path.relative_to(root))], cwd=root)
sys.path.insert(0, str(parent))
from fixture import Graph, add, remove, mask, members, induced
from exercise import reference, weight
from local import profile
from control import qualified_edges

TRIANGLES = [(i, 15+(i+j) % 12) for i in range(12) for j in (0, 1)]
COMPLETE = [e for e in combinations(range(30), 2) if e not in TRIANGLES][:171]


class Modified(Graph):
    def __init__(self, v, b, T, seed):
        super().__init__(v, b, T, seed)
        d, rows = self.d, self.rows
        u = self.u = d//4
        stationary = self.stationary
        stat = mask(stationary)
        old = mask(self.bank)
        sp = self.support[self.bank[0]]
        # Keep all matching incidences, and preserve the private banks.
        for x in self.bank:
            rows[x] &= ~(old | mask(sp))
        for y in sp:
            rows[y] &= ~old
        for x in stationary:
            rows[x] |= stat ^ (1 << x)
        self.forbidden = list(zip(self.var, stationary))
        assert len(self.forbidden) == len(self.var)
        self.lists = lists = [self.var[i*u:(i+1)*u] for i in range(30)]

        def join(group, other):
            xbits, ybits = mask(group), mask(other)
            for x in group:
                assert rows[x] & ybits == 0
                rows[x] |= ybits
            for y in other:
                assert rows[y] & xbits == 0
                rows[y] |= xbits

        for group in lists:
            bits = mask(group)
            for x in group:
                rows[x] |= bits ^ (1 << x)
        for i, j in COMPLETE:
            join(lists[i], lists[j])
        for i, j in TRIANGLES:
            for x in range(u):
                join([lists[i][x]], lists[j][:x])

        # Install all variable-to-stationary edges in prefix order,
        # skipping a different matched position for each variable.
        counts = [52*d if j < 6 else 51*d for j in range(30) for _ in range(u)]
        F = (2761*d*d+2094*d-72)//8
        assert F == self.E()-comb(64*d, 2)-54*comb(u, 2)-171*u*u-1536*d*u

        def extend(num, total):
            width, extra = divmod(total, num)
            assert 0 <= width and width+int(extra > 0) <= len(stationary)-1
            counts.extend(width+(i < extra) for i in range(num))

        extend(self.c()-64*d-30*u, F)
        for r in range(self.r0, self.r1+1):
            extend(16, self.E(r+1)-self.E(r)-24*b*T)
        assert len(counts) == len(self.var)
        stop = [0]*(len(stationary)+1)
        for i, (x, y) in enumerate(self.forbidden):
            k = counts[i] + int(i < counts[i])
            rows[x] |= mask(stationary[:k]) & ~(1 << y)
            stop[0] |= 1 << x
            stop[k] ^= 1 << x
            assert (rows[x] & stat).bit_count() == counts[i]
        bits = 0
        for i, y in enumerate(stationary):
            bits ^= stop[i]
            rows[y] |= bits & ~(1 << self.var[i]) if i < len(self.var) else bits
        active_end = self.bank.start + self.c()
        events = [0]*(len(sp)+1)
        for x in self.bank:
            if x in stationary:
                target = 116*d
            elif x < active_end:
                target = self.D()
            else:
                target = self.D(self.r0+1+(x-active_end)//16) - 2*d
            k = target-self.degree(x)
            assert 0 <= k <= len(sp)
            self.free[x] = k
            rows[x] |= mask(sp[:k])
            events[0] |= 1 << x
            events[k] ^= 1 << x
        bits = 0
        for j, y in enumerate(sp):
            bits ^= events[j]
            rows[y] |= bits
        self.begin()  # Includes equality of the new and old starting weights.

    def promoted(self, t):
        a = self.r-self.r0
        return [group[t if i < 15 else t+a] for i, group in enumerate(self.lists)]

    def step(self, choices):
        for side, chosen in enumerate(choices):
            assert len(chosen) == len(set(chosen)) == self.b
            assert set(chosen) <= set(self.central(side))
            for t in chosen:
                for p in (t-self.r, t, t+self.r):
                    self.move(side, p)
        for t in range(self.b*self.j, self.b*(self.j+1)):
            group = self.promoted(t)
            assert all(self.degree(x) == self.D() for x in group)
            for i, j in TRIANGLES:
                add(self.rows, group[i], group[j])
            for x in chain(group, *(p[20*t:20*t+20] for p in self.private)):
                self.fill(x, self.D()+17)
        self.j += 1
        assert self.weight() == self.start + 2999*self.b*self.j
        all_new = mask(x for t in range(self.j*self.b) for x in self.promoted(t))
        m = self.j*self.b
        assert induced(self.rows, all_new) == 198*m*m-3*m
        assert induced(self.rows, all_new | mask(self.stationary)) == (
            comb(64*self.d, 2)+1536*self.d*m+198*m*m-3*m)

    def symmetric(self):
        size = self.A
        assert size % 8 == 0
        by = (1 << size)-1
        assert all(not (row >> i & 1) and row <= by for i, row in enumerate(self.rows))
        # Divide-and-conquer transpose of all rows at once. Pad to a power of two.
        n = 1 << (size-1).bit_length()
        work = self.rows.copy()+[0]*(n-size)
        step = n//2
        while step:
            low = ((1 << n)-1)//((1 << step)+1)
            for start in range(0, n, 2*step):
                for i in range(start, start+step):
                    z = (work[i] >> step ^ work[i+step]) & low
                    work[i] ^= z << step
                    work[i+step] ^= z
            step //= 2
        assert work[:size] == self.rows
