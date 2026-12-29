"""Check entire schedules with compressed lists and no enumeration of 2^g names."""

from collections import Counter
from random import Random

from gridcheck import active, adjacent, cells


class Axis:
    """Each instruction maps new groups to intervals in previous groups."""

    def __init__(self, g):
        self.length = [1 << g]
        self.log = []

    def full(self, i):
        return (i, 0, self.length[i])

    def apply(self, lists):
        self.log.append(lists)
        self.length = [sum(size for _, _, size in intervals) for intervals in lists]
        assert min(self.length) > 0 and len(lists) <= 3

    def cut(self, i):
        size = self.length[i]
        assert size >= 2
        return [[(i, 0, size // 2)], [(i, size // 2, size - size // 2)]]

    def split(self):
        i = self.length.index(max(self.length))
        lists = [[self.full(j)] for j in range(len(self.length))]
        self.apply(lists[:i] + self.cut(i) + lists[i+1:])
        return i

    def center(self, i):
        inside = self.cut(i) if self.length[i] > 1 else [[self.full(i)]]
        outside = [self.full(j) for j in range(len(self.length)) if j != i]
        self.apply(inside + [outside])

    def trim(self, order):
        self.apply([[self.full(i)] for i in order])

    def find(self, raw):
        group, rank = 0, raw
        for lists in self.log:
            result = None
            for i, parts in enumerate(lists):
                base = 0
                for old, start, size in parts:
                    if old == group and start <= rank < start + size:
                        assert result is None
                        result = i, base + rank - start
                    base += size
            assert result is not None
            group, rank = result
        return group, rank

    def invert(self, group, rank):
        for lists in reversed(self.log):
            for old, start, size in lists[group]:
                if rank < size:
                    group, rank = old, start + rank
                    break
                rank -= size
            else:
                raise AssertionError("bad rank")
        assert group == 0
        return rank


def prepare(axes, live, count, accepted):
    while True:
        for index, axis in enumerate(axes):
            if sum(axis.length) <= 2:
                return live, index
        for index, axis in enumerate(axes):
            if len(axis.length) < 3:
                k = axis.split()
                live = frozenset(x for x in cells(*(a.length for a in axes))
                                 if tuple(z - int(i == index and z > k)
                                          for i, z in enumerate(x)) in live)
                count["splits"] += 1
                break
        else:
            centers = live - active(live)
            assert len(centers) <= 1
            if not centers:
                return live, None
            center, = centers
            if all(a.length[z] == 1 for a, z in zip(axes, center)):
                return live, None
            for a, z in zip(axes, center):
                a.center(z)
            outside = tuple(len(a.length) - 1 for a in axes)
            live = cells(*(a.length for a in axes)) - {outside}
            count["centers"] += 1
            count["centers_after_accept"] += bool(accepted)


def encode(value, D, g):
    r = (D + g - 1) // g
    t = (r + 1).bit_length()
    ones = (1 << t) - 1
    code = []
    for i in range(g):
        piece = value >> (i * r) & ((1 << r) - 1)
        blocks = [(piece >> j) & ones for j in range(0, r, t)]
        banned = {ones ^ z for z in blocks}
        mask = next(z for z in range(ones) if z not in banned)
        code += [mask] + [mask ^ z for z in blocks]
    code += [0] * (-len(code) % 9)
    assert ones not in code
    return r, t, code


def decode(blocks, r, t, g, D):
    b = (r + t - 1) // t
    out = 0
    for i in range(g):
        start = (b + 1) * i
        mask = blocks[start]
        chunk = sum((blocks[start + j + 1] ^ mask) << (j * t) for j in range(b))
        out |= (chunk & ((1 << r) - 1)) << (i * r)
    return out & ((1 << D) - 1)


def run(n, clock, g, mode, rng):
    L = n * n
    a = n - int(clock)
    d = a - (L.bit_length() - 1)
    D, p = d + 1, d + 1 - g
    assert 1 <= p and 2 * (1 << (a - D)) == L
    value = rng.getrandbits(D)
    prefix = rng.getrandbits(g), rng.getrandbits(g)
    axes = Axis(g), Axis(g)
    live = frozenset({(0, 0)})
    r, t, code = encode(value, D, g)
    assert value == decode(code, r, t, g, D)
    ones = (1 << t) - 1
    rounds = len(code) // 9
    data = code + [0] * 27
    accepted = []
    count = Counter(schedules=1)
    was_active = True
    while True:
        live, short = prepare(axes, live, count, accepted)
        coords = [a.find(w) for a, w in zip(axes, prefix)]
        assert all(a.invert(*z) == w for a, z, w in zip(axes, coords, prefix))
        x = tuple(i for i, _ in coords)
        assert x in live
        if short is not None:
            bank = axes[short]
            listed = [bank.invert(i, j) for i, length in enumerate(bank.length)
                      for j in range(length)]
            assert prefix[short] in listed and len(listed) <= 2
            count["short"] += 1
            break
        act = active(live)
        assert x not in act or was_active
        was_active = x in act
        if was_active:
            assert code[:len(accepted)] == accepted
        slots = sorted(act)
        slots += [slots[0]] * (9 - len(slots))
        c = len(accepted) // 9
        excluded, current = set(), []
        mark = None
        for j in range(1, rounds - c + 4):
            count["rounds"] += 1
            added = set()
            offset = 9 * (c + j - 1)
            for i, u in enumerate(slots):
                offered = ones if u in excluded else data[offset + i]
                b, h = int(x[0] != u[0]), int(x[1] != u[1])
                if mode == "late":
                    # Eliminate neighbors of the actual pair only on the last
                    # check. A complete reset must keep earlier accepted rounds.
                    y = ones if b and h and j == rounds - c + 3 else offered
                elif mode == "noise":
                    y = rng.randrange(ones + 1)
                    if b == h:
                        y = y | offered if b else y & offered
                else:
                    # A fixed truth table on the three votes at each bit.
                    base = b * 4 + h * 2
                    y = ((offered if mode >> (base + 1) & 1 else 0) |
                         (ones ^ offered if mode >> base & 1 else 0))
                assert b or h or not y & ~offered
                assert not (b and h) or not offered & ~y
                if y & ~offered:
                    added.add(u)
                if offered & ~y:
                    added.update(z for z in live if adjacent(u, z))
                if y == ones and mark is None:
                    mark = u
                current.append(y)
            excluded |= added
            assert x not in excluded
            if mark is not None:
                assert mark != x
                accepted.extend(current[:9 * max(0, j - 4)])
                assert len(accepted) < len(code)
                if x in act:
                    assert code[:len(accepted)] == accepted
                remaining = live - {mark}
                keep = [sorted({z[i] for z in remaining}) for i in range(2)]
                for axis, order in zip(axes, keep):
                    axis.trim(order)
                live = frozenset((keep[0].index(z[0]), keep[1].index(z[1])) for z in remaining)
                count["resets"] += 1
                break
        if mark is None:
            accepted.extend(current[:9 * (rounds - c)])
            assert len(accepted) == len(code)
            if x in act:
                assert decode(accepted, r, t, g, D) == value
            else:
                assert live - act == {x}
                assert axes[0].length[x[0]] == 1 and axes[0].invert(x[0], 0) == prefix[0]
                count["isolated_truth"] += 1
            break
    changes = count["splits"] + count["centers"]
    assert changes <= 240 * g and count["resets"] <= 2200 * g
    assert count["rounds"] <= rounds + 4 * count["resets"] + 3
    assert 9 * t * (count["rounds"] + changes) <= 9 * t * (rounds + 9040 * g + 3)
    return count


if __name__ == "__main__":
    rng, total = Random(715), Counter()
    for n, gaps in [(32, [2, 3, 4]), (512, [2, 3, 8, 27]), (4096, [7, 32, 65])]:
        for g in gaps:
            for clock in (False, True):
                for k in range(64):
                    total.update(run(n, clock, g, 128 + 2 * k, rng))
                for _ in range(8):
                    total.update(run(n, clock, g, "noise", rng))
                total.update(run(n, clock, g, "late", rng))
    assert total["centers_after_accept"] and total["isolated_truth"] and total["short"]
    print(dict(sorted(total.items())))
