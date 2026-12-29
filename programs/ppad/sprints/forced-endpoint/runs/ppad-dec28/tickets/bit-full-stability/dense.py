"""Printed feedback and exact positions on finite dense fixtures.

The masks at this scale have one column in each of four positions of a
fixed bank and a shared bit for the 14 slot/digit rows of a coordinate
group. The general proof gives separate locations for all selectors.
"""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
from random import Random
from subprocess import check_output

ROOT = Path(__file__).resolve().parents[8]
SRC = Path(__file__).resolve().parent.parent / "bit-shared-guards/cases.py"
PIN = "90fcafbbd474108f2c84d584852fa9257830e2a2"
assert SRC.read_bytes() == check_output(
    ["git", "show", f"{PIN}:{SRC.relative_to(ROOT)}"], cwd=ROOT)
spec = spec_from_file_location("cases", SRC)
cases = module_from_spec(spec)
spec.loader.exec_module(cases)
p, Z, O = cases.p, cases.Z, cases.O
cases.width(11)
W, M, R, Q = p.W, p.M, p.W-4, p.M//16
COPY, NEG, OR, AND, DIFF = "01", "10", "0111", "0001", "0010"
GROUPS = [range(64+8*k, 72+8*k) for k in range(6)]
LOW2 = [i for i in range(Q) if i.bit_count() == 2]


def offset(side, j, slot, digit):
    return len(p.HEADER)+(M*side+j)*p.BITS+2+(slot+1)*W-1-digit


def roles(layout):
    return [(layout*4+2)*Q+i for i in range(Q) if i.bit_count() > 3]


