"""Two controls on fixed coordinate identities. No input matrix or search."""
from itertools import product
from records import action, at_name, par


def aggregate():
    # One packed bit per choice of y, H, Pi, D and Omega. A 2 by 2 message,
    # one intermediate coefficient, and the short [3,2] code on both axes.
    # Each switch really has two different raw permission wires.
    masks = 1 << 18
    all_bits = (1 << masks)-1
    raw = []
    for i in range(18):
        length = 1 << i
        low = all_bits // ((1 << length)+1)
        raw.append((low, all_bits ^ low))
    gates = 0

    def add(a, b):
        nonlocal gates
        gates += 6
        return ((a[0] & b[0]) | (a[1] & b[1]),
                (a[1] & b[0]) | (a[0] & b[1]))

    def mul(a, b):
        nonlocal gates
        gates += 2
        return (a[0] | b[0], a[1] & b[1])

    def dot(row, v):
        return add(mul(row[0], v[0]), mul(row[1], v[1]))

    def encode(a, b):
        return [a, b, add(a, b)]

    y = raw[:2]
    hy = dot(raw[2:4], y)
    u = [add(a, mul(b, hy)) for a, b in zip(y, raw[4:6])]
    du = [dot(raw[i:i+2], u) for i in (6, 8)]
    msg = [dot(raw[i:i+2], du) for i in range(10, 18, 2)]
    rows = [encode(*msg[i:i+2]) for i in (0, 2)]
    outputs = [encode(*pair) for pair in zip(*rows)]
    assert all(a ^ b == all_bits for col in outputs for a, b in col)
    # Compare every output position to independently computed integer bits.
    received = [(a[1]).to_bytes(masks//8, 'little')
                for col in outputs for a in col]
    for mask in range(masks):
        y, h, pi = mask & 3, (mask >> 2) & 3, (mask >> 4) & 3
        u = y ^ (pi * par(h & y))
        w = action((mask >> 6) & 15, u)
        o = mask >> 10
        x = action(o & 15, w) | (action(o >> 4, w) << 2)
        for i, vector in enumerate((5, 10, 15)):
            for k, selector in enumerate((3, 12, 15)):
                got = received[i*3+k][mask//8] >> (mask % 8) & 1
                assert got == par(x & vector & selector)
    print("aggregate masks", masks, "two-sign outputs", 9,
          "binary gates before presence guards", gates)


def replay(array, x, aux, shear, bit, extras, beta):
    # One leading zero, trigger and two selected units (possibly zero).
    # Every summand uses both auxiliary settings. The low list has a
    # genuine hole at the high mask. A map reads z and extra + shear X.
    names = [0, 1 << 14, (x & 1) << 12, (x & 2) << 12]
    possible = {0, 1}
    for form in range(4):
        sums = {0}
        for name in names:
            terms = set()
            for z, extra in product(range(2), extras):
                trigger, _, _, out = at_name(array, x, name ^ (aux*z),
                                              False, extra)
                label = 2*z + (extra ^ (shear & trigger))
                terms.add((out >> bit & 1) ^ par(label & form))
            sums = {a ^ b for a in sums for b in terms}
        possible &= {a ^ par(beta & form) for a in sums}
    return possible


def lists():
    full_or_clipped = 0
    wrong = silent = 0
    for array, x, bit, shear in product(range(16), range(4), range(2), range(2)):
        expected = action(array, x) >> bit & 1
        for aux, extras in [(0b101001100011010, (0,)),
                            (0b010111001011011, (0, 1))]:
            assert replay(array, x, aux, shear, bit, extras, shear) == {expected}
            full_or_clipped += 1
            if shear and not bit:
                bad = replay(array, x, aux, shear, bit, extras, 0)
                if len(extras) == 1:
                    assert not bad
                    silent += 1
                else:
                    assert bad == {expected ^ 1}
                    wrong += 1
    print("scalar replays", full_or_clipped,
          "wrong-label silence", silent, "wrong-label flips", wrong)


if __name__ == "__main__":
    aggregate()
    lists()
