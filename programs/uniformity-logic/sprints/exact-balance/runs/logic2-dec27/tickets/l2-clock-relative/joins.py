"""Independent row calculation for short strips and exact or relaxed joins."""
from collections import Counter
from functools import cache
from itertools import product

from cuts import CARRIES, DIGITS, PAIR
from weights import candidates, schedules, weight


@cache
def transitions(tag, row, observe_left):
    p, q = PAIR[tag]
    records = Counter()
    for nxt in product(DIGITS, repeat=len(row)):
        for a in CARRIES:
            b = a
            for u, v in zip(row, nxt):
                b += p*u-q*v
                if b not in CARRIES:
                    break
            else:
                records[nxt, a if observe_left else b] += 1
    return tuple((y, c, n) for (y, c), n in records.items())


def strip(s, width, observe_left):
    rows = {(row, ()): 1 for row in product(DIGITS, repeat=width)}
    for tag in s:
        new = Counter()
        for (row, prefix), count in rows.items():
            for nxt, c, n in transitions(tag, row, observe_left):
                new[nxt, prefix+(c,)] += n*count
        rows = new
    counts = Counter()
    for (_, vector), count in rows.items():
        counts[vector] += count
    return counts


def group(counts, key):
    out = Counter()
    for vector, n in counts.items():
        out[key(vector)] += n
    return out


def dot(left, right):
    return sum(n*right[i] for i, n in left.items())


def check():
    for w in range(2, 6):
        total = Counter()
        for s in candidates(w):
            left = strip(s, w//2, False)
            right = strip(s, w-w//2, True)
            cap = max(v*right[i] for i, v in left.items())
            exact = dot(left, right)
            assert exact == weight(s)
            total["exact"] += exact
            for name, key in (("parity", lambda v: tuple(u % 2 for u in v)),
                              ("one label", lambda v: 0)):
                x, y = group(left, key), group(right, key)
                merged = dot(x, y)
                assert merged >= exact
                assert exact**2 <= len(x.keys() & y.keys())*cap*merged
                total[name] += merged
        print(w, {k: v*schedules.terminal(w) for k, v in total.items()})


if __name__ == "__main__":
    check()
