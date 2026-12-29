"""All single-bit trajectories, including corrupted pairs around a change."""
from itertools import product

B = (0, 1)
TRIPLES = list(product(B, repeat=3))


def clean(t):
    r, l, h = t
    return (not l or not r) and (not h or r)


def enc(r, marked):
    return (r, (1-r) & (1-marked), r & (1-marked))


def pairs(raw, a, b, c, veto=True):
    accepted = []
    for x, y in product(TRIPLES, repeat=2):
        if veto and not (clean(x) and clean(y)):
            continue
        send = (raw, (1-x[0]) & (1-b), x[0] & (1-b))
        back = (y[2] | c, (1-y[0]) & (1-a), y[0] & (1-a))
        if send == y and back == x:
            accepted.append((x, y))
    return accepted


def controls(i, change, old):
    # Slot i in read order. The pivot is 0 -> 1.
    def pulse(index):
        return int(index in (0, 1) and change)

    return pulse(i+1), pulse(i-1), pulse(i) & old


def update(index, direction, change, old):
    # Each nonzero source is one gate at one specific slot.
    return tuple(int(any(index == j-direction and v
                         for j in support))
                 for support, v in [((-1, 0), change), ((1, 2), change),
                                    ((0, 1), change & old)])


def check():
    steps = 0
    for x, y, pos, a0, a1, change in product(product(B, repeat=2), product(B, repeat=2),
                                             B, B, B, B):
        old, new = x[pos] & a0, y[pos] & a1
        if not change and old != new:
            continue

        def trace(i):
            r = old if i <= 0 else new
            return enc(r, int(change and i in (0, 1)))

        def tape(i):
            return (*x, a0) if i < 0 else (*y, a1)

        for i in range(-5, 6):
            assert update(i, 1, change, old) == controls(i+1, change, old)
            assert update(i+1, -1, change, old) == controls(i, change, old)
            left, right = tape(i), tape(i+1)
            flip = tuple((p ^ q) & int(i == -1)
                         for p, q in zip((*x, a0), (*y, a1)))
            assert tuple(p ^ t for p, t in zip(left, flip)) == right
            assert tuple(q ^ t for q, t in zip(right, flip)) == left
            raw = left[pos] & left[2]
            b, _, _ = controls(i, change, old)
            _, a, c = controls(i+1, change, old)
            assert pairs(raw, a, b, c) == [(trace(i), trace(i+1))]
            steps += 1
    print(steps, "oriented steps with unique extensions")
    # All control patterns, including incoherent marks and corrections.
    for raw, a, b, c in product(B, repeat=4):
        accepted = pairs(raw, a, b, c)
        for x, y in accepted:
            assert x == enc(x[0], a) and y == enc(raw, b)
            assert x[0] == y[0] or (a and b)
            assert not b or x[0] == c
    print("no veto, unmarked, raw one", pairs(1, 0, 0, 0, False))
    print("missing old one at pivot", pairs(0, 1, 1, 0))


if __name__ == "__main__":
    check()
