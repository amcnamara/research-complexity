"""Replay the single-path switch on synthetic ordered gate descriptions.
The address and demand assignments are bit-sliced across Python integers.
"""
from collections import Counter
from itertools import product

K = 9
R = 4
N = 1 << 15  # 3 two-bit addresses, 3 two-bit demands, 3 roles
ALL = (1 << N)-1


def plane(j):
    length = 1 << j
    return (ALL // ((1 << length)+1)) << length


ROLE = [plane(12+i) for i in range(3)]
CENTRE = [plane(6+2*i) for i in range(3)]
OTHER = [plane(7+2*i) for i in range(3)]


def options(i):
    lo, hi = plane(2*i), plane(2*i+1)
    return [ALL ^ (lo | hi), lo & (ALL ^ hi), hi & (ALL ^ lo), hi & lo]


def circuit(table, flip):
    """Each gate is fixed except for a possible literal in a named argument.
    Row 2*a+b of the truth table is bit 2*a+b in its integer code.
    """
    gates = [None]*3
    names = {}

    def emit(x, y, code):
        assert min(x, y) >= 0 and max(x, y) < len(gates) and 0 <= code < 16
        gates.append((x, y, code))
        return len(gates)-1

    def pad(end):
        while len(gates) < end:
            emit(0, 1, 0)
        assert len(gates) == end

    def literal(base, step, choices, right):
        gate = emit(0, base, 10) if right else emit(base, 0, 12)
        assert base % (step*len(choices)) == 0
        cover, taps = 0, []
        for a, mask in enumerate(choices):
            wire = base+a*step
            assert wire < gate and not cover & mask
            cover |= mask
            taps.append((wire, mask))
        assert cover == ALL
        names[gate] = right, taps
        return gate

    pad(R)
    zero = emit(0, 1, 0)
    for bit in (0, 1):
        pad(R+(1 << bit))
        emit(0, 1, 15)
    pad(4*R)
    params = [ALL if a & (1 << j) else 0 for a in table for j in range(3)]
    params += CENTRE+OTHER+ROLE
    pool = {}
    for j in range(16*R):
        key = (11*j+7) % (16*R)
        val = params[key] if key < len(params) else 0
        pool[key] = literal(R, 1 << (j%2), (ALL ^ val, val), bool(j%3) ^ flip)

    def mux(a, b, choose):
        return emit(emit(choose, a, 2), emit(choose, b, 8), 14)

    partial = []
    for i in range(R):
        a, b, c = [pool[3*i+j] for j in range(3)]
        inner = mux(b, c, 2)
        partial.append((emit(1, a, 2), emit(1, inner, 8)))
    base = 32*R
    pad(base)
    for a, b in partial:
        emit(a, b, 14)

    taps = []
    for i in range(3):
        pad(40*R+3*i)
        taps.append(literal(base, 1, options(i), bool(i%2) ^ flip))
    pad((1 << K)-16*R)

    ok = R+1  # the earlier constant one
    for i, tap in enumerate(taps):
        want = mux(pool[12+i], pool[15+i], 1)
        test = emit(tap, want, 9)
        assigned = emit(2, pool[18+i], 9)
        enabled = emit(1, assigned, 11)   # not middle or assigned
        clause = emit(enabled, test, 11)  # not enabled or equal
        ok = emit(ok, clause, 8)

    def flag(x):
        prefix = emit(0, 1, 1 << (x >> 1))
        return emit(prefix, 2, 1 << (2+(x & 1)))

    at0, at2, at3, at4 = [flag(x) for x in (0, 2, 3, 4)]
    middle = emit(at4, ok, 8)
    outputs = [emit(at2, ok, 8), emit(at0, middle, 14), middle,
               emit(at3, ok, 4), middle, zero]
    pad((1 << K)-6)
    for wire in outputs:
        emit(wire, zero, 12)
    assert len(gates) == 1 << K
    return gates, names


def evaluate(gates, names, x):
    vals = [ALL if x & (1 << j) else 0 for j in (2, 1, 0)]
    for i in range(3, len(gates)):
        u, v, code = gates[i]
        args = [vals[u], vals[v]]
        if i in names:
            side, taps = names[i]
            args[side] = sum(vals[pos] & mask for pos, mask in taps)
        a, b = args
        res = 0
        for row in range(4):
            if code & (1 << row):
                res |= (a if row & 2 else ALL ^ a) & (b if row & 1 else ALL ^ b)
        vals.append(res)
    return vals[-6:]


def replay(table, flip):
    gates, names = circuit(table, flip)
    fail_centre = fail_left = fail_right = 0
    wrong = [0, 0]
    for i in range(3):
        a, b, c = [sum(mask for x, mask in enumerate(options(i))
                       if table[x] & (1 << j)) for j in range(3)]
        dc = a ^ CENTRE[i]
        dl, dr = b ^ OTHER[i], c ^ OTHER[i]
        left, right = ALL ^ ROLE[i], ROLE[i]
        fail_centre |= dc
        fail_left |= dl & left
        fail_right |= dr & right
        wrong[0] |= (dc | dl) & left
        wrong[1] |= (dc | dr) & right

    m, l, r = [ALL ^ z for z in (fail_centre, fail_left, fail_right)]
    expected = {0: [0, ALL, 0, 0, 0, 0], 2: [l, 0, 0, 0, 0, 0],
                4: [0, m, m, 0, m, 0], 3: [0, 0, 0, ALL ^ r, 0, 0]}
    for x in range(8):
        assert evaluate(gates, names, x) == expected.get(x, [0]*6)

    # Distinguish the four possible mutual edge sets after the initial edge.
    short = fail_centre | (fail_left & r)
    red = m & l & r
    long = m & l & fail_right
    mixed = m & fail_left & fail_right
    assert (short | red | long | mixed) == ALL
    assert red == ALL ^ (wrong[0] | wrong[1])
    assert (wrong[0] ^ wrong[1]) & (mixed | red) == 0
    assert mixed & wrong[0] & wrong[1] == mixed
    return Counter(short=short.bit_count(), red=red.bit_count(),
                   long=long.bit_count(), mixed=mixed.bit_count())


def unmasked_control():
    # Without the roles a filter can keep the common bit and the XOR of
    # the other two. Any false match then fails both neighbour checks.
    h = [((x & 1), ((x >> 1) ^ (x >> 2)) & 1) for x in range(8)]
    assert len(set(h)) == 4
    count = 0
    for target in product(range(8), repeat=3):
        pairs = [[x for x in range(8) if h[x] == h[y]] for y in target]
        for proposed in product(*pairs):
            if proposed != target:
                diff = [x ^ y for x, y in zip(target, proposed)]
                assert set(diff) <= {0, 6} and 6 in diff
                count += 1
    return count


if __name__ == "__main__":
    total = Counter()
    for x in range(8):
        for reverse in [False, True]:
            total.update(replay([v ^ x for v in (0, 1, 2, 4)], reverse))
    print(sum(total.values()), "arrays x 8 labels", dict(total))
    assert sum(total.values()) == 16*N and total["red"] == 8192
    print(unmasked_control(), "free false matches without roles")
