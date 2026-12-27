"""Finite checks of the two semantic branches on arbitrary permutations.

The source verdict uses a streamed reference implementation and the red
branch uses the target bit directly. Movement and decoder costs are separate
claims. We use monotone synthetic path lengths for the routing checks.
"""
from bisect import bisect_right
from collections import Counter
from itertools import chain
from pathlib import Path
from random import Random
from runpy import run_path

parent = run_path(str(Path(__file__).resolve().parents[1]/"sb-scrambled-rows"/"words.py"))
a, m, c, answer = (parent[k] for k in ("a", "m", "c", "answer"))
A, B = (parent["rows"](s, 22) for s in range(2))
N = 5*m+4*c
R, H = 7, 41
red = [x for x in range(m) if A[x] != B[x]]
rng = Random(904183)


def layouts():
    # Each selector token encodes base, sign and copy. Its low bit
    # distinguishes the logical fields, independent of physical order.
    first = [("r", 2*i+rng.randrange(2)) for i in range(2*m)]
    second = [("r", i ^ 1) for _, i in first]
    rng.shuffle(first)
    rng.shuffle(second)
    columns = [("c", i) for i in range(4*c)]
    rng.shuffle(columns)
    payload = [("p", i) for i in range(m)]
    rng.shuffle(payload)
    mixed = list(chain.from_iterable(zip(first[::2], payload, first[1::2])))
    yield "columns-first", columns + mixed + second
    yield "split-copies", columns[::2] + mixed + second + columns[1::2]
    yield "payload-first", payload + second + columns + first
    all_slots = first + second + columns + payload
    rng.shuffle(all_slots)
    yield "shuffled", all_slots


