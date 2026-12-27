"""Unit work moves on a pausable deterministic prefix transducer.

Separate from the verdict tests. The absolute addresses and histories here
witness execution in an emulator. They are not provided to its transducer.
"""

from collections import Counter
from itertools import product

H = 13
D = 9
L = D*H
HOME = L//2
END = 46
N = 333
INITIAL = bytes((2 if s == HOME else 4 if abs(s-HOME) == END else 0)
                + ((s*29+7) % 11 < 6) for s in range(L))


class Head:
    def __init__(self, tape, start=0):
        self.tape = bytearray(tape)
        self.start = start
        self.h = start + HOME
        self.direction = self.state = self.moves = self.pauses = 0

    def configuration(self):
        return (self.h-self.start, self.direction, self.state,
                bytes(self.tape[self.start:self.start+L]))

    def unit(self, direction, held):
        # The marker track is read only. Write while the input is paused.
        self.tape[self.h] ^= self.state % 2 ^ held
        self.h += direction
        self.moves += 1
        assert self.start <= self.h < self.start+L

    def supply(self, b):
        self.state = (3*self.state + b + (self.tape[self.h] & 1) + 1) % 7
        self.pauses += 1 + self.state
        if not self.direction:
            self.direction = 2*b-1
            while not self.tape[self.h] & 4:
                self.unit(self.direction, b)
        elif b:
            while not self.tape[self.h] & 2:
                self.unit(-self.direction, b)
            while not self.tape[self.h] & 4:
                self.unit(self.direction, b)
        elif self.state in (0, 2):
            self.unit(-self.direction, b)
            self.unit(self.direction, b)
        self.tape[self.h] ^= b


def trace(bits):
    machine = Head(INITIAL)
    seen = Counter()
    out = []
    for b in bits:
        seen[machine.h] += 1
        out.append((machine.configuration(), machine.moves, seen[machine.h]))
        machine.supply(b)
    assert machine.pauses > len(bits)
    return out


def choose(d, x, y):
    i = x+d*((x-y) % (d+1))
    assert 0 <= i < d*(d+1) and i % d == x and i % (d+1) == y
    return i


class Local:
    def __init__(self, cell, ordinal, stop):
        self.h = cell
        self.bits = [int(b) for b in bin(ordinal)[2:][::-1]]
        self.stop = stop
        self.outward = 0
        self.budget = ordinal

    def tick(self):
        assert self.bits
        i = 0
        while self.bits[i] == 0:
            self.bits[i] = 1
            i += 1
        self.outward += i
        assert self.outward <= self.budget
        self.bits[i] = 0
        if i+1 == len(self.bits):
            self.bits.pop()
        return not self.bits


def restore(p, path, bits, e, slab):
    period = D+e
    bank = (INITIAL + bytes(e*H))*(D*(D+1)//period)
    start = slab//period*period*H
    machine = Head(bank, start)
    events = [Local(start+config[0], ordinal, t == p)
              for t, (config, _, ordinal) in enumerate(path[:p+1])
              if t == p or bits[t]]
    assert 1 <= len(events) <= 4
    for t in range(N+1):  # watchdog for the test
        hit = [mark for mark in events
               if mark.bits and mark.h == machine.h and mark.tick()]
        assert len(hit) <= 1
        if hit and hit[0].stop:
            assert t == p
            assert machine.h//H == slab
            assert machine.configuration() == path[p][0]
            assert machine.moves == path[p][1]
            assert all(not mark.bits for mark in events)
            assert machine.tape[:start] == bank[:start]
            assert machine.tape[start+L:] == bank[start+L:]
            return machine, len(events)
        machine.supply(int(bool(hit)))
    raise AssertionError("missed stop")


def test():
    pairs = sum(choose(d, x, y) >= 0 for d in range(1, 65)
                for x, y in product(range(d), repeat=2))
    print("block pairs", pairs)
    template = tuple(bytes(int((e and j == 0) or j in (61, 131))
                           for j in range(N)) for e in range(2))
    paths = tuple(trace(bits) for bits in template)
    bins = [(j + sum(t[j][1] for t in paths))//H for j in range(N)]
    jumps = sum(b > a+1 for a, b in zip(bins, bins[1:]))
    count = forced = apart = longest = four = seam = 0
    # Include every possible start within a group, as after a switch.
    for p in range(N):
        b0, b1 = (path[p][0][0]//H for path in paths)
        slab = choose(D, b0, b1)
        apart += b0 != b1  # equal periods and equal origins fail on these
        forced += p > 0 and bins[p-1] == bins[p]
        for e, path in enumerate(paths):
            test_head, n = restore(p, path, template[e], e, slab)
            four += n == 4
            longest = max(longest, path[p][2])
            for j in range(p, N):
                if bins[p] != bins[j]:
                    break
                assert test_head.configuration() == path[j][0]
                assert j-p + test_head.moves-path[p][1] < H
                if j+1 < N and bins[j] == bins[j+1]:
                    seam += (test_head.h % H == 0 and test_head.direction == 1
                             and path[j+1][1] > path[j][1])
                count += 1
                test_head.supply(template[e][j])
    assert jumps and apart and forced and four and longest > 300 and seam
    print("starts per parity, unequal blocks, interior starts, long jumps",
          N, apart, forced, jumps)
    print("configurations, four events, max ordinal, seam crossings",
          count, four, longest, seam)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    test()
