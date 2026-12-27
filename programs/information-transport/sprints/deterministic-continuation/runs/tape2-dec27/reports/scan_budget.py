"""Finite checks of stopped scans from an arbitrary head on a formerly blank tape."""

from collections import defaultdict
from itertools import product
from math import comb


def price(length, changes, alphabet=2):
    return (length * (length + 1)) ** 2 * comb(length, changes) * (alphabet - 1) ** changes


def cheap_descriptions(limit, alphabet):
    # For fixed length there are 'length' choices of the relative origin.
    count = 0
    length = 1
    while (length * (length + 1)) ** 2 < limit:
        for changes in range(length + 1):
            if price(length, changes, alphabet) < limit:
                count += length * comb(length, changes) * (alphabet - 1) ** changes
        length += 1
    assert count < limit
    return count


def read(tape, x):
    left, cells = tape
    return cells[x - left] if left <= x < left + len(cells) else 0


def observe(tape, route, limit):
    left, cells = tape
    right = left + len(cells) - 1
    lo = hi = 0
    last = None
    for j, x in enumerate(route):
        if not left <= x <= right:
            continue
        old = lo, hi
        lo, hi = min(lo, x), max(hi, x)
        small = cells[lo - left:hi - left + 1]
        if price(len(small), sum(small)) >= limit:
            assert j and old != (lo, hi)
            last = (-1 if x == lo else 1, read(tape, x))
            break
    else:
        old = lo, hi
    a, b = old
    snap = cells[a - left:b - left + 1]
    assert price(len(snap), sum(snap)) < limit
    flags = (lo == left, hi == right)
    return (a, snap, last, flags), route[:j + 1]


def replay(tape, route):
    writes = {}
    trace = []
    for x in route:
        symbol = writes.get(x, read(tape, x))
        trace.append(symbol)
        writes[x] = 1 - symbol
    return tuple(trace)


def check(limit):
    routes = set()
    for moves in product((-1, 0, 1), repeat=5):
        route = [0]
        for step in moves:
            route.append(route[-1] + step)
        routes.add(tuple(route))
    routes.add((0, -1, -2, -3, -4, -5, -6, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2))
    groups = defaultdict(lambda: (set(), set()))
    for length in range(1, 6):
        for left in range(1 - length, 1):
            for cells in product((0, 1), repeat=length):
                tape = left, cells
                for route in routes:
                    key, stopped = observe(tape, route, limit)
                    tapes, traces = groups[key]
                    tapes.add(tape)
                    traces.add((stopped, replay(tape, stopped)))
    assert len(groups) <= 4 * 5 * cheap_descriptions(limit, 2)
    hits = halts = 0
    for key, (tapes, traces) in groups.items():
        for route, trace in traces:
            for tape in tapes:
                assert replay(tape, route) == trace
                assert observe(tape, route, limit) == (key, route)
                if key[2] is None:
                    halts += 1
                else:
                    hits += 1
    assert hits and halts
    # Without the end flags the two halting observations collide.
    short, long = (0, (0,)), (0, (0, 1))
    outward, hold = (0, 1), (0, 0)
    s = observe(short, outward, limit)[0]
    t = observe(long, hold, limit)[0]
    assert s[:-1] == t[:-1] and s != t
    assert replay(short, outward) != replay(long, outward)
    return len(groups), hits, halts


if __name__ == "__main__":
    for alphabet in range(2, 9):
        for exponent in range(1, 25):
            cheap_descriptions(2 ** exponent, alphabet)
    for budget in (16, 64, 256, 1024):
        print(budget, *check(budget))