def is_red(t):
    f, i = t
    return f == "r" and A[i//4] != B[i//4]


def positions(slots):
    return {token: j for j, token in enumerate(slots)}


def annotate(slots):
    pos = positions(slots)
    assert len(pos) == len(slots) == N
    return [(f, i//2, f != "p" and j < pos[f, i ^ 1])
            for j, (f, i) in enumerate(slots)]


def agreed(T, row, col, parity):
    return (answer(T, row//2, col//2) ^ (row & 1) ^ (col & 1)) == parity


def oracle(word, pos):
    if len(word) != N:
        return False

    def key(f, n):
        hits = [i for i in range(4*n) if word[pos[f, i]]]
        if len(hits) == 2 and hits[0] ^ 1 == hits[1]:
            return hits[0]//2
        return None

    row, col = key("r", m), key("c", c)
    if row is None or col is None:
        return False
    parity = sum(word[pos["p", i]] for i in range(m)) % 2
    return agreed(B, row, col, parity)


def source(stream, tags):
    chosen = {"r": None, "c": None}
    parity = 0
    for f, z, earlier in tags:
        bit = next(stream, None)
        if bit is None:
            return False
        if f == "p":
            parity ^= bit
        elif chosen[f] is None:
            if bit and not earlier:
                return False
            if bit:
                chosen[f] = z
        elif bit != (z == chosen[f]):
            return False
    return (next(stream, None) is None and None not in chosen.values()
            and agreed(A, chosen["r"], chosen["c"], parity))


class Layout:
    def __init__(self, order):
        self.old = annotate(order)
        sorted_red = iter(sorted(t for t in order if is_red(t)))
        target = [next(sorted_red) if is_red(t) else t for t in order]
        self.tags = annotate(target)
        self.pos = positions(target)
        self.flags = list(map(is_red, target))
        self.pivot = min(self.pos["p", i] for i in range(m))
        self.last = {f: max(j for j, (g, _, earlier) in enumerate(self.old)
                            if g == f and earlier) for f in "rc"}
        self.start = []
        self.headers = {}
        x = total = 0
        prev = -1
        for j, (_, i) in enumerate(target):
            if self.flags[j]:
                x = i//4
            coarse = (j+R*x)//H
            if coarse != prev:
                prev, start = coarse, j
                self.headers[start] = total
            self.start.append(start)
            total += self.flags[j]
        self.groups = {}
        self.words = {}
        self.stats = Counter()

    def prepare(self, u):
        # Clocks exercise both gradual movement and jumps skipping bins.
        if u in self.groups:
            return
        clocks = []
        for e in range(2):
            self.words[u, e] = bytes(int((f == "c" and u == z) or (e and j == self.pivot))
                                     for j, (f, z, _) in enumerate(self.old))
            steps = [0]
            for j, b in enumerate(self.words[u, e]):
                jump = b and (j == self.pivot or u % 2 == 0)
                steps.append(steps[-1] + (3*H if jump else int((j+e) % 3 == 0)))
            clocks.append(steps)
        times = [(j+clocks[0][j]+clocks[1][j])//H for j in range(N)]
        breaks = [j for j in range(N) if self.start[j] == j or times[j] != times[j-1]]
        self.groups[u] = breaks, clocks

    def blue(self, u, e, switched, j, suffix, omit):
        self.prepare(u)
        breaks, clocks = self.groups[u]
        base = breaks[bisect_right(breaks, j)-1]
        p = max(switched, base)
        self.stats["interior"] += switched > base
        self.stats["no-column"] += u is None
        self.stats["odd-prefix"] += e
        self.stats["immediate"] += switched == j
        assert self.start[j] == self.start[p]
        for clock in clocks:
            assert j-p + clock[j]-clock[p] < H
        # Reject immediately when a required pair no longer fits.
        if j > self.last["r"] or (u is None and j > self.last["c"]):
            self.stats["absent"] += 1
            return False
        word = self.words[u, 0 if omit else e]
        assert sum(word[:p]) <= 3
        return source(chain(word[:p], word[p:j], [1], suffix), self.old)

    def transfer(self, word, omit=False):
        stream = iter(word)
        parity = switched = 0
        u = hit = None
        wait = False
        for j, (f, z, earlier) in enumerate(self.tags):
            bit = next(stream, None)
            if bit is None:
                return False
            if f == "p":
                parity ^= bit
            elif f == "c":
                if u is None:
                    if bit:
                        if not earlier:
                            return False
                        u, switched = z, j+1
                elif bit != (z == u):
                    return False
                elif bit and hit is not None:
                    self.stats["late-col-mate"] += 1
            elif hit is None:
                if not bit:
                    continue
                if not earlier:
                    return False
                if not self.flags[j]:
                    return self.blue(u, parity, switched, j, stream, omit)
                start = self.start[j]
                rank = self.headers[start] + sum(self.flags[start:j])
                hit = 2*red[rank//4]+(z & 1)
                assert hit == z
                wait = True
            elif wait and self.flags[j]:
                assert hit == z and not earlier
                if not bit:
                    return False
                wait = False
                self.stats["split-mate"] += start != self.start[j]
            elif bit:
                return False
        return (hit is not None and not wait and u is not None
                and next(stream, None) is None and agreed(B, hit, u, parity))

    def valid(self, row, col):
        word = bytearray(N)
        for b in (0, 1):
            word[self.pos["r", 2*row+b]] = 1
            word[self.pos["c", 2*col+b]] = 1
        for i in range(m):
            word[self.pos["p", i]] = rng.randrange(2)
        word[self.pivot] ^= int(not agreed(B, row, col, sum(word) % 2))
        return word


def exercise(name, layout):
    tested = Counter()

    def check(word, tag, expected):
        assert oracle(word, layout.pos) == expected
        assert layout.transfer(word) == expected, (name, tag)
        tested[tag] += 1

    # Both signs, every row and column, with two fixed and two variable
    # column probes per signed row, and one row of each color per column.
    keys = [(r, z) for r in range(2*m) for z in
            (2*(a+1), 2*a+1, r % (2*c), rng.randrange(2*c))]
    keys.extend((r, z) for z in range(2*c) for r in (23, 477))
    for r, z in keys:
        word = layout.valid(r, z)
        check(word, "positive", True)
        if A[r//2] == B[r//2]:
            tested["omit-errors"] += int(not layout.transfer(word, omit=True))
        word[layout.pivot] ^= 1
        check(word, "parity", False)

    for r in (12, 471):
        word = layout.valid(r, 19)
        for j, (field, _, _) in enumerate(layout.tags):
            if field != "p":
                word[j] ^= 1
                check(word, "flip", False)
                word[j] ^= 1
            check(word[:j], "short", False)
        for k in (1, 17, 2*N):
            check(word + bytes(k), "extra", False)
        for f in ("r", "c"):
            broken = word.copy()
            for j, (field, _, _) in enumerate(layout.tags):
                if field == f:
                    broken[j] = 0
            check(broken, "empty", False)
        # Replace either reflected one by a hit at another signed name.
        for f, v in (("r", r), ("c", 19)):
            for copy in (0, 1):
                broken = word.copy()
                broken[layout.pos[f, 2*v+copy]] = 0
                broken[layout.pos[f, 2*(v ^ 1)+copy]] = 1
                check(broken, "wrong-mate", False)
    print(name, dict(tested), dict(layout.stats), flush=True)
    return tested, layout.stats


def test():
    assert red == list(range(m//2))
    total, coverage = Counter(), Counter()
    for name, order in layouts():
        tested, stats = exercise(name, Layout(order))
        total.update(tested)
        coverage.update(stats)
    assert all(coverage[k] for k in ("interior", "absent", "no-column", "odd-prefix",
                                     "split-mate", "immediate", "late-col-mate"))
    assert total["omit-errors"]
    print("all layouts", dict(total), dict(coverage))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    test()
