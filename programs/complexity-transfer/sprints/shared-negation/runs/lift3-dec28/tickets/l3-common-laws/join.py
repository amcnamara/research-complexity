"""Exercise a common exchange followed by different local rank histories.

Two versions exchange coded coordinates using different protecting projections.
Use a single auxiliary bit, two boundary and two lookahead bits. The small code
has two unprotected coordinates. This check tests the noiseless exchange.
"""
from collections import Counter
from functools import cache
from itertools import product

NAMES = (0, 1, 2, 4, 8, 16)
AUX = 32
COUNTS = Counter()


def prefix(j, r):
    return sum(1 << i for i in ((0, 1, 2, 3, 4), (0, 2, 1, 3, 4))[j][:r])


def bound(r):
    return 3 << (r-1)


def key(x, r):
    return ((x & bound(r)) >> (r-1)) | (4 if x & AUX else 0)


def fiber(w, j, r, e, name):
    return frozenset(y | (c*AUX) for y in w for c in (0, 1)
                     if not (y ^ c*e ^ name) & prefix(j, r))


def add(a, b):
    return frozenset(x ^ y for x in a for y in b)


def combo(table, mask, name=0, plus=add):
    out = table[name]
    for u in NAMES[1:]:
        if mask & u:
            out = plus(out, table[u])
    return out


@cache
def affine(a, b):
    sums = add(a, b)
    if not sums:
        return sums
    x = min(sums)
    out = {x}
    for y in sums:
        out |= {t ^ x ^ y for t in out}
    return frozenset(out)


def exchange(w, j, r, e, trim):
    src = 1-j
    sender = {}
    for offset in (0, 1):
        bit = 1 << (r+1+offset)
        sender[offset] = {}
        for name in NAMES:
            rows = fiber(w, src, r, e, name)
            assert len(rows) == len({key(x, r) for x in rows})
            sender[offset][name] = frozenset(
                key(x, r) | (8 if x & bit else 0) for x in rows
                if not trim or (x+name+offset) % 7)
    out = {}
    for name in NAMES:
        keep = set()
        for row in fiber(w, j, r, e, name):
            z = row & 31
            adjustment = e if row & AUX else 0
            adjustment ^= (name ^ adjustment ^ z) & bound(r)
            if ((name ^ adjustment) ^ z) & prefix(src, r):
                raise AssertionError("incorrect projected equation")
            got = row & (bound(r) | AUX)
            for offset, tables in sender.items():
                answers = combo(tables, adjustment, name, affine)
                reply = {a >> 3 for a in answers if (a & 7) == key(z, r)}
                assert reply <= {(z >> (r+1+offset)) & 1}
                COUNTS["requests"] += 1
                if not reply:
                    COUNTS["silent"] += 1
                    assert trim
                    break
                got |= next(iter(reply)) << (r+1+offset)
            else:
                keep.add(got)
        out[name] = frozenset(keep)
    return out


def move(tab, j, r, e, v, inc, left):
    nxt = {}
    nr = r+inc
    mask = ((1 << (nr+left)) - (1 << (nr-1))) | AUX
    new_row = prefix(j, nr) ^ prefix(j, r)
    # This tiny swap reaches a full boundary radius to the left. Test the
    # new row before trimming, preserving the old left bit until this point.
    assert not new_row & ~(bound(r) | mask)
    for name in NAMES:
        found = set()
        if not inc:
            found = {x & mask for x in tab[name]}
        else:
            for c, b in product((0, 1), repeat=2):
                for x in combo(tab, b*v ^ c*e, name):
                    if x & AUX:
                        continue
                    y = x ^ b*v
                    if not (y ^ c*e ^ name) & new_row:
                        found.add((y & mask) | c*AUX)
        nxt[name] = frozenset(found)
    return nxt


def run():
    for f, g in product(range(8), repeat=2):
        def lift(x):
            return x | (((x & f).bit_count() % 2) << 3) | (((x & g).bit_count() % 2) << 4)

        old = frozenset(lift(x) for x in (0, 1, 6, 7))
        for j, e, trim in product((0, 1), (1, 6, 21), (False, True)):
            at_entry = {r: exchange(old, j, r, e, trim) for r in (1, 2)}
            # On one order a false low rank can catch up before a real increment.
            for order in ((1, 4), (4, 1)):
                states, w = at_entry, old
                for left, a in zip((2, 1), order):
                    v = lift(a)
                    w = w | {x ^ v for x in w}
                    true = len(w).bit_length()-1
                    acc = {}
                    for r, tab in states.items():
                        for inc in (0, 1):
                            nr = r+inc
                            if nr < true-1 or nr > true:
                                continue
                            new = move(tab, j, r, e, v, inc, left)
                            if nr in acc:
                                COUNTS["merges"] += 1
                                new = {name: new[name] | acc[nr][name] for name in NAMES}
                            acc[nr] = new
                    states = acc
                    for r, tab in states.items():
                        mask = ((1 << (r+left)) - (1 << (r-1))) | AUX
                        for name in NAMES:
                            expected = {x & mask for x in fiber(w, j, r, e, name)}
                            assert tab[name] <= expected
                            COUNTS["upper"] += 1
                            if r == true and not trim:
                                assert tab[name] == expected
                                COUNTS["exact"] += 1
    return dict(COUNTS)


if __name__ == "__main__":
    print(run())
