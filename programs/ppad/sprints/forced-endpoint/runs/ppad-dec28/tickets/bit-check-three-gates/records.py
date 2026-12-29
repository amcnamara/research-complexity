"""Static checks for the pinned one- and three-test prints at actual widths.

Only the encoder comes from the parent. The record parser, profiles and
local table checks here are independent. No traversal of an instance.
"""
from hashlib import sha256
from itertools import product
from pathlib import Path
from subprocess import check_output

PIN = "ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214"
TICKETS = Path(__file__).resolve().parents[1]
ROOT = TICKETS.parents[6]


def encoder():
    source = TICKETS / "bit-simultaneous-cuts/lists.py"
    raw = check_output(["git", "show", f"{PIN}:{source.relative_to(ROOT)}"], cwd=ROOT)
    assert sha256(raw).hexdigest() == "3067b71eb7bd941a74c9119c44315c7ab8e21cd71c835d942445ad86ebfb5fa6"
    # lists.py also checks its pins.py dependency against the historical bytes.
    space = {"__name__": "template", "__file__": str(source)}
    exec(compile(raw, str(source), "exec"), space)
    return space["Print"]


def parse(raw, ell, m):
    d = int(raw[:2], 2)
    assert d <= 2 and len(raw) == 6 + 2 * ell
    a, b = (int(raw[i:i + ell], 2) for i in (2, 2 + ell))
    names = (a, b)[:d]
    assert all(1 <= i <= m for i in names)
    assert (a < b if d == 2 else b == 0 and (d == 1 or a == 0))
    table = raw[-4:]
    assert not table[1 << d:].strip("0")
    return names, table[:1 << d]


def at(rule, values):
    names, table = rule
    index = 0
    for name in names:
        index = 2 * index + values[name]
    return int(table[index])


def clock_test(clock, rules):
    # All pairs of clock words, including arbitrary malformed heads.
    L = len(clock)
    words = [dict(zip(clock, bits)) for bits in product(range(2), repeat=L)]
    kept = set()
    for a, b in product(words, repeat=2):
        if all(at(rules[0, i], a) == b[i] and at(rules[1, i], b) == a[i]
               for i in clock):
            kept.add((tuple(a.values()), tuple(b.values())))
    prefix = [(1,) * k + (0,) * (L - k) for k in range(L + 1)]
    assert kept == set(zip(prefix, prefix[1:]))


def guard_test(side, row, g, rules):
    # Check each guard with either data bit and both proposed guard bits.
    for bit in range(2):
        kept = {(a, b) for a, b in product(range(2), repeat=2)
                if at(rules[0, g], {g: a, row: bit}) == b
                and at(rules[1, g], {g: b, row: bit}) == a}
        assert kept == (set() if bit else {(0, 0)})
    assert row not in rules[side, g][0]  # That proposal only copies g.