def make(layout, index, bank, partner, side, groups, z, value, data):
    row, col = index
    source, slot, digit = bank
    special = 32+8*row+2*col
    anchor = Q*layout*4
    work = anchor+2*Q
    t, h, mark1, mark2, *free = roles(layout)
    dense = [j for k in groups for j in GROUPS[k]]
    assert len(data) == 2*len(dense)
    tables = [[Z]*M, [Z]*M]
    s, r = tables
    s[t], s[h], s[0], r[t] = ((t,), NEG), ((t,), COPY), ((t,), COPY), ((h,), COPY)

    def entry(i, which):
        if which:
            s[i] = ((t,), COPY)
        else:
            s[i], r[i] = O, ((h,), COPY)

    for j in [mark1, mark2, free[col], *(free[4+k] for k in groups)]:
        entry(j, 0)
    for start in (anchor, anchor+Q):
        for a in range(1, Q):
            entry(start+a, side)
    entry(work, source)

    def fixed(which, j, place, d, bit, measured=False):
        low = next(i for i in LOW2 if (i >> d) & 1 == bit)
        if measured:
            low = bit << d
        companion = next(i for i in LOW2 if i != low)
        names = [work+low, work+companion]
        tables[which][j] = (tuple(names[::(-1 if place else 1)]), OR)

    for i in range(4):
        bit = z if row == i else int(row//2 != i//2)
        fixed(source, 32+8*i+2*col, slot, digit, bit, row == i)
    fixed(*partner, value)
    for u, j in enumerate(dense):
        tables[side][j] = ((anchor+data[2*u], anchor+Q+data[2*u+1]), OR)

    measured = [(source, special)]+[(side, j) for j in dense]
    fb = free[10:10+len(measured)]
    assert len(fb) == len(measured)
    for v, (which, j) in zip(fb, measured):
        if which:
            s[v], r[v] = ((j, v), DIFF), ((v,), COPY)
        else:
            s[v], r[v] = ((t, v), DIFF), ((j, v), AND)
    return p.pack(s, r), t, fb


def check_print(word, t, fb, expected):
    records = p.read(word)

    def apply(side, x):
        def out(names, table):
            index = 0
            for a in names:
                index = 2*index+x[a]
            return int(table[index])
        return [out(*rec) for rec in side]

    def succ(x):
        return apply(records[:M], x)

    def pred(y):
        return apply(records[M:], y)

    zero = [0]*M
    head = succ(zero)
    assert pred(zero) == pred(head) == zero != head
    # On this template two substitutions at fixed phase determine every
    # non-feedback tail bit. Each remaining feedback equation involves
    # just that coordinate with these values fixed. Check both settings
    # simultaneously, and reject every phase with an inconsistent equation.
    fbset = set(fb)
    for v in fb:
        assert records[v][0][-1] == records[M+v][0][-1] == v
    for i, (names, _) in enumerate(records):
        for name in names:
            if name in fbset:
                assert i % M == name
    surviving = []
    for phase in (0, 1):
        x = zero.copy()
        x[t] = phase
        for _ in range(2):
            x = pred(succ(x))
        legal = [set() for _ in fb]
        for guess in (0, 1):
            for i in fb:
                x[i] = guess
            actual = pred(succ(x))
            assert x[t] == phase and all(x[i] == actual[i] for i in range(M) if i not in fbset)
            for j, v in enumerate(fb):
                if actual[v] == guess:
                    legal[j].add(guess)
        assert all(options <= {0} for options in legal)
        if all(legal):
            for i in fb:
                x[i] = 0
            y = succ(x)
            assert pred(y) == x == (head if phase else zero)
            if phase:
                assert y != head and y != zero
            surviving.append(y)
    assert len(surviving) == 1+int(expected) and surviving[-1][0] == expected


def observe(word, layout, bank, side):
    def flag(i):
        return int(word[len(p.HEADER)+(i+1)*p.BITS-4])
    assert [k for k in (1, 2, 3) if all(map(flag, roles(k)[2:4]))] == [layout]
    controls = roles(layout)[4:]
    source, slot, digit = bank
    cols = []
    for j in range(4):
        a, b, c, d = [int(word[offset(source, 32+8*i+2*j, slot, digit)]) for i in range(4)]
        cols.append(flag(controls[j]) and (a or b) and (c or d))
    mask = any(flag(controls[4+k]) and any(
        int(word[offset(side, i, a, d)])
        for i, a, d in product(group, range(2), range(R))) for k, group in enumerate(GROUPS))
    return any(cols) and not mask


def run():
    rng = Random(185)
    count = 0
    for n, (layout, source, slot, side, same) in enumerate(
            product((1, 2, 3), range(2), range(2), range(2), range(2))):
        row, col, digit = n % 4, n//4 % 4, n % R
        bank = source, slot, digit
        special = 32+8*row+2*col
        partner = ((source, special+1, slot, digit) if same else
                   (1-source, 121, 1-slot, (digit+2) % R))
        groups = sorted(rng.sample(range(6), 4+slot))
        dense = [j for k in groups for j in GROUPS[k]]
        positions = [offset(side, j, a, d) for j, a in product(dense, range(2))
                     for d in range(R)]
        bases = {}
        data = [0]*(2*len(dense))
        one = [0]*len(data)
        one[n % len(data)] = 1 << digit
        for z, b, values in [(0, 0, data), (1, 0, data), (0, 1, data), (1, 1, data),
                             (1, 1, one), (1, 0, [rng.randrange(Q) for _ in data])]:
            word, t, fb = make(layout, (row, col), bank, partner, side, groups, z, b, values)
            base = bases.setdefault(b, word)
            assert int(word[offset(*partner)]) == b
            want = {pos for i, pos in enumerate(positions) if values[i//R] >> (i % R) & 1}
            if z:
                want.add(offset(source, special, slot, digit))
            # Compare all variable positions exactly at fixed partner.
            assert {i for i, (u, v) in enumerate(zip(word, base)) if u != v} == want
            answer = z and not any(values)
            assert observe(word, layout, bank, side) == answer
            check_print(word, t, fb, answer)
            count += 1
    print(f"m={M}, {count} dense prints, 32 or 40 active records, both lists and all layouts")


if __name__ == "__main__":
    run()
