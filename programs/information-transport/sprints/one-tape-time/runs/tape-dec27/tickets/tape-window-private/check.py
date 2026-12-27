"""Finite checks for the private-window ticket. Run with python3 -B check.py."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random
from typing import NamedTuple


# Toy specialization with two private choices followed by three input bits.
# The table gets the finite state, one bit, one exposed symbol and at the
# first two steps only, a coin. No time or head position is passed to it.
def step(q, bit, symbol, coin):
    phase, *args = q
    if phase == "draw":
        j, = args
        assert coin in (0, 1)
        return (("draw", 1) if j == 0 else ("copy",)), coin, 1, 0
    assert coin is None
    if phase == "copy":
        if symbol != 2:
            return ("copy",), symbol, 1, 1
        return ("back", 0, 4), bit, -1, 0
    assert symbol == 2
    if phase == "back":
        i, j = args
        if i == j:
            return ("carry", i, j, bit), bit, 0, 0
        return ("back", i, j - 1), bit, -1, 0
    if phase == "carry":
        i, j, flag = args
        if j == 0:
            return ("scan", i, 0, flag), bit, 0, 0
        return ("carry", i, j - 1, flag), bit, -1, 0
    if phase == "scan":
        i, j, flag = args
        if j == 4:
            if i == 0:
                return ("back", 1, 4), bit, 0, 0
            return ("decide",), bit, 1, 0
        return ("scan", i, j + 1, flag), bit, 1, 0
    assert phase == "decide"
    return ("accept",), bit, 0, 0


class Visit(NamedTuple):
    state: tuple
    head: int
    pos: int
    exposed: int
    read: int
    coin: object
    action: tuple

    def port(self):
        return self[:4]


def run(u, x):
    q, head, pos, coins = ("draw", 0), 0, 0, iter(u)
    tape, history = [0] * 6, []
    while q != ("accept",):
        assert 0 <= head < 6 and 0 <= pos <= 3
        symbol = 2 if pos == 3 else x[pos]
        coin = next(coins) if q[0] == "draw" else None
        action = step(q, tape[head], symbol, coin)
        history.append(Visit(q, head, pos, symbol, tape[head], coin, action))
        q, tape[head], move, advance = action
        head += move
        pos += advance
    assert tuple(tape[:5]) == u + x and pos == 3 and next(coins, None) is None
    return history


def masks(histories, a, r, mode):
    """One mask of possible donors for each component of forced equalities.

    Visits are synchronous on all paths. At a cut needing a common port
    the previous donor must expose the actual next symbol too, even when
    the previous action was an advance. At all other cuts in the batch
    with unequal reference port the donor must persist. No cell can be
    written on any path strictly between its consecutive visits.
    """
    h, ref = histories[a], histories[r]
    size = len(h)
    edges = [set() for _ in h]
    choices = []
    prior, last = {}, {v.head: t for t, v in enumerate(h)}
    start = 6 if mode == "late" else 0  # First back step at end marker.
    assert h[6].state == ("back", 0, 4)

    def same(s, t):
        edges[s].add(t)
        edges[t].add(s)

    for t, v in enumerate(h):
        guard = t >= start and mode != "no_control"
        check_next = guard and t + 1 < size
        choices.append(sum(1 << j for j, path in enumerate(histories)
                           if v == path[t] and (not check_next or
                                                path[t+1].port() == h[t+1].port())))
        if guard and t > start and v.port() != ref[t].port():
            same(t-1, t)
        k = v.head
        if k in prior:
            s = prior[k]
            assert h[s].action[1] == v.read and ref[s].action[1] == ref[t].read
            if (mode != "no_cell" and s >= start and v.read != ref[t].read
                    and not (mode == "no_last" and k == 4 and t == last[k])
                    and not (mode == "no_finals" and t == last[k])):
                same(s, t)
        prior[k] = t

    # Every component must have at least one donor matching all its steps.
    unseen, out = set(range(size)), []
    while unseen:
        component = [unseen.pop()]
        allowed = (1 << len(histories)) - 1
        for t in component:
            allowed &= choices[t]
            more = edges[t] & unseen
            unseen.difference_update(more)
            component.extend(more)
        assert allowed & (1 << a)
        out.append((component, allowed))
    return out


def violations(paths, target, ref, donors):
    """Direct replay check independent of grouping into components."""
    a, r, last = paths[target], paths[ref], {}
    assert len(a) == len(donors)
    failed = []
    for t, d in enumerate(donors):
        v = paths[d][t]
        assert v == a[t]
        if t and donors[t-1] != d:
            assert paths[donors[t-1]][t].port() == v.port() == r[t].port()
        if v.head in last:
            s = last[v.head]
            assert a[s].action[1] == v.read
            if donors[s] != d:
                assert all(r[k].head != v.head for k in range(s+1, t))
                if r[s].action[1] != v.read:
                    failed.append((v.head, s, t))
        last[v.head] = t
    return failed


def witnesses(paths, tests, example):
    group, r, a = example
    assert len(group) == 3 and group[0] == r
    # Two different nonreference donors contribute successive fresh bits.
    mixed = [group[1], group[2]] + [r] * (len(paths[r]) - 2)
    assert violations(paths, r, r, mixed) == []
    donors = [None] * len(paths[a])
    for component, allowed in tests[a, r]:
        d = next(j for j in group if allowed & (1 << j))
        for t in component:
            donors[t] = d
    failed = violations(paths, a, r, donors)
    assert len(failed) == 1 and failed[0][0] == 4
    assert failed[0][2] == max(t for t, v in enumerate(paths[a]) if v.head == 4)
    print("  last violation (cell, previous, final)", failed[0],
          "donors", "".join(str(group.index(j)) for j in donors))


def replay():
    frames = list(product(list(product(range(2), repeat=2)),
                          list(product(range(2), repeat=3))))
    histories = [run(*f) for f in frames]
    assert all([(v.head, v.pos) for v in row] ==
               [(v.head, v.pos) for v in histories[0]] for row in histories)
    modes = ("both", "late", "no_control", "no_cell", "no_finals", "no_last")
    supplies = []
    for size in (2, 3):
        for group in combinations(range(len(frames)), size):
            if len({frames[i][1] for i in group}) != size:
                continue
            separated = len({frames[i][0] for i in group}) == size
            supplies.append((group, sum(1 << i for i in group), separated))
    print("binary histories", len(histories), "steps each", len(histories[0]))
    print("supplies", len(supplies), "distinct labels", sum(s for _, _, s in supplies))
    for mode in modes:
        tests = {(a, r): masks(histories, a, r, mode)
                 for a in range(len(frames)) for r in range(len(frames))}
        failures = Counter()
        example = None
        for group, donors, separated in supplies:
            for r in group:
                for a in range(len(frames)):
                    if donors & (1 << a):
                        continue
                    if not all(donors & allowed for _, allowed in tests[a, r]):
                        continue
                    failures[separated] += 1
                    if separated and example is None:
                        example = (group, r, a)
        print(mode, "new histories by supply and reference",
              "distinct", failures[True], "repeated", failures[False])
        if example:
            group, r, a = example

            def show(j):
                u, x = frames[j]
                return "".join(map(str, u)) + "/" + "".join(map(str, x))

            print("  example", *(show(j) for j in group), "ref", show(r), "new", show(a))
        if mode == "no_last":
            witnesses(histories, tests, example)
        if mode in ("both", "late"):
            assert failures[True] == 0 and failures[False] > 0
        else:
            assert failures[True] > 0


def mul(x, y, d):
    total = 0
    for _ in range(d):
        total ^= x * (y & 1)
        y >>= 1
        x <<= 1
        if x >> d:
            x ^= (1 << d) | (1 << (d // 2)) | 1
    return total


def long_product(x, y, d):
    # Separate check by polynomial long division.
    full = 0
    for i in range(d):
        if (x >> i) & 1:
            full ^= y << i
    modulus = 1 + (1 << (d // 2)) + (1 << d)
    while full.bit_length() > d:
        full ^= modulus << (full.bit_length() - d - 1)
    return full


def fingerprints():
    rng = Random(7529)
    for d in (2, 6, 18):
        size = 1 << d
        pairs = (product(range(size), repeat=2) if d <= 6 else
                 ((rng.randrange(size), rng.randrange(size)) for _ in range(5000)))
        for x, y in pairs:
            assert mul(x, y, d) == long_product(x, y, d)
            assert (mul(x, y, d) != 0) == (x != 0 and y != 0)
    points = range(4)
    codes = {}
    for word in product(points, repeat=3):
        codes[word] = set()
        for u in points:
            h = 0
            for digit in word:
                h = mul(h, u, 2) ^ digit
            codes[word].add((u, h))
    counts = Counter(len(a & b) for a, b in combinations(codes.values(), 2))
    assert max(counts) == 2
    print("colliding ordered seed pairs for different three-block words", sorted(counts.items()))


def moments():
    checked = 0
    for R, m in product((1, 2, 4, 8), range(2, 6)):
        for g in range(1, R+1):
            mu = Fraction(comb(m, 2) * g, R ** 2)
            triples = Fraction(6 * comb(m, 3) * g, R ** 3)
            disjoint = 6 * comb(m, 4) * Fraction(g, R ** 2) ** 2
            hist = Counter(sum(comb(k, 2) for k in map(draw.count, range(g)))
                           for draw in product(range(R), repeat=m))
            total = R ** m
            assert sum(i * k for i, k in hist.items()) == total * mu
            assert sum(i*i*k for i, k in hist.items()) == total * (mu + triples + disjoint)
            assert Fraction(total - hist[0], total) >= mu / (2 + 3 * mu)
            checked += 1
    print("exact first and second moments and event bound", checked, "cases")


if __name__ == "__main__":
    replay()
    fingerprints()
    moments()
