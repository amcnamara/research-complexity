"""One fixed four-column comparison of both ways of moving a coordinate.

This isolates a communication step. The tables are sets of compressed rows
with exact boundary labels. No full vector is used in a reply or translation.
"""
from collections import Counter
from functools import lru_cache, reduce
from itertools import combinations
from operator import xor

# First five bits give an even-parity subspace. Independent higher bits
# are not needed for separation and serve as checks of the code outputs.
cols = (1+16+32, 2+16+64, 4+16+32+128, 8+16+64+128)
images = [reduce(xor, (c for i, c in enumerate(cols) if m >> i & 1), 0)
          for m in range(16)]
targets = (images[7], 16)
units = tuple(1 << i for i in range(8))
names = (0,) + units + targets
forms = (1, 2, 3, 1, 2, 3)
stats = Counter()
S, Z = 256, 512


def possible(bit):
    return 1 << bit


def decide(word, offset):
    result = 0
    for value in range(4):
        matches = sum(bool(guess & possible((f & value).bit_count() % 2))
                      for f, guess in zip(forms, word))
        if matches >= 5:
            result |= possible((value >> offset) & 1)
    return result


def route(start, end, options):
    # Two-row projections sharing a fixed early part. Each step
    # changes one row; take a detour when both endpoints agree.
    middle = options[(options.index(start)+1) % len(options)]
    for a, b in ((start, middle), (middle, end)):
        while a != b:
            u = min(set(a)-set(b))
            v = min(set(b)-set(a))
            yield u, v
            a = tuple(sorted((set(a)-{u}) | {v}))


@lru_cache(None)
def plus(x, y):
    return frozenset(a ^ b for a in x for b in y)


def joined(table, h, increments):
    out = table[h]
    for u in increments:
        out = plus(out, table[u])
    return out


def convert(table, u, v, extras):
    # The old equation for coordinate u is removed. A unit there
    # fixes precisely that old row without changing the retained ones.
    nxt = {}
    for h in names:
        for new in extras:
            rows = set()
            for old in extras:
                for bit in (0, 1):
                    for fix in (0, 1):
                        inc = ([new] if bit else []) + ([u] if fix else [])
                        for x in joined(table[old], h, inc):
                            if x & Z:
                                continue
                            if (x ^ (bit*new) ^ h) & v:
                                continue
                            rows.add(x | (Z*bit))
            nxt.setdefault(new, {})[h] = frozenset(rows)
    return nxt


def check(actual, rank, source, full):
    exact = len(source) == len(full) and rank == actual.bit_count()
    early = (1 << (rank-2))-1
    zone = units[rank-2:rank+2]
    boundary = sum(zone)
    options = list(combinations(zone, 2))
    group, offset = divmod(rank+2, 2)  # fresh zero-based position
    extras = units[:rank+2]

    def compressed(j, y, z):
        bit = (((y >> (2*group)) & forms[j]).bit_count()) % 2
        return (y & boundary) | (bit*S) | (z*Z)

    def spec(j, pair, support):
        sel = early | sum(pair)
        return {e: {h: frozenset(compressed(j, y, z)
                                 for y in support for z in (0, 1)
                                 if not (y ^ z*e ^ h) & sel)
                    for h in names} for e in extras}

    native = [spec(j, a, source) for j, a in enumerate(options)]
    for j in range(6):
        if exact:
            assert any(all(part.values()) for part in native[j].values())
    for dest, at in enumerate(options):
        shifted = []
        for j, start in enumerate(options):
            temp = native[j]
            current = set(start)
            for u, v in route(start, at, options):
                temp = convert(temp, u, v, extras)
                current = (current-{u}) | {v}
                truth = spec(j, current, full)
                for e in extras:
                    for h in names:
                        assert temp[e][h] <= truth[e][h]
                        if exact:
                            assert temp[e][h] == truth[e][h]
                        stats["intermediate tables"] += 1
            assert current == set(at)
            shifted.append(temp)
        accepted = set()
        for e in extras:
            for h in names:
                for rec in native[dest][e][h]:
                    z = int(bool(rec & Z))
                    edge = rec & boundary
                    # Full vectors are used only in the external specification.
                    pre = [y for y in full if (y & boundary) == edge
                           and not ((y ^ h ^ e*z) & (early | sum(at)))]
                    assert len(pre) == 1
                    y, = pre
                    expected = possible(y >> (rank+2) & 1)
                    through, by_name, naive = [], [], []
                    adjustment = (h ^ e*z ^ edge) & boundary
                    inc = ([e] if z else []) + [u for u in zone if adjustment & u]
                    for j in range(6):
                        staged = direct = wrong = 0
                        for old in extras:
                            for x in joined(native[j][old], h, inc):
                                if not x & Z and x & boundary == edge:
                                    direct |= possible(int(bool(x & S)))
                            for x in native[j][old][h]:
                                if not x & Z:
                                    wrong |= possible(int(bool(x & S)))
                        for x in shifted[j][e][h]:
                            if x & (boundary | Z) == edge | z*Z:
                                staged |= possible(int(bool(x & S)))
                        target = possible(int(bool(compressed(j, y, 0) & S)))
                        assert not ((direct | staged) & ~target)
                        if exact:
                            assert direct == staged == target
                        by_name.append(direct)
                        through.append(staged)
                        naive.append(wrong)
                    if decide(naive, offset) & ~expected:
                        stats["naive wrong flags"] += 1
                    # Every sender can be adversarial for some destination.
                    # All four messages on the bad path are tried separately.
                    for values in (by_name, through):
                        for broken in range(6):
                            for bad in range(4):
                                word = values.copy()
                                word[broken] = bad
                                if not exact:
                                    word[(broken+1) % 6] = 0
                                recovered = decide(word, offset)
                                assert not recovered & ~expected
                                if exact:
                                    assert recovered == expected
                                stats["fault checks"] += 1
                                if not recovered:
                                    stats["undelivered"] += 1
                    if (not z and h in targets and (h & boundary) == edge
                            and decide(through, offset) == possible(h >> (rank+2) & 1)):
                        accepted.add(h)
        assert accepted <= set(full)
        if exact:
            assert accepted == set(targets).intersection(full)
            stats["hits"] += len(accepted)
            stats["misses"] += len(targets)-len(accepted)


for mask in (7, 11, 13, 14, 15):
    enabled = [y for i, y in enumerate(images) if not i & ~mask]
    check(mask, mask.bit_count(), enabled, enabled)
# On the larger mask, merge all four size-three subsets at the low rank.
# The all-four vector is absent. Some other replies are silenced above.
check(15, 3, images[:-1], images)
assert stats["naive wrong flags"] and stats["undelivered"] and stats["hits"] and stats["misses"]
print(dict(stats))