def case(m, layout, selected, mode, Print):
    ell = m.bit_length()
    r = ell - 2 * (ell - 1).bit_length()
    size = 1 << r
    assert size > 80 and 12 * size - 1 <= m
    rows = [*range(81, size), *range(12 * size, m + 1)]
    n = 2 * r * len(rows)
    assert n == 2 * r * (m - 80 - 11 * size)
    tests = layout(size, r, m)
    L = 1 + len(tests)
    labels = (0, 1) if L == 2 else (0, 1, 0, 1)
    assert len(labels) == L and len(tests) == len(selected)
    pins = [(side * n + (2 * rows.index(row) + slot) * r + digit, good)
            for (side, row, slot, digit), good in zip(tests, selected)]
    fields = sorted({t[:3] for t in tests})
    active = {f: j for j, f in enumerate(fields, start=1)}
    used = sorted({t[:2] for t in tests})
    guards = dict(enumerate(used, start=76))
    clock = list(range(2, L + 2))
    colour = sum(b << j for j, b in enumerate(labels))
    masks = sorted(range(1 << L), key=lambda x: (x != colour, x.bit_count()))
    subsets = dict(zip([1, *range(L + 2, L + (1 << L) + 1)], masks))
    profile = [{name: int(j <= t) for j, name in enumerate(clock, 1)}
               for t in range(L + 1)]
    for t, values in enumerate(profile):
        values.update({i: (mask >> (t - 1)) & 1 if t else 0
                       for i, mask in subsets.items()})
    # Check every address within each block, even addresses no current field reads.
    for name in range(size, 12 * size):
        block, offset = divmod(name, size)
        dates = [j + item[0] for j, (item, good) in enumerate(zip(tests, selected), 1)
                 if active[item[:3]] == block - 1 and (offset >> item[3]) & 1 != good]
        for t, values in enumerate(profile):
            values[name] = int(any(date <= t for date in dates))
    assert not any(profile[0].values())

    def offset(side, index, slot):
        if mode == "low":
            return 0
        if mode == "high":
            return size - 1
        return (index + 3 * side + slot * (size - 1)) % size

    digits = [bytes((v >> j) & 1 for j in range(r)) for v in range(size)]
    bits = b"".join(digits[offset(side, index, slot)]
                    for side in range(2) for index in range(len(rows)) for slot in range(2))
    assert len(bits) == 2 * n
    fixture = Print(m, r, pins, labels, joint=True)
    word = fixture.word(bits)
    width = 6 + 2 * ell
    assert len(word) == 2 * m * width
    zero = fixture.word(bytes(2 * n))
    del fixture
    rules = {}
    rank = {i: j for j, i in enumerate(rows)}
    failures = [False] * L

    for index in range(2 * m):
        side, old = divmod(index, m)
        i = old + 1
        start = index * width
        raw = word[start:start + width]
        base = zero[start:start + width]
        names, table = rule = parse(raw, ell, m)
        if side:
            assert table[0] == "0"  # P at the zero vertex.
        if i in rank:
            j = rank[i]
            targets = [(active.get((side, i, slot), 10 * slot) + 1) * size
                       for slot in (0, 1)]
            assert parse(base, ell, m) == (tuple(targets), "0111")
            assert names == tuple(v + offset(side, j, slot)
                                  for slot, v in enumerate(targets))
            assert table == "0111"
            # Masking exactly the physical data pins must recover the baseline.
            mask = ((size - 1) << (ell + 4)) | ((size - 1) << 4)
            assert int(raw, 2) & ~mask == int(base, 2)
            if (side, i) in used:
                for t in range(L):
                    proposal = at(rule, profile[t + side])
                    wanted = any(item[:2] == (side, i) and bits[pin] != good
                                 for item, (pin, good) in zip(tests[:t], pins[:t]))
                    assert proposal == wanted
                    failures[t] |= wanted
            continue
        assert raw == base
        if i in clock or i in guards:
            rules[side, i] = rule
        elif i in subsets or size <= i < 12 * size:
            # This rank prevents cyclic or unspecified assignments to controls.
            assert all(v in clock or (i in subsets and v in subsets and
                       subsets[v].bit_count() < subsets[i].bit_count()) for v in names)
            for t in range(L):
                assert at(rule, profile[t + side]) == profile[t + 1 - side][i]
        else:
            assert rule == ((), "0")
    clock_test(clock, rules)
    for g, (side, row) in guards.items():
        guard_test(side, row, g, rules)
    passed = [bits[pin] == good for pin, good in pins]
    stop = next((t for t, yes in enumerate(passed, 1) if not yes), L)
    assert failures == [t >= stop for t in range(L)]
    result = passed[0] if L == 2 else passed[0] and (not passed[1] or passed[2])
    assert profile[stop][1] == result
    print(m, r, mode, 2 * n, stop, int(result))
    return stop, result


def run():
    Print = encoder()
    # Coordinates bracket both ends of the block reserve. Test both maps
    # at one row and multiple digits of one field, including repeated taps.
    def one(d, r, m):
        return [(1, m, 1, r - 1)]

    def first(d, r, m):
        return [(0, 81, 0, 0)]

    def mixed(d, r, m):
        return [(0, 81, 0, 0), (1, 81, 1, r - 1), (0, 81, 1, 1)]

    def edges(d, r, m):
        return [(1, d - 1, 1, r - 1), (0, 12 * d, 0, 0), (1, m, 0, r - 1)]

    def common(d, r, m):
        return [(1, m, 0, j) for j in (0, r - 1, 1)]

    def repeat(d, r, m):
        return [(0, 81, 0, j) for j in (0, 0, r - 1)]

    cases = [
        (16384, one, (1,), "low"),
        (16384, one, (1,), "high"),
        (16384, first, (0,), "low"),
        (16384, first, (0,), "high"),
        (16387, mixed, (1, 1, 1), "low"),
        (16387, mixed, (1, 0, 1), "high"),
        (16387, mixed, (1, 1, 0), "high"),
        (16387, mixed, (0, 0, 0), "low"),
        (16387, repeat, (0, 1, 0), "spread"),
        (32767, common, (1, 0, 0), "spread"),
        (32768, edges, (1, 1, 1), "spread"),
        (65535, mixed, (0, 0, 1), "spread"),
        (65536, edges, (0, 1, 1), "spread"),
    ]
    seen = {case(*args, Print) for args in cases}
    assert seen == {(1, False), (2, True), (3, False), (4, True)}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this check.")
    run()
