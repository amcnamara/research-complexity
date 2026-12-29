"""Structural gate check only. Fixed four-position fixture, no instance input."""
from collections import Counter
from functools import reduce
from itertools import product
from operator import xor

# Three rows, read from the least significant bit. The target is 001.
# A fourth real coordinate is followed by the single extra coordinate.
ordinary = (3, 5, 6, 4)
extra = (1, 2, 3)
names = tuple(sorted(set((0, 1) + ordinary + extra)))
coordinates = range(5)
maps = range(5)
counts = Counter()


def image(x, e):
    return reduce(xor, (c for i, c in enumerate(ordinary + (e,)) if x >> i & 1), 0)


def label(l, x):
    # Linear over five bits. Two injective, two with distinct kernel
    # directions jointly using all four real positions, and one constant.
    return (x, x ^ (x >> 1), min(x, x ^ 7), min(x, x ^ 8), 0)[l]


assert all(label(l, x ^ y) == label(l, x) ^ label(l, y)
           for l in maps for x, y in product(range(32), repeat=2))


# A nonempty row uses a ten-bit mask of separate flags, positions 2*i+value.
# OR of no rows gives zero. Never read a low flag as a positive signal.
def row(x):
    return sum(1 << (2*i + (x >> i & 1)) for i in coordinates)


def signs(r, i):
    return (r >> (2*i)) & 3


def complete(r):
    return all(signs(r, i) for i in coordinates)


def xor_pair(a, b):
    return int(bool((a & b) & 3)) | (2 * int(bool((a & 1 and b & 2) or (a & 2 and b & 1))))


def add(p, q):
    table = {}
    for a, x in p.items():
        for b, y in q.items():
            if complete(x) and complete(y):
                r = sum(xor_pair(signs(x, i), signs(y, i)) << (2*i) for i in coordinates)
                table[a ^ b] = table.get(a ^ b, 0) | r
    return table


def possible(r, bit, form):
    val = 1
    for i in coordinates:
        if form(1 << i) >> bit & 1:
            val = xor_pair(val, signs(r, i))
    return val


def has(r, where, bit):
    return bool(signs(r, where) & (1 << bit))


def store(xlist, l):
    result = {}
    for x in xlist:
        a = label(l, x)
        result[a] = result.get(a, 0) | row(x)
    return result


def or_in(result, other):
    for a, r in other.items():
        result[a] = result.get(a, 0) | r


def majority(entries):
    return sum(1 << i for i in range(10) if sum(r >> i & 1 for r in entries) >= 3)


def include(prev, i, w, k, e, target, old):
    # The constant label is genuinely allowed to create false output bits.
    out = [{} for _ in maps]
    for lam, c in product(range(2), repeat=2):
        sums = prev[k, target, old]
        if lam:
            sums = add(sums, prev[k, ordinary[i-1], old])
        if c:
            sums = add(sums, prev[k, e, old])
        for entry in sums.values():
            if not complete(entry) or not has(entry, 4, 0):
                continue
            updated = sum((1 << (2*j + (c if j == 4 else lam))) if j in (4, i-1)
                          else signs(entry, j) << (2*j) for j in coordinates)
            eq = possible(updated, w-1, lambda x: image(x, e))
            if not eq & (1 << (target >> (w-1) & 1)):
                continue
            for l in maps:
                options = [possible(updated, j, lambda x: label(l, x)) for j in coordinates]
                for a in range(32):
                    if all(options[j] & (1 << (a >> j & 1)) for j in coordinates):
                        out[l][a] = out[l].get(a, 0) | updated
    return out


def step(prev, i, w, enabled, e, target):
    # Gate only the include branch on enabled. Skip is always permitted.
    out = [dict(prev[w].get((e, target, l), {})) for l in maps]
    if w and enabled and prev[w-1]:
        for k in extra:
            ballots = [include(prev[w-1], i, w, k, e, target, l) for l in maps]
            for j in maps:
                for a in set().union(*(b[j] for b in ballots)):
                    rows = [b[j].get(a, 0) for b in ballots]
                    flags = majority(rows)
                    if flags:
                        or_in(out[j], {a: flags})
                    if not all(v == rows[0] for v in rows):
                        counts["nonunanimous rows"] += 1
    return out


def check_state(cons, prefix, w, exact):
    # Brute truth sets serve only as the independent specification.
    vectors = [x for x in range(32) if not (x & 15 & ~prefix)]
    mask = (1 << w) - 1
    assert any(len({image(x, e) & mask for x in vectors}) == 1 << w for e in extra)
    for e in extra:
        kernel = [x for x in vectors if not image(x, e) & mask]
        good = {l for l in maps if len({label(l, x) for x in kernel}) == len(kernel)}
        assert len(good) >= 3
        counts["losing maps " + str(tuple(sorted(set(maps)-good)))] += 1
        for t, l in product(names, maps):
            spec = store([x for x in vectors if not (image(x, e) ^ t) & mask], l)
            actual = cons[e, t, l]
            assert all(v & ~spec.get(a, 0) == 0 for a, v in actual.items())
            if exact:
                assert actual == spec
            counts["tables"] += 1


def final(entries):
    return any(complete(r) and has(r, 4, 0)
               and all(possible(r, j, lambda x: image(x, 0)) & (1 << int(j == 0))
                       for j in range(3)) for r in entries.values())


def replay(t, anchor):
    prev = [{} for _ in range(anchor + 1)]
    if t.bit_count() >= anchor:
        prev[0] = {(e, a, l): store((0, 16), l) for e, a, l in product(extra, names, maps)}
    for i in range(1, 5):
        now = [{} for _ in range(anchor + 1)]
        prefix = t & ((1 << i)-1)
        for w in range(anchor + 1):
            if prefix.bit_count() < w or (t >> i).bit_count() < anchor-w:
                continue
            for e, target in product(extra, names):
                tables = step(prev, i, w, (t >> (i-1)) & 1, e, target)
                for l in maps:
                    now[w][e, target, l] = tables[l]
            check_state(now[w], prefix, w, t.bit_count() == anchor)
        prev = now
    return [final(prev[anchor].get((1, 1, l), {})) for l in maps]


if __name__ == "__main__":
    for t in range(16):
        if t.bit_count() not in (2, 3):
            continue
        truth = any(image(x, 0) == 1 for x in range(16) if not x & ~t)
        results = {a: replay(t, a) for a in (2, 3)}
        assert (sum(results[t.bit_count()]) >= 3) == truth
        assert any(sum(votes) >= 3 for votes in results.values()) == truth
        counts["positive masks" if truth else "negative masks"] += 1
        if t == 7:
            assert not truth and results[2][4]
            assert all((t & ~(1 << j)).bit_count() >= 2 for j in range(4))
            print("saturated failure", results)
    assert counts["losing maps (2, 4)"] and counts["losing maps (3, 4)"]
    print("all masks", dict(counts))
