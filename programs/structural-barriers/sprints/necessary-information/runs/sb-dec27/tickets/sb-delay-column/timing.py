"""Invert all accepting source words in six scaled signed instances.
Give the clock every possible success at an exact position. Ignore all
other causes of rejection. This overestimates the real error sets.
"""
from collections import defaultdict, Counter
from itertools import product
from random import Random

m, c, L = 64, 4, 31
N, b = 5*m + 4*c, 2*m
margin = (N+L-1)//L
orders = ("ccrr", "crcr", "crrc", "rccr", "rcrc", "rrcc")
tot = Counter()


def accept(row, col):
    x, a = divmod(row, 2)
    z, beta = divmod(col, 2)
    return a ^ beta == (0, x & 1, (x >> 1) & 1, (x ^ (x >> 1)) & 1)[z]


def positions(order):
    random = Random(1717)
    # A second signed pair is one rate farther in both coordinates.
    p, r = 80, 200
    before = range(2, p)
    mid = range(p + L + 1, r)
    after = range(r + L + 1, N-20)
    windows = [before, mid, after]
    forbidden = {p % L, r % L}
    cols = []
    groups = [order[:i].count("r") for i, s in enumerate(order) if s == "c"]
    for _ in range(2*c):
        pair = []
        for side in groups:
            options = [v for v in windows[side] if v % L not in forbidden and
                       (not pair or v >= pair[0]+30)]
            # Reserve a later position when both hits lie in one interval.
            if groups[0] == groups[1] and not pair:
                options = [v for v in options if v < windows[side][-1]-40]
            t = random.choice(options)
            pair.append(t)
            forbidden.add(t % L)
        cols.append(tuple(pair))
    used = {u for pair in cols for u in pair}
    rows = [None] * b
    rows[0], rows[8] = (p, r), (p+L, r+L)
    free = sorted(set(range(N)) - used - set(rows[0]) - set(rows[8]))
    random.shuffle(free)
    for i in range(b):
        if rows[i] is None:
            rows[i] = tuple(sorted((free.pop(), free.pop())))
    assert len(free) == m and len({u % L for u in used}) == 4*c
    first = sorted(range(b), key=rows.__getitem__)
    last = list(range(b))
    random.shuffle(last)
    for a, j in ((0, 33), (8, 37)):
        k = last.index(a)
        last[k], last[j] = last[j], last[k]
    return rows, cols, first, last


def plan(p, r, j, t, u, pair, i):
    # Derive all delays using only the shift and residue of the late slot.
    h, rem = t-r//L, r % L
    prev_p = max([-1]+[x for x in pair if x < p])
    prev_r = max([p]+[x for x in pair if p < x < r])
    after = min([N]+[x for x in pair if x > r])
    slacks = ((b-1-j+u)*i*L - (p-prev_p-1),
              (2*c-1-u+2*m-b+h)*L - rem + prev_r + 1,
              (b-1-h)*L + rem - after + 1)
    specs = {}
    for event, slack, rate in zip((p, r, after), slacks, (i*L, L, L)):
        delay = (slack+rate-1)//rate
        specs[event] = (delay, (-slack) % rate, rate)
    return specs


def run(schedule, specs, gaps):
    virtual = []
    real = iter(gaps)
    prev = -1
    for t in schedule:
        if t in specs:
            delay, rem, rate = specs[t]
            g = next(real)
            if g < delay:
                return None
            x = prev+1+rem+rate*(g-delay)
        else:
            x = t
        if x <= prev:
            return None
        virtual.append(x)
        prev = x
    return tuple(virtual)


def inverse(schedule, specs, image):
    prev = -1
    found = []
    for t, x in zip(schedule, image):
        if t in specs:
            delay, rem, rate = specs[t]
            count, residual = divmod(x-prev-1-rem, rate)
            if count < 0 or residual:
                return None
            found.append(delay+count)
        elif x != t:
            return None
        prev = x
    return tuple(found)


def check(order):
    rows, cols, first, last = positions(order)
    forbidden = {v % L for pair in cols for v in pair}
    images = {tuple(sorted((*rows[s], *cols[v], N))) for s in range(b)
              for v in range(2*c) if accept(s, v)}
    assert len(images) == 4*m*c//2
    seen = Counter()
    for j, s in enumerate(first):
        p, r = rows[s]
        t = last.index(s)
        if j >= b-margin or not margin <= t < b-margin or (
                p % L in forbidden or r % L in forbidden):
            assert s != 0
            continue
        for u, parity in product(range(2*c), range(2)):
            pair = cols[u ^ parity]
            desired = (b-1-j+u, 2*c-1-u+2*m-b+t, b-1-t)
            assert min(desired) >= margin
            schedule = sorted([*pair, p, r, N])
            shape = "".join("r" if x in (p, r) else "c" for x in schedule[:-1])
            if s == 0:
                assert shape == order
            good = accept(s, u ^ parity)
            counts = defaultdict(set)
            for i in range(1, 5):
                specs = plan(p, r, j, t, u, pair, i)
                assert all(a >= 0 and 0 <= rem < rate for a, rem, rate in specs.values())
                assert run(schedule, specs, desired) == tuple(schedule)
                tot["schedules"] += 1
                for image in images:
                    tot["inversions"] += 1
                    gaps = inverse(schedule, specs, image)
                    if gaps is None:
                        continue
                    assert run(schedule, specs, gaps) == image
                    assert all(col in image for col in pair)
                    counts[gaps].add(i)
            assert len(counts.pop(desired, ())) == 4*good
            for gaps, starts in counts.items():
                assert len(starts) == 1
                seen[shape] += 1
                tot["false accepts"] += 1
                if sum(gaps) != sum(desired):
                    tot["wrong length"] += 1
    assert seen[order], order
    print(order, "malformed hits of that order", seen[order])


if __name__ == "__main__":
    for shape in orders:
        check(shape)
    print(dict(tot))
