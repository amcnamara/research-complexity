"""Finite checks for multiple cut arrays and their common product replays."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def scales():
    # Exact strict inequalities, including the costs of endpoints and menus.
    assert 3*33*512 < 2**16
    assert 4*12 + 11 < 63 and 3*396 < 2**11
    assert 2*3*34*4096 < 2**20
    assert F(1, 128) + F(10, 4096) + F(1, 64) < F(1, 32)
    assert F(1, 16) + F(1, 12) + F(65, 4096) + F(1, 32) < F(1, 5)
    for z in (12, 13, 48, 127, 513, 1024, 4096):
        m = 33*z
        e = (z+11)//12
        assert comb(m, e) << (64*m-63*e) < 1 << (64*m-4*z)
    return 7


def sample_bound():
    # Every nonempty subfamily of the 3-cube. Test the exact finite bound.
    sets = tuples = strict = 0
    for flags in range(1, 1 << 8):
        family = [x for x in range(8) if flags >> x & 1]
        sets += 1
        for r in range(2, 5):
            counts = Counter()
            for a in product(family, repeat=r):
                diff = 0
                for x in a[1:]:
                    diff |= x ^ a[0]
                counts[3 - diff.bit_count()] += 1
                tuples += 1
            for e in range(1, 4):
                cap = comb(3, e) * 2**(e + r*(3-e))
                assert sum(n for b, n in counts.items() if b >= e) <= cap
                if cap < len(family)**r:
                    strict += 1
                    assert min(counts) < e
    return sets, tuples, strict


# Two logical rows of eight. Each consists of two four-bit weight-two blocks.
# Two writable copies in different orders and orientations, with end sentinels.
LAYOUT = ((1, False), (0, False), (0, True), (1, True))
ORDER = [(2*r+j, rev) for r, rev in LAYOUT for j in ((1, 0) if rev else (0, 1))]
BLOCKS = tuple(tuple(int(j in p) for j in range(4)) for p in combinations(range(4), 2))


def choice(word):
    return 4*(word[0][0] ^ word[3][1]) + 2*(word[1][2] ^ word[3][0]) + word[2][1]


def array(word, tag):
    out = []
    for i, (block, rev) in enumerate(ORDER):
        for p in range(4):
            b = word[block][3-p if rev else p]
            # The two letters can depend on copy, block and physical position.
            flag = tag >> ((i+p) % 3) & 1
            out.append((b ^ (p*i % 2)) + (2*b*flag))
    return tuple(out)


def run(tape):
    # A fully specified marker trace. Subsequent visits read earlier writes.
    state = 0
    tape = list(tape)
    rec = [[] for _ in ORDER]
    for back in (False, True, False):
        order = range(len(ORDER))
        for i in reversed(order) if back else order:
            entry = state
            cells = range(i*4, i*4+4)
            for j in reversed(cells) if back else cells:
                state ^= tape[j]
                tape[j] ^= (1 + (2 if back else 0))
            rec[i].append((entry, state, back))
    return tuple(map(tuple, rec)), state


def replay():
    groups = defaultdict(list)
    menu = {}
    for x in product(BLOCKS, repeat=4):
        menu[x] = list(dict.fromkeys(array(x, t) for t in range(8)))
        groups[run(array(x, choice(x)))].append(x)
    log = Counter()
    for record, group in groups.items():
        log["groups"] += 1
        log["words"] += len(group)
        first = group[0]
        second = max(group, key=lambda x: sum(u != v for a, b in zip(x, first)
                                               for u, v in zip(a, b)))
        anchors = [first, second]
        fixed = [(i, j) for i, j in product(range(4), repeat=2)
                 if first[i][j] == second[i][j]]
        refined = defaultdict(list)
        for x in group:
            refined[tuple(x[i][j] for i, j in fixed)].append(x)
        for part in refined.values():
            labels = defaultdict(list)
            for x in part:
                labels[tuple(menu[y].index(array(y, choice(x)))
                             for y in anchors+[part[0]])].append(x)
            for same in labels.values():
                ref = same[0]
                log["classes"] += 1
                for x in same:
                    assert array(x, choice(ref)) == array(x, choice(x))
                projections = [set(row) for row in zip(*same)]
                for hybrid in product(*projections):
                    assert run(array(hybrid, choice(ref))) == record
                    log["hybrids"] += 1
                    log["new"] += hybrid not in same
        # The trace alone can fail if the code assumptions are omitted.
        log["missed tags"] += sum(run(array(x, choice(first))) != record for x in group)
    assert log["new"] and log["missed tags"]
    return dict(log)


def adverse():
    # Sample misses a one. Fixing a bit value without a new sample is insufficient.
    a, b = (0, 1), (0, 2)
    assert a[0] == b[0] and a[1] != b[1]
    # The per-cell union of a menu can be strictly larger than the menu.
    for length in range(2, 11):
        entries = [(0,)*length, (1,)*length]
        desired = (0,) + (1,)*(length-1)
        assert all(any(z[j] == desired[j] for z in entries) for j in range(length))
        assert desired not in entries
    # A short summary can fail to survive a mixture with fixed block weights.
    x = ((0, 1), (0, 1))
    y = ((1, 0), (1, 0))
    equal = lambda z: z[0] == z[1]
    assert equal(x) and equal(y) and not equal((x[0], y[1]))
    return 11


if __name__ == "__main__":
    print("rates", scales())
    print("families, tuples, strict", sample_bound())
    print("replay", replay())
    print("adverse", adverse())
