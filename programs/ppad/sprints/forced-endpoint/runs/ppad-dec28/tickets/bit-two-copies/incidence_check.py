"""Structural replay for two.md on synthetic ordered arrays and three target records."""
from itertools import product

# Three active addresses followed by three three-bit demands.
# Assignment i has bit 1 << i in the bit-parallel register.
K, R = 9, 4
WIDTH = 15
ALL = (1 << (1 << WIDTH)) - 1


def bit_mask(shift):
    run = 1 << shift
    # Copies of run zeros followed by run ones, from low bits to high.
    return (ALL // ((1 << run)+1)) << run


BITS = [bit_mask(i) for i in range(WIDTH)]


def cases(i):
    lo, hi = BITS[2*i:2*i+2]
    return [ALL ^ (lo | hi), lo & (ALL ^ hi), hi & (ALL ^ lo), lo & hi]


def ordered(table, reverse):
    """Each gate record is fixed except the indicated positions of one name.
    The four bits of a table use the row order 00,01,10,11.
    """
    gates = [None]*3
    choices = {}

    def emit(x, y, truth):
        assert max(x, y) < len(gates)
        gates.append((x, y, truth))
        return len(gates)-1

    def pad(pos):
        while len(gates) < pos:
            emit(0, 1, 0)
        assert len(gates) == pos

    def literal(base, masks, high, side):
        i = emit(0, base, 10) if side else emit(base, 0, 12)
        options = [(base+j*high, m) for j, m in enumerate(masks)]
        cover = 0
        for j, m in options:
            assert cover & m == 0 and 0 <= j < i
            cover |= m
        assert cover == ALL
        choices[i] = (side, options)
        return i

    pad(R)
    zero = emit(0, 1, 0)
    for j in (R+1, R+2):
        pad(j)
        emit(0, 1, 15)
    pad(4*R)
    # 64 candidate controls, assigned to distinct locations even when
    # many of the actual literal values are equal.
    pool = []
    for l in range(16*R):
        bit = l % 2
        slot = (13*l+5) % (16*R)
        if slot < 12:
            value = ALL if table[slot//3] & (1 << (slot%3)) else 0
        elif slot < 21:
            value = BITS[6+slot-12]
        else:
            value = 0
        pool.append((slot, literal(R, [ALL ^ value, value], 1 << bit, (l%3 == 0) ^ reverse)))
    controls = dict(pool)

    def mux(x, y, sel):
        return emit(emit(sel, x, 2), emit(sel, y, 8), 14)

    def context(offset):
        a, b, c = [controls[offset+l] for l in range(3)]
        return mux(a, mux(b, c, 2), 1)

    # Reserve the final OR of every context multiplexer for an aligned block.
    partial = []
    for j in range(R):
        a, b, c = [controls[3*j+l] for l in range(3)]
        h = mux(b, c, 2)
        partial.append((emit(1, a, 2), emit(1, h, 8)))
    base = 32*R
    pad(base)
    for left, right in partial:
        emit(left, right, 14)
    inputs = []
    for i in range(3):
        pad(40*R+3*i)
        inputs.append(literal(base, cases(i), 1, bool(i % 2) ^ reverse))
    pad((1 << K) - 16*R)
    checks = [emit(tap, context(12+3*i), 9) for i, tap in enumerate(inputs)]
    ok = emit(emit(checks[0], checks[1], 8), checks[2], 8)

    def flag(x):
        a = emit(0, 1, 1 << (x >> 1))
        return emit(a, 2, 1 << (2+(x & 1)))

    at0, at2, at3, at4 = [flag(x) for x in (0, 2, 3, 4)]
    out = [emit(at2, ok, 8), at4, emit(at0, at4, 14),
           emit(at3, ok, 4), emit(at4, ok, 8), zero]
    pad((1 << K)-6)
    for x in out:
        emit(x, zero, 12)
    return gates, choices


def evaluate(gates, choices, label):
    state = [ALL if (label >> j) & 1 else 0 for j in (2, 1, 0)]
    for i in range(3, len(gates)):
        x, y, h = gates[i]
        vals = [state[x], state[y]]
        if i in choices:
            side, options = choices[i]
            vals[side] = sum(state[j] & mask for j, mask in options)
        a, b = vals
        z = 0
        for row in range(4):
            if h & (1 << row):
                z |= (a if row & 2 else ALL ^ a) & (b if row & 1 else ALL ^ b)
        state.append(z)
    return state[-6:]


def check_source(table, reverse):
    gates, choices = ordered(table, reverse)
    assert len(gates) == (1 << K)
    passed = []
    for j in range(3):
        match = ALL
        for i in range(3):
            col = sum(mask for a, mask in enumerate(cases(i)) if (table[a] >> j) & 1)
            match &= ALL ^ (col ^ BITS[6+3*i+j])
        passed.append(match)
    for label in range(8):
        expected = {0: [0, 0, ALL, 0, 0, 0],
                    4: [0, ALL, ALL, 0, passed[0], 0],
                    2: [passed[1], 0, 0, 0, 0, 0],
                    3: [0, 0, 0, ALL ^ passed[2], 0, 0]}
        assert evaluate(gates, choices, label) == expected.get(label, [0]*6)
    # One passing demand vector for each address vector.
    assert (passed[0] & passed[1] & passed[2]).bit_count() == 64


def target(a, b, c):
    # Bit 0 is the physical first bit. Only the high bit of each of
    # three printed names varies.
    s, p = [[(5, 6, 0)]*8 for _ in range(2)]
    s[7] = (0, 1, 1)
    s[0] = (1, 5, 12)
    s[2] = (4*a, 5, 12)
    s[3] = (4*b, 5, 12)
    p[1] = (0, 5, 12)
    p[0] = (2+4*c, 3, 8)
    return s, p


def view(block, x):
    return [((x >> i) & 1, (x >> j) & 1, h) for i, j, h in block]


def move(block, x):
    return sum(((h >> (2*a+b)) & 1) << i for i, (a, b, h) in enumerate(view(block, x)))


def check_failure():
    u, v = 2, 1
    start_s, start_p = target(0, 0, 0)
    for bits in product(range(2), repeat=3):
        s, p = target(*bits)
        assert move(s, 0) == 128 and move(p, 0) == move(p, 128) == 0
        assert view(s, u) == view(start_s, u) and view(p, v) == view(start_p, v)
        assert move(s, u) == v and move(p, v) == u
        assert move(p, move(s, v)) == int(not any(bits))
        if sum(bits) == 1:
            changed = {(d, i) for d, (old, new) in enumerate([(start_s, s), (start_p, p)])
                       for i in range(8) if old[i] != new[i]}
            assert changed == [{(0, 2)}, {(0, 3)}, {(1, 0)}][bits.index(1)]


if __name__ == "__main__":
    tables = [(0, 1, 2, 4), (1, 7, 7, 2), (4, 3, 6, 5)]
    for v in tables:
        for orientation in [False, True]:
            check_source(v, orientation)
    print(len(tables)*2*(1 << WIDTH), "ordered arrays x 8 labels")
    check_failure()
    print("8 target variants, three separately decisive records")
