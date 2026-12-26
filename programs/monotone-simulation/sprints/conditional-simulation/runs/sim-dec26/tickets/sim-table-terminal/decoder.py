"""Finite checks for the positive count decoder. No graph predicate is used."""
from collections import Counter
from functools import cache
from itertools import product
from random import Random

checks = Counter()
rng = Random(412)


@cache
def matrix(h):
    if h == 0:
        return (1,)
    d = 1 + (h-1) * 2**(h-1)
    a = matrix(h-1)
    mask = (1 << d)-1
    top = tuple(b | b << d | 1 << (2*d+i) for i, b in enumerate(a))
    bottom = tuple(b | (mask ^ b) << d for b in a)
    return top + bottom + (mask << d,)


def recover(h, totals):
    if not h:
        return totals[0]
    d = 1 + (h-1) * 2**(h-1)
    r = 2**h-1
    xs, ys, z = [], [], 0
    for i, (u, v) in enumerate(zip(totals[:r], totals[r:2*r])):
        x, bit = divmod(u + v - totals[-1], 2)
        xs.append(x)
        ys.append(u-x-bit)
        z |= bit << i
    return recover(h-1, xs) | (recover(h-1, ys) << d) | (z << (2*d))


for level in range(8):
    d = 1 + level * 2**level
    assert len(matrix(level)) == 2**(level+1)-1
    cases = range(1 << d) if level <= 2 else (rng.getrandbits(d) for _ in range(100))
    for x in cases:
        row = [(x & q).bit_count() for q in matrix(level)]
        assert recover(level, row) == x
        checks["recover"] += 1


def lines(s, row, h):
    x, y = row
    return [frozenset((u, v) for u in range(s) for v in range(s)
                      if u != x and v-y == slope*(u-x))
            for slope in range(h)]


def controls(s, h):
    rows = list(product(range(s), repeat=2))
    all_lines = set()
    for row in rows:
        seen = set()
        for j, neighbors in enumerate(lines(s, row, h)):
            assert not seen.intersection(neighbors)
            seen.update(neighbors)
            all_lines.add((j, neighbors | {row}))
            checks["lines"] += 1
    assert len(all_lines) <= h*(h+1)*s//2


def tiny(s, d, g):
    # A small independent monotone implementation. Use row truth tables
    # for exact-subtotal decoding here only. Test all genuine inputs.
    rows = list(product(range(s), repeat=2))
    qs = matrix(1) if d == 3 else matrix(0)
    row_mask = (1 << d)-1
    for words in product(range(1 << d), repeat=len(rows)):
        raw = dict(zip(rows, words))
        sizes = {r: v.bit_count() for r, v in raw.items()}
        meas = {r: [((v & q).bit_count(), (v & (row_mask ^ q)).bit_count())
                    for q in qs] for r, v in raw.items()}
        for target in rows:
            groups = lines(s, target, g+1)
            unused = set(rows).difference(*groups)
            for c in range(d):
                rest = sum(sizes[r] for r in unused)
                bit = raw[target] >> c & 1
                total = rest
                for group in groups:
                    n = sum(sizes[r] for r in group)
                    col = sum(raw[r] >> c & 1 for r in group | {target})
                    # A candidate row word needs both threshold rails for
                    # every count, with the other rows included in the dual.
                    def zero_cert(r, t):
                        others = sum(sizes[e] for e in group if e != r)
                        for z in range(1 << d):
                            if z >> c & 1:
                                continue
                            if all(p >= (q & z).bit_count() and
                                   comp + others + (q & z).bit_count() >= t
                                   for q, (p, comp) in zip(qs, meas[r])):
                                return True
                        return False

                    passes = [col + sum(zero_cert(r, t) for r in group) > len(group)
                              for t in range(n+1)]
                    assert passes[n] == bit
                    total += sum(any(passes[i:]) for i in range(n+1))
                    checks["scores"] += 1
                w = sum(sizes.values())
                for a in range(max(0, w-g), w+1):
                    assert (total >= a+g+1) == bit
                    checks["band"] += 1


for side in range(2, 13):
    for count in range(1, 8):
        controls(side, count)
tiny(2, 3, 1)
tiny(3, 1, 2)

# Adversarial lower guesses, no table consistency assumed below exact n.
for g in range(1, 4):
    for ns in product(range(3), repeat=g+1):
        for b in (0, 1):
            for vals in product(*(range(n+1) for n in ns)):
                # Every deficient score from 0 to n is possible off the pin.
                z = sum(n+1 for n in ns) if b else sum(vals)
                for slack in range(g+1):
                    assert (z >= sum(ns)-slack+g+1) == b
                    checks["arbitrary"] += 1
                if not b and vals == ns and sum(ns[:-1]) >= g:
                    # With only g lines and threshold a+g, g exact losses tie.
                    a = sum(ns[:-1])-g
                    assert sum(vals[:-1]) == a+g
                    checks["short_tie"] += 1
print(dict(checks))
